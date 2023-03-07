import os
from urllib.parse import urljoin

CORE_URL = os.environ.get("CORE_URL", "http://app.local.aikido.io/")
CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportSastAnalysis")
CORE_LAMBDA_AUTH = os.environ.get("CORE_LAMBDA_AUTH", "")

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()
