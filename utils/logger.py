"""
App Logger - Thread-safe logger with UI callback support.
"""

import logging
import threading
from datetime import datetime


class AppLogger:
    """Logger that can forward messages to a UI callback."""

    def __init__(self):
        self._callbacks = []
        self._lock = threading.Lock()
        self._history = []

        # Also set up standard Python logging
        self._logger = logging.getLogger("CleanSEO")
        self._logger.setLevel(logging.DEBUG)
        if not self._logger.handlers:
            handler = logging.StreamHandler()
            handler.setFormatter(logging.Formatter(
                '%(asctime)s [%(levelname)s] %(message)s',
                datefmt='%H:%M:%S'
            ))
            self._logger.addHandler(handler)

    def add_callback(self, callback):
        """Register a UI callback: callback(message: str, timestamp: str)."""
        with self._lock:
            self._callbacks.append(callback)

    def remove_callback(self, callback):
        """Unregister a UI callback."""
        with self._lock:
            self._callbacks = [cb for cb in self._callbacks if cb != callback]

    def log(self, message: str, level: str = "info"):
        """Log a message and notify all callbacks."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._logger.log(getattr(logging, level.upper(), logging.INFO), message)

        entry = {"time": timestamp, "message": message, "level": level}
        with self._lock:
            self._history.append(entry)
            for cb in self._callbacks:
                try:
                    cb(message, timestamp)
                except Exception:
                    pass  # Don't crash if UI callback fails

    def get_history(self) -> list:
        """Return all logged messages."""
        with self._lock:
            return list(self._history)

    def clear(self):
        """Clear log history."""
        with self._lock:
            self._history.clear()


# Global logger instance
app_logger = AppLogger()
