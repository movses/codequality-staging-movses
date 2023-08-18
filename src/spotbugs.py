"""Spotbugs report formatters."""


def spotbugs_to_sarif(report):
    """Convert gitlabs internal format to sarif."""
    results = []

    for vuln in report.get("vulnerabilities", []):

        loc = vuln.get("location", {})
        location = {
            "physicalLocation": {
                "artifactLocation": {"uri": loc.get("file", "")},
                "region": {
                    "startLine": loc.get("start_line", 0),
                    "endLine": loc.get("end_line", 0),
                },
            },
            "properties": {
                "class": loc.get("class", ""),
                "method": loc.get("method", ""),
            },
        }

        results.append(
            {
                "level": vuln.get("severity", "Medium"),
                "message": {
                    "text": vuln.get("message", ""),
                },
                "locations": [location],
                "ruleId": vuln.get("name", ""),
                "properties": {
                    "confidence": vuln.get("confidence", "Medium"),
                    "description": vuln.get("description", ""),
                },
            }
        )

    return {
        "runs": [
            {
                "results": results,
                "tool": {"driver": {"name": "find_sec_bugs"}},
            }
        ]
    }
