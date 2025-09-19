"""Debug module for remote debugging with debugpy.

This module wraps the handler function to set up debugging before execution.
It only activates debugging when DEBUG_MODE environment variable is set.
"""

import os
import debugpy

_debug_setup_done = False


def setup_debugging():
    """Set up debugpy for remote debugging if DEBUG_MODE is enabled."""
    global _debug_setup_done

    if _debug_setup_done or not os.getenv('DEBUG_MODE'):
        return

    _debug_setup_done = True
    print("Debug mode enabled - setting up debugpy...")

    # Listen on all interfaces, port 5678
    debugpy.listen(("0.0.0.0", 5678))

    print("Waiting for debugger to attach on port 5678...")
    print("Connect your IDE debugger to localhost:5678")

    # Wait for debugger to attach
    debugpy.wait_for_client()

    print("Debugger attached! Proceeding with execution.")


# Main entry point for the Lambda function
def handler(event, context):
    """Debug-enabled handler that wraps the original handler."""
    # Import here to avoid circular imports and ensure clean startup
    from handler import handler as original_handler

    # Set up debugging before calling the original handler
    setup_debugging()

    # Call the original handler
    return original_handler(event, context)
