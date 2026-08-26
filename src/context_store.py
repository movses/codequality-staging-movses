import contextvars
from typing import Any, Dict


class ContextKeys:
    REQUEST_ID = "request_id"
    SYS_GROUP_ID = "sys_group_id"
    SCAN_ID = "scan_id"


class ContextStore:
    _data: contextvars.ContextVar = contextvars.ContextVar(
        "context_store_data", default=None
    )

    @classmethod
    def _get_data(cls) -> Dict[str, Any]:
        data = cls._data.get()
        if data is None:
            data = {}
            cls._data.set(data)
        return data

    @classmethod
    def set(cls, key: str, value: Any) -> None:
        data = cls._get_data()
        data[key] = value

    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        data = cls._get_data()
        return data.get(key, default)

    @classmethod
    def clear(cls) -> None:
        cls._data.set({})
