import os


from handler import extract_spinnet, extract_lines


def test_extract_lines():
    assert extract_lines(__file__, 1, 1) == "import os\n"


def test_extract_snippet():
    root = os.path.dirname(__file__)
    location = BRAKEMAN_SAMPLE["locations"][0]

    assert extract_spinnet(root, location) == "    root = os.path.dirname(__file__)\n"


BRAKEMAN_SAMPLE = {
    "ruleId": "BRAKE0029",
    "ruleIndex": 11,
    "level": "error",
    "message": {"text": "Session secret should not be included in version control."},
    "locations": [
        {
            "physicalLocation": {
                "artifactLocation": {
                    "uri": "test_handler.py",
                    "uriBaseId": "%SRCROOT%",
                },
                "region": {"startLine": 12},
            }
        }
    ],
}

SEMGREP_SAMPLE = (
    {
        "fingerprints": {
            "matchBasedId/v1": "71aebf908cae0b6c00649d9dad7d75ed8d3e592f416ea4693b8d445f4a04e3bc5b3ee399d0e3e9eefcefe32ecbe627975e2baffff536d9ca8cc1732356888a6b_0"
        },
        "locations": [
            {
                "physicalLocation": {
                    "artifactLocation": {
                        "uri": "config/environments/development.rb",
                        "uriBaseId": "%SRCROOT%",
                    },
                    "region": {
                        "endColumn": 50,
                        "endLine": 13,
                        "snippet": {
                            "text": "  config.consider_all_requests_local       = true"
                        },
                        "startColumn": 3,
                        "startLine": 13,
                    },
                }
            }
        ],
        "message": {
            "text": "Found that the setting for providing detailed exception reports in Rails is set to true. This can lead to information exposure, where sensitive system or internal information is displayed  to the end user. Instead, turn this setting off."
        },
        "ruleId": "ruby.rails.security.audit.detailed-exceptions.detailed-exceptions",
    },
)
