import difflib
import os
import hashlib
from typing import List, Dict, Any, Set, Tuple
from .analyzer import analyze_file
from .code_types import CodequalityFinding, Finding
from logger import logger as LOG
from fileBlacklists import is_blacklisted_for_codequality

from . import postproc


def group_files_into_pairs(file_paths: List[str]) -> List[Tuple[str, str]]:
    # Extract commit prefixes and relative paths
    start_commit_files = {}
    end_commit_files = {}

    for file_path in file_paths:
        # Extract relative path using shared logic
        relative_path = extract_relative_path(file_path)

        # Check if it's a start or end commit file
        if relative_path.startswith("aikido_compare_startcommit/"):
            actual_relative_path = relative_path[len("aikido_compare_startcommit/") :]
            if is_blacklisted_for_codequality(actual_relative_path):
                continue
            start_commit_files[actual_relative_path] = file_path
        elif relative_path.startswith("aikido_compare_endcommit/"):
            actual_relative_path = relative_path[len("aikido_compare_endcommit/") :]
            if is_blacklisted_for_codequality(actual_relative_path):
                continue
            end_commit_files[actual_relative_path] = file_path

    # Create pairs
    pairs = []

    # Handle files that exist in both commits
    for relative_path in set(start_commit_files.keys()) & set(end_commit_files.keys()):
        pairs.append(
            (start_commit_files[relative_path], end_commit_files[relative_path])
        )

    # Handle files that only exist in end commit (new files)
    for relative_path in set(end_commit_files.keys()) - set(start_commit_files.keys()):
        pairs.append(("", end_commit_files[relative_path]))

    return pairs


def get_changed_lines(old_content: str, new_content: str) -> Set[int]:
    """Get line numbers and diff between old and new content."""
    if not old_content and not new_content:
        return set()

    if not old_content:
        return set(range(1, len(new_content.splitlines()) + 1))

    if not new_content:
        return set()

    old_lines = old_content.splitlines()
    new_lines = new_content.splitlines()
    changed_lines = set()

    matcher = difflib.SequenceMatcher(None, old_lines, new_lines)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ("replace", "insert"):
            for line_num in range(j1 + 1, j2 + 1):
                changed_lines.add(line_num)

    return changed_lines


def generate_diff(old_content: str, new_content: str) -> str:
    """Generate unified diff between old and new content."""
    if not old_content and not new_content:
        return ""

    old_lines = old_content.splitlines(keepends=True)
    new_lines = new_content.splitlines(keepends=True)

    # Generate unified diff
    diff_lines = list(
        difflib.unified_diff(
            old_lines, new_lines, fromfile="old", tofile="new", n=3  # Context lines
        )
    )

    return "".join(diff_lines)


def format_finding(
    finding: Finding, rule_id: str, file_content: str
) -> CodequalityFinding:
    """Convert internal Finding to CodequalityFinding format."""
    lines = file_content.split("\n")

    snippet = ""
    if 1 <= finding.line <= len(lines):
        snippet = lines[finding.line - 1]

    end_column = max(0, len(snippet) - 1) if snippet else 0

    return CodequalityFinding(
        id=rule_id,
        message=finding.msg,
        startLine=finding.line,
        startColumn=1,
        endColumn=end_column,
        snippet=snippet,
        reasoning=finding.reasoning,
    )


def analyze_pr(
    file_path: str, old_content: str, new_content: str, rule_ids: List[str], isAikidoRepo: bool
) -> List[Dict[str, Any]]:
    try:
        LOG.info(
            f"Analyzing file: {file_path}, old_content: {len(old_content)} chars, new_content: {len(new_content)} chars"
        )

        MAX_FILE_SIZE = 50000
        if len(new_content) > MAX_FILE_SIZE or len(old_content) > MAX_FILE_SIZE:
            LOG.error(
                f"File too large: new={len(new_content)}, old={len(old_content)} chars (max={MAX_FILE_SIZE})"
            )
            return []

        changed_lines = get_changed_lines(old_content, new_content)
        diff = generate_diff(old_content, new_content)

        analysis_results = analyze_file(
            file_path,
            new_content,
            changed_lines=changed_lines,
            diff=diff,
            rule_ids=rule_ids,
        )
        LOG.info(f"Analysis completed, got {len(analysis_results)} rule results")

        findings = []
        for result in analysis_results:
            if result.error:
                LOG.error(f"Analysis error for rule {result.rule_id}: {result.error}")
                continue

            for finding in result.findings:
                # No filtering - let the LLM decide what's relevant based on diff context
                formatted_finding = format_finding(finding, result.rule_id, new_content)
                finding_dict = {
                    "id": formatted_finding.id,
                    "message": formatted_finding.message,
                    "startLine": formatted_finding.startLine,
                    "startColumn": formatted_finding.startColumn,
                    "endColumn": formatted_finding.endColumn,
                    "snippet": formatted_finding.snippet,
                    "priority": result.priority,
                }
                if formatted_finding.reasoning and isAikidoRepo:
                    finding_dict["reasoning"] = formatted_finding.reasoning
                findings.append(finding_dict)

        LOG.info(f"Returning {len(findings)} findings")

        return findings

    except Exception as e:
        LOG.error(f"Error in analyze_pr: {str(e)}")
        return []


