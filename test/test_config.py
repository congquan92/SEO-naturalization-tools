"""
Tests for utils.config - Configuration manager
"""

import os
import json
import tempfile
import pytest
from unittest.mock import patch
from utils import config


@pytest.fixture(autouse=True)
def use_temp_config(tmp_path):
    """Override config paths to use a temp directory for each test."""
    test_dir = str(tmp_path / ".cleanseo_test")
    test_file = os.path.join(test_dir, "config.json")
    with patch.object(config, 'CONFIG_DIR', test_dir), \
         patch.object(config, 'CONFIG_FILE', test_file):
        yield test_dir, test_file


class TestConfigLoad:
    """Test config loading."""

    def test_load_returns_defaults_when_no_file(self):
        cfg = config.load()
        assert cfg['api_key'] == ""
        assert cfg['last_directory'] == ""
        assert cfg['theme'] == "light"

    def test_load_returns_saved_values(self):
        config.save({"api_key": "test-key-123", "last_directory": "C:\\test", "theme": "dark"})
        cfg = config.load()
        assert cfg['api_key'] == "test-key-123"
        assert cfg['last_directory'] == "C:\\test"
        assert cfg['theme'] == "dark"

    def test_load_fills_missing_keys_with_defaults(self):
        """If saved config only has some keys, defaults fill in the rest."""
        config.save({"api_key": "my-key"})
        cfg = config.load()
        assert cfg['api_key'] == "my-key"
        assert cfg['last_directory'] == ""  # default


class TestConfigSave:
    """Test config saving."""

    def test_save_creates_directory_and_file(self, use_temp_config):
        test_dir, test_file = use_temp_config
        config.save({"api_key": "saved"})
        assert os.path.exists(test_dir)
        assert os.path.exists(test_file)

    def test_save_writes_valid_json(self, use_temp_config):
        _, test_file = use_temp_config
        config.save({"api_key": "json-check"})
        with open(test_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        assert data['api_key'] == "json-check"


class TestConfigGetSet:
    """Test get/set convenience methods."""

    def test_get_default_value(self):
        val = config.get("api_key")
        assert val == ""

    def test_get_custom_default(self):
        val = config.get("nonexistent_key", "fallback")
        assert val == "fallback"

    def test_set_value_and_get(self):
        config.set_value("api_key", "new-key-456")
        assert config.get("api_key") == "new-key-456"

    def test_set_value_persists(self):
        config.set_value("theme", "dark")
        cfg = config.load()
        assert cfg['theme'] == "dark"
