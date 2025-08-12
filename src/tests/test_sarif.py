import os
import pytest

from unittest.mock import patch

from sarif import (
    extract_snippet,
    extract_lines,
    fill_snippets,
    clean_rules,
    clean_up_rule_id,
    trim_snippets,
    assert_valid_file_names,
    BadFileError,
    enlarge_snippets,
    find_file,
    find_basedir,
    strip_first_dir_after_basedir,
    sanitize_virtual_compile_file_paths,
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
    sarif = trim_snippets(SARIF_LONG_SNIPPET, max_lines=8)
    result = sarif["runs"][0]["results"][0]
    assert (
        result["locations"][0]["physicalLocation"]["region"]["snippet"]["text"]
        == "line1\n line2\n line3\n line4\n"
        + "...\n"
        + " line7\n line8\n line9\n line10"
    )


def test_clean_rules():
    sarif = clean_rules(SARIF_SAMPLE)
    assert sarif["runs"][0]["tool"]["driver"]["rules"] == []


def test_clean_up_rule_id():
    sarif = clean_up_rule_id(SARIF_SAMPLE)
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_node_error_send"


def test_clean_up_rule_id_njsscan():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules.javascript.grpc_insecure_connection",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "grpc_insecure_connection"


def test_clean_up_rule_id_js_aik():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules.javascript.pulumi.AIK_js_pulumi_http",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_js_pulumi_http"


def test_clean_up_rule_id_python_aik():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules.python.pulumi.AIK_python_pulumi_http",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_python_pulumi_http"


def test_clean_up_rule_id_python_aik2():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules_new.python.AIK_python_pulumi_http",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_python_pulumi_http"


def test_clean_up_rule_id_custom():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules_new.javascript.CUSTOM-RULE-js_something",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "CUSTOM-RULE-js_something"


def test_clean_up_rule_id_custom_aik():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "var.lib.rules_new.CUSTOM-RULE-AIK_something",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "CUSTOM-RULE-AIK_something"


def test_clean_up_rule_id_without_dirs():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "js_something",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "js_something"


def test_clean_up_rule_id_without_dirs_aik():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "AIK_js_something",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "AIK_js_something"


def test_clean_up_rule_id_custom_aik_custom():
    sarif = clean_up_rule_id(
        {
            "runs": [
                {
                    "results": [
                        {
                            "message": {"text": "Found something."},
                            "ruleId": "CUSTOM-RULE-something",
                        },
                    ],
                }
            ]
        }
    )
    assert sarif["runs"][0]["results"][0]["ruleId"] == "CUSTOM-RULE-something"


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


def test_assert_valid_file_names_global():
    sarif = {
        "runs": [
            {
                "results": [
                    {
                        "message": "Using addGlobalScope is required in Eloquent (laravel ORM)",  # noqa: E501
                        "ruleId": "eloquent_require_scope",
                        "info": {},
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "GLOBAL"},
                                    "region": {
                                        "startLine": 1,
                                        "endLine": 1,
                                        "snippet": {"text": ""},
                                    },
                                }
                            }
                        ],
                    }
                ],
                "tool": {"driver": {"name": "aikido_sast"}},
            }
        ]
    }
    assert assert_valid_file_names(sarif, [])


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
                                        "text": "line1\n line2\n line3\n line4\n line5\n line6\n line7\n line8\n line9\n line10\n"  # noqa: E501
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


def test_enlarge_snippets_ignore_files():
    # if .py file - we do nothing
    assert enlarge_snippets(TEST_ROOT, SARIF_SAMPLE) == SARIF_SAMPLE


def test_enlarge_snippets_ignore_rules():
    SARIF_JAVA = {
        "runs": [
            {
                "results": [
                    {
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "assets/main.java"},
                                    "region": {"startLine": 11},
                                }
                            }
                        ],
                        "message": {"text": "Found something."},
                        "ruleId": "var.lib.rules.AIK_node_error_send",
                    }
                ],
            }
        ]
    }
    assert enlarge_snippets(TEST_ROOT, SARIF_JAVA) == SARIF_JAVA


def test_enlarge_snippets_ignore_existing():
    SARIF_JAVA = {
        "runs": [
            {
                "results": [
                    {
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "assets/main.java"},
                                    "region": {
                                        "startLine": 1,
                                        "endLine": 6,
                                        "snippet": {"text": "line1\n line2"},
                                    },
                                }
                            }
                        ],
                        "message": {"text": "Found something."},
                        "ruleId": "AIK_java_formatted-sql-string",
                    }
                ],
            }
        ]
    }
    assert enlarge_snippets(TEST_ROOT, SARIF_JAVA) == SARIF_JAVA


