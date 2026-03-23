"""Full-repository handoff for codequality: combined zip, S3 upload, SQS enqueue."""

import asyncio
import io
import os
import zipfile

from logger import logger as LOG
from scm import (
    CS_FILE_SIZE_FOR_IGNORING_GENERATED,
    get_scm_repo,
    is_auto_generated,
    is_minified,
    is_skippable_directory,
    non_binary_or_big,
)
from sendMessageToSqs import push_message_to_sqs
from uploadToS3 import encrypt_and_upload_to_s3


def _add_filtered_repo_to_zip(target_zip, source_zip_folder, prefix, skippable_directories, featureflags):
    root = source_zip_folder.root
    for entry in source_zip_folder.zip_file.infolist():
        if entry.is_dir():
            continue
        if not non_binary_or_big(entry):
            continue
        if is_skippable_directory(entry.filename, skippable_directories):
            continue

        contents = source_zip_folder.zip_file.read(entry)
        if is_minified(contents):
            continue
        if "skip_auto_generated_files_in_sast" in featureflags or (
            entry.file_size > CS_FILE_SIZE_FOR_IGNORING_GENERATED and entry.filename.endswith(".cs")
        ):
            if is_auto_generated(contents):
                continue

        relative = entry.filename
        if root and relative.startswith(root):
            relative = relative[len(root):].lstrip("/")
        if not relative:
            continue

        target_zip.writestr(f"{prefix}/{relative}", contents)

        if relative == ".aikido" and prefix == "aikido_compare_endcommit":
            target_zip.writestr(".aikido", contents)


def start_codequality_scan_from_full_repo(
    event, current_zip_folder, skippable_directories, featureflags
):
    """Build full-repo comparison zip, upload to S3, enqueue codequality."""
    LOG.info("Preparing full repo codequality scan")

    try:
        previous_url = event.get("scm_repo_download_url_previous_scan", "")
        previous_zip_folder = None
        if previous_url:
            try:
                previous_zip_folder = get_scm_repo(
                    event.get("scm_type", ""),
                    {
                        "scm_read_token": event.get("scm_read_token", ""),
                        "scm_repo_uid": event.get("scm_repo_uid", ""),
                        "scm_repo_download_url": previous_url,
                    },
                )
            except Exception as e:
                LOG.warning("Failed to download previous scan repo, treating as first scan: %s", e)

        merged = io.BytesIO()
        with zipfile.ZipFile(merged, "w", zipfile.ZIP_DEFLATED) as zf:
            _add_filtered_repo_to_zip(
                zf, current_zip_folder, "aikido_compare_endcommit", skippable_directories, featureflags
            )
            if previous_zip_folder:
                _add_filtered_repo_to_zip(
                    zf, previous_zip_folder, "previous_scan_commit", skippable_directories, featureflags
                )
        merged.seek(0)
        zip_bytes = merged.read()

        bucket = os.getenv("S3_BUCKET")
        key = f"{event.get('sys_group_id')}/{event.get('scan_id')}/scm-repo-encrypted.zip"
        encrypt_and_upload_to_s3(zip_bytes, bucket, key)
        LOG.info("Full repo codequality zip uploaded to S3 (%d bytes)", len(zip_bytes))

        sqs_event = {**event, "source": "full_repo"}
        try:
            success, message = asyncio.run(push_message_to_sqs(sqs_event))
            if success:
                LOG.info(f"SQS message sent successfully: {message}")
            else:
                LOG.error(f"Failed to send SQS message: {message}")
        except Exception as e:
            LOG.error("Failed to send SQS message for full repo codequality: %s", e)

    except MemoryError:
        LOG.error(
            "Out of memory during full-repo codequality handoff. Building the combined zip "
            "holds current and optional previous repo content in memory at once; very large "
            "repositories can exceed Lambda memory.",
            exc_info=True,
        )
    except Exception as e:
        LOG.warning("Failed full repo codequality handoff: %s", str(e))
