import logging
from config import APP_ENV

logger = logging.getLogger("lambda-sast")
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s Lambda-SAST: %(levelname)s[%(name)s] %(message)s",
    datefmt="%b %d %H:%M:%S",
)

if APP_ENV == "production":
    # Lambda environment
else:
    # local run
    handler = logging.StreamHandler()

    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)

    logger.addHandler(handler)
