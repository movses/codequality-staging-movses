import json
import logging

from config import LOG_LEVEL
from context_store import ContextStore, ContextKeys

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_obj = {
            "level": record.levelname,
            "filename": record.filename,
            "line": record.lineno,
            "message": record.getMessage(),
            "args": str(record.args),
            "requestId": ContextStore.get(ContextKeys.REQUEST_ID, "-"),
            "sysGroupId": ContextStore.get(ContextKeys.SYS_GROUP_ID, "-"),
            "scanId": ContextStore.get(ContextKeys.SCAN_ID, "-"),
            "taskId": ContextStore.get(ContextKeys.TASK_ID, "-"),
            "timestamp": self.formatTime(record, self.datefmt),
        }

        if record.exc_info is not None:
            log_obj["exc_info"] = self.formatException(record.exc_info)

        if record.stack_info is not None:
            log_obj["stack_info"] = self.formatStack(record.stack_info)

        return json.dumps(log_obj)

logger = logging.getLogger("lambda-sast")
logger.setLevel(logging.DEBUG)

# formatter = logging.Formatter(
#     "%(asctime)s Lambda-SAST: %(levelname)s[%(name)s] %(message)s",
#     datefmt="%b %d %H:%M:%S",
# )

root_logger = logging.getLogger()
root_logger.setLevel(logging.INFO)
root_logger.handlers.clear()

handler = logging.StreamHandler()

handler.setFormatter(JsonFormatter())
handler.setLevel(getattr(logging, LOG_LEVEL, logging.INFO))

root_logger.addHandler(handler)
