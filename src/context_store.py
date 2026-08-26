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
    TASK_ID = "task_id"


# Generic Context Store
# ======================
class ContextStore:
    """Generic key-value context store using contextvars.

    Provides a flexible dictionary-based API for storing arbitrary
    request-scoped data. Data automatically propagates to Dask worker
    threads and async tasks.

    This is useful for:
    - Dynamic data that varies by request
    - Complex objects that don't need dedicated ContextVars
    - Data that needs batch updates

    For high-frequency access (like logging), prefer direct ContextVar
    usage (request_id_var, scan_id_var) for better performance.

    Thread-safety: Each thread/async task gets its own isolated copy
    of the context dictionary via contextvars.

    Example:
        # Store any data
        ContextStore.set("custom_key", {"complex": "object"})

        # Batch updates
        ContextStore.update({
            "key1": "value1",
            "key2": {"nested": "data"}
        })

        # Retrieve
        value = ContextStore.get("custom_key")
        all_data = ContextStore.get_all()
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
    def get_all(cls) -> Dict[str, Any]:
        """Get all context data as a dictionary.

        Returns:
            A copy of the context dictionary (modifications won't affect stored data)
        """
        data = cls._get_data()
        return data.copy()

    @classmethod
    def update(cls, data: Dict[str, Any]) -> None:
        """Batch update multiple context values.

        Args:
            data: Dictionary of key-value pairs to update
        """
        current = cls._get_data()
        current.update(data)

    @classmethod
    def clear(cls) -> None:
        """Clear all context data for the current thread/task."""
        cls._data.set({})

    @classmethod
    def pop(cls, key: str, default: Any = None) -> Any:
        """Remove and return a context value.

        Args:
            key: The context key to remove
            default: Default value if key not found

        Returns:
            The removed value or default
        """
        data = cls._get_data()
        return data.pop(key, default)

    @classmethod
    def has(cls, key: str) -> bool:
        """Check if a key exists in context.

        Args:
            key: The context key to check

        Returns:
            True if key exists, False otherwise
        """
        data = cls._get_data()
        return key in data
