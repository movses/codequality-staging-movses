import contextvars
from typing import Any, Dict


class ContextKeys:
    """Standard context keys to avoid typos.

    Use these constants when accessing the generic ContextStore to ensure
    consistency across the codebase.
    """

    REQUEST_ID = "request_id"
    SYS_GROUP_ID = "sys_group_id"
    SCAN_ID = "scan_id"


# Generic Context Store
# ======================
class ContextStore:
    """Generic key-value context store using contextvars.

    Provides a flexible dictionary-based API for storing arbitrary
    request-scoped data.

    Thread-safety: Each thread/async task gets its own isolated copy
    of the context dictionary via contextvars.
    """

    _data: contextvars.ContextVar = contextvars.ContextVar(
        "context_store_data", default=None
    )

    @classmethod
    def _get_data(cls) -> Dict[str, Any]:
        """Get or initialize context data dict.

        Returns:
            The context data dictionary for the current thread/task
        """
        data = cls._data.get()
        if data is None:
            data = {}
            cls._data.set(data)
        return data

    @classmethod
    def set(cls, key: str, value: Any) -> None:
        """Set a context value by key.

        Args:
            key: The context key (recommend using ContextKeys constants)
            value: The value to store (can be any type)
        """
        data = cls._get_data()
        data[key] = value

    @classmethod
    def get(cls, key: str, default: Any = None) -> Any:
        """Get a context value by key.

        Args:
            key: The context key
            default: Default value if key not found

        Returns:
            The stored value or default
        """
        data = cls._get_data()
        return data.get(key, default)

    @classmethod
    def clear(cls) -> None:
        """Clear all context data for the current thread/task."""
        cls._data.set({})
