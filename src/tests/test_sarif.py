import os


from sarif import (
    extract_snippet,
    extract_lines,
    fill_snippets,
    clean_rules,
    clean_up_rule_id,
    trim_snippets,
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
        result["locations"][0]["physicalLocation"]["region"]["snippet"]["text"]
        == "def line8():"
    )


def test_trim_snippets():
    sarif = trim_snippets(SARIF_LONG_SNIPPET)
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
                                        "text": "line1\n line2\n line3\n line4\n line5\n line6\n"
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
