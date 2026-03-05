"""
Config Manager - Load/save application settings to a JSON file.
"""

import json
import os

CONFIG_DIR = os.path.join(os.path.expanduser("~"), ".cleanseo")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

_DEFAULTS = {
    "api_key": "",
    "last_directory": "",
    "theme": "light",
}


def _ensure_config_dir():
    """Create config directory if it doesn't exist."""
    os.makedirs(CONFIG_DIR, exist_ok=True)


def load() -> dict:
    """Load config from disk, returning defaults for missing keys."""
    _ensure_config_dir()
    config = dict(_DEFAULTS)
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                saved = json.load(f)
            config.update(saved)
        except (json.JSONDecodeError, IOError):
            pass  # Corrupt file → use defaults
    return config


def save(config: dict):
    """Save config dict to disk."""
    _ensure_config_dir()
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)


def get(key: str, default=None):
    """Get a single config value."""
    cfg = load()
    return cfg.get(key, default if default is not None else _DEFAULTS.get(key))


def set_value(key: str, value):
    """Set a single config value and save."""
    cfg = load()
    cfg[key] = value
    save(cfg)
