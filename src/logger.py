import logging
from logging.handlers import SysLogHandler

PAPERTRAIL_HOST = "logs5.papertrailapp.com"
PAPERTRAIL_PORT = 41667

if logging.getLogger().hasHandlers():
    # Lambda environment
    logger = logging.getLogger("lambda-sast")
    logger.setLevel(logging.INFO)

    syslog = SysLogHandler(address=(PAPERTRAIL_HOST, PAPERTRAIL_PORT))

    formatter = logging.Formatter(
        "%(asctime)s Lambda-SAST: %(levelname)s[%(name)s] %(message)s",
        datefmt="%b %d %H:%M:%S",
    )

    syslog.setLevel(logging.INFO)
    syslog.setFormatter(formatter)

    logger.addHandler(syslog)
else:
    # local run
    logging.basicConfig(level=logging.DEBUG)