def test_enlarge_snippets_java_sample():
    SARIF_JAVA = {
        "runs": [
            {
                "results": [
                    {
                        "locations": [
                            {
                                "physicalLocation": {
                                    "artifactLocation": {"uri": "assets/main.java"},
                                    "region": {"startLine": 11},
                                }
                            }
                        ],
                        "message": {"text": "Found something."},
                        "ruleId": "AIK_java_formatted-sql-string",
                    }
                ],
            }
        ]
    }

    sarif = enlarge_snippets(TEST_ROOT, SARIF_JAVA)
    result = sarif["runs"][0]["results"][0]
    snippet = result["locations"][0]["physicalLocation"]["region"]["snippet"]
    assert (
        snippet.strip()
        == """// line 4

class HelloWorld {

    public static void main(String[] args) {
        // line 9
        // line 10
        System.out.println("Hello, World!");"""
    )


SARIF_VIRTUAL_COMPILE_FILEPATHS_SAMPLE = {
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {
                                    "uri": "tmpr47uo2jc/helm/chart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "tmpr47uo2jc/helm/chart/mychart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "helm/chart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "tmpr47uo2jc/another/kind/service.json"  # noqa: E501
                                },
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

SARIF_VIRTUAL_COMPILE_FILEPATHS_SAMPLE_OUTPUT = {
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {
                                    "uri": "helm/chart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "helm/chart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "helm/chart/templates/service.yaml"  # noqa: E501
                                },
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
                                "artifactLocation": {
                                    "uri": "tmpr47uo2jc/another/kind/service.json"  # noqa: E501
                                },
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


def mock_exists(*existing_paths):
    def mock(path):
        return path in existing_paths
    return mock


def test_sanitize_virtual_compile_file_paths():
    with patch("os.path.exists", side_effect=mock_exists('/tmp/repo-checkout/helm/chart', '/tmp/repo-checkout/helm/chart/templates/service.yaml')):
        sanitize = sanitize_virtual_compile_file_paths('/tmp/repo-checkout')
        output = sanitize(SARIF_VIRTUAL_COMPILE_FILEPATHS_SAMPLE)
        assert (output) == SARIF_VIRTUAL_COMPILE_FILEPATHS_SAMPLE_OUTPUT


def test_find_file():
    with patch("os.path.exists", side_effect=mock_exists('/tmp/repo-checkout/helm/chart/templates/deployment.yaml')):
        assert find_file('/tmp/repo-checkout', 'helm/chart/templates/deployment.yaml') == 'helm/chart/templates/deployment.yaml'

    with patch("os.path.exists", side_effect=mock_exists('/tmp/repo-checkout/helm/chart', '/tmp/repo-checkout/helm/chart/templates/deployment.yaml')):
        assert find_file('/tmp/repo-checkout', 'helm/chart/mychart/templates/deployment.yaml') == 'helm/chart/templates/deployment.yaml'


def test_find_basedir():
    with patch("os.path.exists", side_effect=mock_exists('/tmp/helm/chart')):
        assert find_basedir('/tmp', 'helm/chart/mychart/templates/deployment.yaml') == 'helm/chart'

    with patch("os.path.exists", side_effect=mock_exists('/tmp/helm/infra/chart')):
        assert find_basedir('/tmp', 'helm/infra/chart/mychart/subdir/templates/deployment.yaml') == 'helm/infra/chart'

    with patch("os.path.exists", side_effect=mock_exists('/tmp')):
        assert find_basedir('/tmp', 'mychart/deployment.yaml') == ''

    with patch("os.path.exists", side_effect=mock_exists('/tmp/')):
        assert find_basedir('/tmp', 'deployment.yaml') == ''


def test_strip_first_dir_after_basedir():
    stripped = strip_first_dir_after_basedir('helm/chart/mychart/templates/deployment.yaml', 'helm/chart')
    assert stripped == 'templates/deployment.yaml'

    stripped = strip_first_dir_after_basedir('helm/chart/mychart/deployment.yaml', 'helm/chart')
    assert stripped == 'deployment.yaml'

    stripped = strip_first_dir_after_basedir('mychart/templates/deployment.yaml', '')
    assert stripped == 'templates/deployment.yaml'


def test_find_file_with_duplicate_dir_name():
    # Test sanitization when a directory name is repeated in the filepath.
    with patch('os.path.exists', mock_exists('deployment', 'deployment/templates/deployment.yaml')):
        assert find_file('', 'deployment/my-chart/templates/deployment.yaml') == 'deployment/templates/deployment.yaml'


def test_find_file_no_basedir_sanitizes_correctly():
    # Test sanitization works correctly when no base directory is found.
    with patch('os.path.exists', mock_exists('templates/deployment.yaml')):
        assert find_file('', 'mychart/templates/deployment.yaml') == 'templates/deployment.yaml'


def test_find_file_no_basedir_returns_original_on_fallback():
    # Test that the original path is returned when sanitization fails to find a file.
    with patch('os.path.exists', mock_exists()):  # Nothing exists
        assert find_file('', 'mychart/templates/deployment.yaml') == 'mychart/templates/deployment.yaml'
