import logging
from logging.handlers import SysLogHandler
from config import APP_ENV

logger = logging.getLogger("lambda-sast")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter(
    "%(asctime)s Lambda-SAST: %(levelname)s[%(name)s] %(message)s",
    datefmt="%b %d %H:%M:%S",
)

if APP_ENV == "production":
    # Lambda environment
    syslog = SysLogHandler(address=("logs3.papertrailapp.com", 50002))

    syslog.setLevel(logging.INFO)
    syslog.setFormatter(formatter)

    logger.addHandler(syslog)
else:
    # local run
    handler = logging.StreamHandler()

    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)

    logger.addHandler(handler)
