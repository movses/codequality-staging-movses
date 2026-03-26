"""Full-repository handoff for codequality: end-commit zip, S3 upload, SQS enqueue."""

import asyncio
import io
import os
import zipfile

from logger import logger as LOG
from sendMessageToSqs import push_message_to_sqs
from uploadToS3 import encrypt_and_upload_to_s3


def _add_directory_to_zip(target_zip, directory_path, prefix):
    """Add already-extracted files from disk into *target_zip* under *prefix*.

    The files on disk have already been filtered by extract_all_to (blacklists,
    skippable dirs, .aikido excludes, minified, auto-generated), so no further
    filtering is needed here.
    """
    for dirpath, _dirnames, filenames in os.walk(directory_path):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            relative = os.path.relpath(file_path, directory_path)
            target_zip.write(file_path, f"{prefix}/{relative}")

            if relative == ".aikido" and prefix == "aikido_compare_endcommit":
                target_zip.write(file_path, ".aikido")


def start_codequality_scan_from_full_repo(
    event, working_dir, skippable_directories, featureflags
):
    """Build end-commit zip, upload to S3, enqueue codequality.

    *working_dir* points to the already-extracted (and filtered) source tree
    on disk.  The previous scan's files are no longer merged here — codequality
    downloads them separately from S3 using previous_codequality_scan_id.
    """
    LOG.info("Preparing full repo codequality scan")

    try:
        merged = io.BytesIO()
        with zipfile.ZipFile(merged, "w", zipfile.ZIP_DEFLATED) as zf:
            _add_directory_to_zip(zf, working_dir, "aikido_compare_endcommit")

        merged.seek(0)
        zip_bytes = merged.read()
        merged.close()
        del merged

        bucket = os.getenv("S3_BUCKET")
        key = f"{event.get('sys_group_id')}/{event.get('scan_id')}/scm-repo-encrypted.zip"
        encrypt_and_upload_to_s3(zip_bytes, bucket, key)
        LOG.info("Full repo codequality zip uploaded to S3 (%d bytes)", len(zip_bytes))
        del zip_bytes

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
            "Out of memory during full-repo codequality handoff. "
            "Very large repositories can exceed Lambda memory.",
            exc_info=True,
        )
    except Exception as e:
        LOG.warning("Failed full repo codequality handoff: %s", str(e))
