"""
Tests for core.engine - SEOEngine (mocked AI calls)
"""

import os
import json
import pytest
from unittest.mock import patch, MagicMock
from core.engine import SEOEngine


# ── Mock AI Response ─────────────────────────────────────────

MOCK_AI_RESPONSE = json.dumps({
    "title": "Test Keyword - Quality Products | TestBrand",
    "meta_description": "Discover the best test keyword products at TestBrand. Premium quality, fast shipping. Shop our collection of 100+ items today!",
    "h1": "The Best Test Keyword Products for 2025",
    "h2": [
        "Why Our Test Keyword Stands Out",
        "Top-Rated Test Keyword Reviews",
        "How to Choose the Right Test Keyword"
    ],
    "img_alts": [
        "TestBrand test keyword product hero banner",
        "Customer using test keyword product",
        "Test keyword product collection display"
    ],
    "og_tags": {
        "og:title": "Test Keyword - TestBrand",
        "og:description": "Shop premium test keyword products at TestBrand."
    }
})


def _create_mock_client():
    """Create a mock genai.Client that returns our test response."""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = MOCK_AI_RESPONSE
    mock_client.models.generate_content.return_value = mock_response
    return mock_client


class TestSEOEngineProcessFile:
    """Test the full processing pipeline with mocked AI."""

    @patch("core.engine.genai.Client")
    def test_process_file_success(self, mock_client_class, sample_html_file):
        """Full pipeline should produce an optimized file."""
        mock_client_class.return_value = _create_mock_client()

        engine = SEOEngine(api_key="fake-key")
        output = engine.process_file(
            file_path=sample_html_file,
            keyword="test keyword",
            brand="TestBrand",
            location="New York",
            audience="General users",
        )

        assert os.path.exists(output)
        assert output.endswith("_seo_optimized.html")

        with open(output, 'r', encoding='utf-8') as f:
            content = f.read()

        assert "Test Keyword - Quality Products | TestBrand" in content
        assert "Discover the best" in content
        assert "og:title" in content

    @patch("core.engine.genai.Client")
    def test_process_file_logs_progress(self, mock_client_class, sample_html_file):
        """on_log callback should be called with progress messages."""
        mock_client_class.return_value = _create_mock_client()

        log_messages = []

        def on_log(msg, pct):
            log_messages.append((msg, pct))

        engine = SEOEngine(api_key="fake-key")
        engine.process_file(
            file_path=sample_html_file,
            keyword="test",
            brand="brand",
            on_log=on_log,
        )

        # Should have multiple log entries
        assert len(log_messages) > 5

        # Should start at low % and end at 100%
        assert log_messages[0][1] < 20
        assert log_messages[-1][1] == 100

        # Should contain key steps
        all_msgs = " ".join(m[0] for m in log_messages)
        assert "Reading HTML" in all_msgs
        assert "Gemini AI" in all_msgs
        assert "complete" in all_msgs.lower()

    @patch("core.engine.genai.Client")
    def test_process_file_ai_failure(self, mock_client_class, sample_html_file):
        """Should raise RuntimeError when AI call fails."""
        mock_client = MagicMock()
        mock_client.models.generate_content.side_effect = Exception("API quota exceeded")
        mock_client_class.return_value = mock_client

        engine = SEOEngine(api_key="fake-key")
        with pytest.raises(RuntimeError, match="AI API call failed"):
            engine.process_file(
                file_path=sample_html_file,
                keyword="test",
                brand="brand",
            )

    @patch("core.engine.genai.Client")
    def test_process_file_bad_json_response(self, mock_client_class, sample_html_file):
        """Should raise RuntimeError when AI returns non-JSON."""
        mock_client = MagicMock()
        mock_response = MagicMock()
        mock_response.text = "Sorry, I cannot help with that."
        mock_client.models.generate_content.return_value = mock_response
        mock_client_class.return_value = mock_client

        engine = SEOEngine(api_key="fake-key")
        with pytest.raises(RuntimeError, match="Failed to parse"):
            engine.process_file(
                file_path=sample_html_file,
                keyword="test",
                brand="brand",
            )

    @patch("core.engine.genai.Client")
    def test_process_file_no_log_callback(self, mock_client_class, sample_html_file):
        """Should work fine without an on_log callback."""
        mock_client_class.return_value = _create_mock_client()

        engine = SEOEngine(api_key="fake-key")
        output = engine.process_file(
            file_path=sample_html_file,
            keyword="test",
            brand="brand",
        )
        assert os.path.exists(output)

    @patch("core.engine.genai.Client")
    def test_process_file_daily_quota_exhausted(self, mock_client_class, sample_html_file):
        """Should raise a friendly error when daily quota is exhausted."""
        mock_client = MagicMock()
        mock_client.models.generate_content.side_effect = Exception(
            "429 RESOURCE_EXHAUSTED. Quota exceeded for metric: "
            "generativelanguage.googleapis.com/generate_content_free_tier_requests "
            "GenerateRequestsPerDayPerProjectPerModel-FreeTier"
        )
        mock_client_class.return_value = mock_client

        engine = SEOEngine(api_key="fake-key")
        with pytest.raises(RuntimeError, match="daily quota"):
            engine.process_file(
                file_path=sample_html_file,
                keyword="test",
                brand="brand",
            )

    @patch("core.engine.time.sleep")
    @patch("core.engine.genai.Client")
    def test_process_file_quota_retry_then_success(self, mock_client_class, mock_sleep, sample_html_file):
        """Should retry once for temporary quota/rate-limit errors and then continue."""
        mock_client = MagicMock()
        first_error = Exception("429 RESOURCE_EXHAUSTED. Please retry in 1s.")
        second_response = MagicMock()
        second_response.text = MOCK_AI_RESPONSE
        mock_client.models.generate_content.side_effect = [first_error, second_response]
        mock_client_class.return_value = mock_client

        engine = SEOEngine(api_key="fake-key")
        output = engine.process_file(
            file_path=sample_html_file,
            keyword="test keyword",
            brand="TestBrand",
        )

        assert os.path.exists(output)
        mock_sleep.assert_called_once()
