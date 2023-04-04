import os


from sarif import (
    extract_snippet,
    extract_lines,
    fill_snippets,
    clean_rules,
    clean_up_rule_id,
)


TEST_ROOT = os.path.dirname(__file__)


def test_extract_lines():
    assert extract_lines(__file__, 1, 1) == "import os"


def test_extract_snippet():
    LOCATION = {
        "physicalLocation": {
            "artifactLocation": {"uri": "test_sarif.py"},
            "region": {"startLine": 15, "endLine": 16},
        }
    }

    assert (
        extract_snippet(TEST_ROOT, LOCATION).strip()
        == """LOCATION = {\n        "physicalLocation": {"""
    )


def test_fill_snippets():
    sarif = fill_snippets(TEST_ROOT, SARIF_SAMPLE)
    result = sarif["runs"][0]["results"][0]
    assert (
        result["locations"][0]["physicalLocation"]["region"]["snippet"]
        == "def test_extract_lines():"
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
                                "artifactLocation": {"uri": "test_sarif.py"},
                                "region": {"startLine": 10},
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
