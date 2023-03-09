import os


from sarif import extract_spinnet, extract_lines, fill_snippets


TEST_ROOT = os.path.dirname(__file__)


def test_extract_lines():
    assert extract_lines(__file__, 1, 1) == "import os\n"


def test_extract_snippet():
    LOCATION = {
        "physicalLocation": {
            "artifactLocation": {"uri": "test_sarif.py"},
            "region": {"startLine": 7},
        }
    }

    assert (
        extract_spinnet(TEST_ROOT, LOCATION)
        == "TEST_ROOT = os.path.dirname(__file__)\n"
    )


def test_fill_snippets():
    sarif = fill_snippets(TEST_ROOT, SARIF_SAMPLE)
    result = sarif["runs"][0]["results"][0]
    assert (
        result["locations"][0]["physicalLocation"]["region"]["snippet"]
        == "def test_extract_lines():\n"
    )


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
                    "ruleId": "ruby.rails.security.audit.detailed-exceptions.detailed-exceptions",
                }
            ]
        }
    ]
}
