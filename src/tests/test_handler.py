import os

from unittest.mock import patch

import handler
from scm import ZipFolder


@patch("handler.get_scm_repo")
@patch("handler.run")
def test_start_scanns_unexpected_file_exception(run, get_scm_repo):
	"""Test edge case where scanner returns unexpected file."""
	# sample.zip contains one file `sample/empty.zip`
	file_name = os.path.dirname(__file__) + "/assets/sample.zip"
	zip_file = ZipFolder(open(file_name, "rb"))
	get_scm_repo.return_value = zip_file

	# run of any command returns dummy JSON
	run.return_value = SAFIR
	handler.start_scanns({

	})
	assert False


SAFIR = """
{
    "runs": [
        {
            "results": [
                {
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {"uri": "DANGEROUS_FILE.py"},
                                "region": {"startLine": 8}
                            }
                        }
                    ],
                    "message": {"text": "Found something."},
                    "ruleId": "var.lib.rules.AIK_node_error_send"
                }
            ],
            "tool": {
                "driver": {
                    "name": "semgrep",
                    "rules": ["some rules"]
                }
            }
        }
    ]
}
"""
