import os
from urllib.parse import urljoin

CORE_URL = os.environ.get("CORE_URL", "http://app.local.aikido.io/")
# report results to core
CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportSastAnalysis")
# trigger results processing
TRIGGER_PROCESSING_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/triggerProcessing")
CORE_LAMBDA_AUTH = os.environ.get("CORE_LAMBDA_AUTH", "")

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

SENTRY_DSN = os.environ.get("SENTRY_DSN", "")
SENTRY_TRACES_SAMPLE_RATE = float(os.environ.get("SENTRY_TRACES_SAMPLE_RATE", "1.0"))
