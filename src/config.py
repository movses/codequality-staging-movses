import os
from urllib.parse import urljoin

CORE_URL = os.environ.get("CORE_URL", "http://app.local.aikido.io/")
# report results to core
CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportSastAnalysis")
CODE_QUALITY_CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportCodeQualityFindings")
FETCH_DATA_CALLBACK_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/reportDataFetching")
# trigger results processing
TRIGGER_PROCESSING_URL = urljoin(CORE_URL, "/api/lambdas/callbacks/triggerProcessing")
CORE_LAMBDA_AUTH = os.environ.get("CORE_LAMBDA_AUTH", "")
CLONE_PROXY_URL = os.environ.get("CLONE_PROXY_URL", "http://host.docker.internal:3030")
CLONE_PROXY_SECRET = os.environ.get("CLONE_PROXY_SECRET", "clone-proxy-secret")

LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").upper()

SENTRY_DSN = os.environ.get("SENTRY_DSN", "")
SENTRY_TRACES_SAMPLE_RATE = float(os.environ.get("SENTRY_TRACES_SAMPLE_RATE", "0.0"))

PUSHER_APP_KEY = os.environ.get("PUSHER_APP_KEY", "edbbb5ffe60726a756b9")
PUSHER_APP_SECRET = os.environ.get("PUSHER_APP_SECRET", "")
PUSHER_APP_ID = os.environ.get("PUSHER_APP_ID", "1522044")

APP_ENV = os.environ.get("APP_ENV", "production")

# AI Code Quality Configuration
USE_BEDROCK = os.environ.get("USE_BEDROCK", "true").lower() == "true"
BEDROCK_MODEL_ID = os.environ.get("BEDROCK_MODEL_ID", "claude-4-0-sonnet")
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

CODE_QUALITY_THREADS = int(os.environ.get("CODE_QUALITY_THREADS", "2"))
