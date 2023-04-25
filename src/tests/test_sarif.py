import os
import pytest

from sarif import (
    extract_snippet,
    extract_lines,
    fill_snippets,
    clean_rules,
    clean_up_rule_id,
    assert_valid_file_names,
    BadFileError,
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


def test_clean_rules():
    sarif = clean_rules(SARIF_SAMPLE)
    assert sarif["runs"][0]["tool"]["driver"]["rules"] == []


def test_clean_up_rule_id():
    sarif = clean_up_rule_id(SARIF_SAMPLE)
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_node_error_send"


def test_assert_valid_file_names():
    # this is ok
    assert assert_valid_file_names(SARIF_SAMPLE, ["_snippet.py"])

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