def generate_fingerprint(finding: Dict[str, Any]) -> str:
    fingerprint_data = (
        f"{finding.get('id', '')}:{finding.get('startLine', '')}:"
        f"{finding.get('reason', '')}:{finding.get('snippet', '')}"
    )
    return hashlib.md5(fingerprint_data.encode()).hexdigest()


def extract_relative_path(file_path: str) -> str:
    if "/aikido_compare_startcommit/" in file_path:
        parts = file_path.split("/aikido_compare_startcommit/")
        if len(parts) == 2:
            return f"aikido_compare_startcommit/{parts[1]}"
    elif "/aikido_compare_endcommit/" in file_path:
        parts = file_path.split("/aikido_compare_endcommit/")
        if len(parts) == 2:
            return f"aikido_compare_endcommit/{parts[1]}"

    return file_path


def wrap_into_sarif(
    ai_findings: List[Dict[str, Any]],
    file_path: str = None,
    sarif_results: Dict[str, Any] = None,
) -> Dict[str, Any]:
    for finding in ai_findings:
        # Strip temp directory prefix from file path for SARIF output
        relative_file_path = (
            extract_relative_path(file_path) if file_path else "unknown_file"
        )

        # If starLine is not provided, comments should be in file of pr level.
        if finding.get("startLine") is not None:
            region = {
                "endLine": finding.get("startLine", 1),
                "endColumn": finding.get("endColumn", 1),
                "startLine": finding.get("startLine", 1),
                "snippet": {"text": finding.get("snippet", "")},
                "startColumn": finding.get("startColumn", 1),
            }
        else:
            region = {
                "snippet": {"text": finding.get("snippet", "")},
            }

        if (finding.get("reasoning") is not None):
            region["reason"] = finding.get("reasoning")

        sarif_result = {
            "ruleId": finding.get("id", "AIK_AI_unknown"),
            "message": {"text": finding.get("message", "Unknown issue")},
            "locations": [
                {
                    "physicalLocation": {
                        "region": region,
                        "artifactLocation": {
                            "uri": relative_file_path,
                            "uriBaseId": "%SRCROOT%",
                        },
                    }
                }
            ],
            "properties": {"tags": ["ai-generated", "code-quality"]},
            "fingerprints": {"matchBasedId/v1": generate_fingerprint(finding)},
        }
        sarif_results["runs"][0]["results"].append(sarif_result)

    return sarif_results


def run(rules_path: str, working_directory: str, rule_ids: List[str], isAikidoRepo: bool):
    sarif_results = {
        "$schema": "https://schemastore.azurewebsites.net/schemas/json/sarif-2.1.0-rtm.5.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "code-quality-ai",
                        "version": "1.0.0",
                        "informationUri": "https://github.com/aikido-security/lambda-sast",
                        "rules": [],
                    }
                },
                "results": [],
            }
        ],
    }

    if rule_ids is [] or not rule_ids:
        return sarif_results

    try:
        LOG.info(f"Starting PR analysis in directory: {working_directory}")
        LOG.info(f"Rules path: {rules_path}")

        if not os.path.exists(working_directory):
            LOG.error(f"Working directory does not exist: {working_directory}")
            return wrap_into_sarif(sarif_results, None)

        if not os.path.isdir(working_directory):
            LOG.error(f"Working directory is not a directory: {working_directory}")
            return wrap_into_sarif(sarif_results, None)

        # Get all files in the working directory
        all_files = []
        for root, dirs, files in os.walk(working_directory):
            for file in files:
                file_path = os.path.join(root, file)
                all_files.append(file_path)

        LOG.info(f"Found {len(all_files)} files to analyze")

        # Group files into old/new pairs for analysis
        file_pairs = group_files_into_pairs(all_files)

        for old_file_path, new_file_path in file_pairs:
            try:
                # Read the new file content
                with open(new_file_path, "r", encoding="utf-8") as f:
                    new_content = f.read()

                # Read the old file content if it exists
                old_content = ""
                if old_file_path and os.path.exists(old_file_path):
                    with open(old_file_path, "r", encoding="utf-8") as f:
                        old_content = f.read()

                # Use the new file path for analysis (this is what gets reported in findings)
                analysis_file_path = new_file_path

                # Analyze the file
                findings = analyze_pr(
                    analysis_file_path, old_content, new_content, rule_ids, isAikidoRepo
                )

                # start post processing
                findings = postproc.deduplicate_findings_by_line(findings)
                # end post processing

                if findings:
                    LOG.info(f"Found {len(findings)} issues in {analysis_file_path}")
                    sarif_results = wrap_into_sarif(
                        findings, analysis_file_path, sarif_results
                    )
                else:
                    LOG.info(f"No issues found in {analysis_file_path}")

            except Exception as e:
                LOG.error(
                    f"Error processing file pair ({old_file_path}, {new_file_path}): {str(e)}"
                )
                continue

        LOG.info(
            f"Analysis complete. Total findings: {len(sarif_results['runs'][0]['results'])}"
        )
        return sarif_results

    except Exception as e:
        LOG.error(f"Error in run function: {str(e)}")
        return sarif_results
