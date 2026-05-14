import os
from urllib.parse import urljoin

CORE_URL = os.environ.get("CORE_URL", "http://app.local.aikido.io/")
# report results to core
CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportSastAnalysis")
FETCH_DATA_CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportDataFetching")
# trigger results processing
TRIGGER_PROCESSING_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/triggerProcessing")
CLONE_PROXY_URL = os.environ.get("CLONE_PROXY_URL", "http://host.docker.internal:3030")
CLONE_PROXY_SECRET = os.environ.get("CLONE_PROXY_SECRET", "clone-proxy-secret")

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

SENTRY_DSN = os.environ.get("SENTRY_DSN", "")
SENTRY_TRACES_SAMPLE_RATE = float(os.environ.get("SENTRY_TRACES_SAMPLE_RATE", "0.0"))

IS_BATCH = os.environ.get("IS_BATCH", "false")
IS_ISOLATED_LAMBDA = os.environ.get("IS_ISOLATED_LAMBDA", "0")

APP_ENV = os.environ.get("APP_ENV")
if APP_ENV is None:
    raise Exception("APP_ENV environment variable must be set")
