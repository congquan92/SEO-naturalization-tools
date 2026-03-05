"""
Tests for utils.logger - AppLogger
"""

import pytest
from utils.logger import AppLogger


class TestAppLogger:
    """Test the application logger."""

    def test_log_adds_to_history(self):
        logger = AppLogger()
        logger.log("Test message")
        history = logger.get_history()
        assert len(history) == 1
        assert history[0]['message'] == "Test message"
        assert 'time' in history[0]

    def test_log_multiple_messages(self):
        logger = AppLogger()
        logger.log("First")
        logger.log("Second")
        logger.log("Third")
        assert len(logger.get_history()) == 3

    def test_log_calls_callbacks(self):
        logger = AppLogger()
        received = []

        def callback(msg, ts):
            received.append((msg, ts))

        logger.add_callback(callback)
        logger.log("Callback test")
        assert len(received) == 1
        assert received[0][0] == "Callback test"

    def test_remove_callback(self):
        logger = AppLogger()
        received = []

        def callback(msg, ts):
            received.append(msg)

        logger.add_callback(callback)
        logger.log("Before remove")
        logger.remove_callback(callback)
        logger.log("After remove")
        assert len(received) == 1

    def test_callback_error_doesnt_crash(self):
        logger = AppLogger()

        def bad_callback(msg, ts):
            raise RuntimeError("Callback crash!")

        logger.add_callback(bad_callback)
        # Should not raise
        logger.log("Should not crash")
        assert len(logger.get_history()) == 1

    def test_clear_history(self):
        logger = AppLogger()
        logger.log("A")
        logger.log("B")
        logger.clear()
        assert len(logger.get_history()) == 0

    def test_log_level(self):
        logger = AppLogger()
        logger.log("Warning message", level="warning")
        history = logger.get_history()
        assert history[0]['level'] == "warning"
