import logging
from logging.handlers import SysLogHandler
from config import PAPERTRAIL_HOST, PAPERTRAIL_PORT

logger = logging.getLogger("lambda-sast")
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s Lambda-SAST: %(levelname)s[%(name)s] %(message)s",
    datefmt="%b %d %H:%M:%S",
)

if PAPERTRAIL_HOST != "":
    # Lambda environment
    syslog = SysLogHandler(address=(PAPERTRAIL_HOST, int(PAPERTRAIL_PORT)))
    
    syslog.setLevel(logging.INFO)
    syslog.setFormatter(formatter)

    logger.addHandler(syslog)
else:
    # local run
    handler = logging.StreamHandler()
    
    handler.setFormatter(formatter)
    handler.setLevel(logging.DEBUG)
    
    logger.addHandler(handler)
    
    