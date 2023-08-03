import os
import pytest

from sarif import (
    extract_snippet,
    extract_lines,
    fill_snippets,
    clean_rules,
    clean_up_rule_id,
    trim_snippets,
    assert_valid_file_names,
    BadFileError,
    spotbugs_to_sarif,
)


TEST_ROOT = os.path.dirname(__file__)


def test_extract_lines():
    assert extract_lines(__file__, 1, 1) == "import os"


def test_extract_snippet():
    LOCATION = {
        "physicalLocation": {
            "artifactLocation": {"uri": "_snippet.py"},
            "region": {"startLine": 4, "endLine": 5},
        }
    }

    assert extract_snippet(TEST_ROOT, LOCATION).strip() == """def line4():\n    pass"""


def test_fill_snippets():
    sarif = fill_snippets(TEST_ROOT, SARIF_SAMPLE)
    result = sarif["runs"][0]["results"][0]
    assert (
        result["locations"][0]["physicalLocation"]["region"]["snippet"]
        == "def line8():"
    )


def test_trim_snippets():
    sarif = trim_snippets(SARIF_LONG_SNIPPET, max_lines=5)
    result = sarif["runs"][0]["results"][0]
    assert (
        result["locations"][0]["physicalLocation"]["region"]["snippet"]["text"]
        == "line1\n line2\n line3\n line4\n line5"
    )


def test_clean_rules():
    sarif = clean_rules(SARIF_SAMPLE)
    assert sarif["runs"][0]["tool"]["driver"]["rules"] == []


def test_clean_up_rule_id():
    sarif = clean_up_rule_id(SARIF_SAMPLE)
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_node_error_send"


def test_assert_valid_file_names():
    # this is ok
    assert assert_valid_file_names(
        SARIF_SAMPLE, ["_snippet.py", "spases and/@chars.py"]
    )

    with pytest.raises(BadFileError, match="Unexpecded filename '_snippet.py'"):
        assert assert_valid_file_names(SARIF_SAMPLE, ["other_file.py"])


def test_assert_valid_file_names_empty():
    with pytest.raises(BadFileError, match="Unexpecded filename ''"):
        assert assert_valid_file_names(SARIF_SAMPLE_EMPTY_FILENAME, ["other_file.py"])

    # this is ok
    assert assert_valid_file_names(SARIF_SAMPLE_NO_LOCATION, ["other_file.py"])


SARIF_SAMPLE = {
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {"uri": "_snippet.py"},
                                "region": {"startLine": 8},
                            }
                        }
                    ],
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send",
                },
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {"uri": "spases%20and/%40chars.py"},
                                "region": {"startLine": 8},
                            }
                        }
                    ],
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send",
                },
            ],
            "tool": {
                "driver": {
                    "name": "semgrep",
                    "rules": ["some rules"],
                }
            },
        }
    ]
}

SARIF_SAMPLE_EMPTY_FILENAME = {
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                # empty uri
                                "artifactLocation": {"uri": ""},
                                "region": {"startLine": 8},
                            }
                        }
                    ],
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send",
                }
            ],
            "tool": {
                "driver": {
                    "name": "semgrep",
                    "rules": ["some rules"],
                }
            },
        }
    ]
}

SARIF_LONG_SNIPPET = {
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {"uri": "_snippet.py"},
                                "region": {
                                    "startLine": 1,
                                    "endLine": 6,
                                    "snippet": {
                                        "text": "line1\n line2\n line3\n line4\n line5\n line6\n"  # noqa: E501
                                    },
                                },
                            }
                        }
                    ],
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send",
                }
            ],
            "tool": {
                "driver": {
                    "name": "semgrep",
                    "rules": ["some rules"],
                }
            },
        }
    ]
}

SARIF_SAMPLE_NO_LOCATION = {
    "runs": [
        {
            "results": [
                {
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send",
                }
            ],
            "tool": {
                "driver": {
                    "name": "semgrep",
                    "rules": ["some rules"],
                }
            },
        }
    ]
}

SPOTBUGS_SAMPLE = {
    "version": "15.0.4",
    "vulnerabilities": [
        {
            "id": "6ba35d4c01cec0b33043a08606388b6b825d7add456d666a702304006effd2ec",
            "category": "sast",
            "name": "Potential Path Traversal (file read)",
            "message": "Potential Path Traversal (file read)",
            "description": "This API (java/nio/file/Files.createTempDirectory(Ljava/lang/String;[Ljava/nio/file/attribute/FileAttribute;)Ljava/nio/file/Path;) reads a file whose location might be specified by user input",  # noqa: E501
            "cve": "1ce5bc5d0d095661c7eaf85c21227a28:PATH_TRAVERSAL_IN:findsecbugs-samples-java/src/test/java/testcode/pathtraversal/PathTraversalTempDirectory.java:18",  # noqa: E501
            "severity": "Medium",
            "confidence": "Medium",
            "scanner": {"id": "find_sec_bugs", "name": "Find Security Bugs"},
            "location": {
                "file": "findsecbugs-samples-java/src/test/java/testcode/spring/SpringEntityLeakController.java",  # noqa: E501
                "start_line": 22,
                "end_line": 24,
                "class": "testcode.spring.SpringEntityLeakController",
                "method": "api3",
            },
            "identifiers": [
                {
                    "type": "find_sec_bugs_type",
                    "name": "Find Security Bugs-PATH_TRAVERSAL_IN",
                    "value": "PATH_TRAVERSAL_IN",
                    "url": "https://find-sec-bugs.github.io/bugs.htm#PATH_TRAVERSAL_IN",
                },
                {
                    "type": "cwe",
                    "name": "CWE-22",
                    "value": "22",
                    "url": "https://cwe.mitre.org/data/definitions/22.html",
                },
            ],
        }
    ],
}

SPOTBUGS_SAMPLE_SARIF = {
    "runs": [
        {
            "results": [
                {
                    "level": "Medium",
                    "message": {"text": "Potential Path Traversal (file read)"},
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {
                                    "uri": "file:///findsecbugs-samples-java/src/test/java/testcode/spring/SpringEntityLeakController.java",  # noqa: E501
                                },
                                "region": {"startLine": 22, "endLine": 24},
                            },
                            "properties": {
                                "class": "testcode.spring.SpringEntityLeakController",
                                "method": "api3",
                            },
                        }
                    ],
                    "ruleId": "Potential Path Traversal (file read)",
                    "properties": {
                        "confidence": "Medium",
                        "description": "This API (java/nio/file/Files.createTempDirectory(Ljava/lang/String;[Ljava/nio/file/attribute/FileAttribute;)Ljava/nio/file/Path;) reads a file whose location might be specified by user input",  # noqa: E501
                    },
                }
            ],
            "tool": {"driver": {"name": "find_sec_bugs"}},
        }
    ]
}


def test_spotbugs_to_sarif():
    assert spotbugs_to_sarif(SPOTBUGS_SAMPLE) == SPOTBUGS_SAMPLE_SARIF
