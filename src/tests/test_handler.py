import os

from unittest.mock import patch
import pytest

import handler
from scm import ZipFolder
from sarif import BadFileError


@patch("handler.get_scm_repo")
@patch("handler.run")
def test_start_scanns_unexpected_file_exception(run, get_scm_repo):
    """Test edge case where scanner returns unexpected file."""
    # sample.zip contains one file `sample/empty.zip`
    file_name = os.path.dirname(__file__) + "/assets/sample.zip"
    with open(file_name, "rb") as f:
        zip_bytes = f.read()
    zip_file = ZipFolder(open(file_name, "rb"))
    get_scm_repo.return_value = (zip_file, zip_bytes)

    # run of any command returns dummy JSON
    run.return_value = SAFIR
    with pytest.raises(BadFileError, match="Unexpecded filename"):
        # default message should include scanners
        handler.start_scanns({"scanners": ["semgrep_opengrep"]})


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
