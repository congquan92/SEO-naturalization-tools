"""
conftest.py - Shared fixtures for all tests.
"""

import os
import sys
import tempfile
import pytest

# Ensure project root is importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


# ── Sample HTML Fixtures ─────────────────────────────────────

SAMPLE_HTML_FULL = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Old Page Title</title>
    <meta name="description" content="Old meta description here">
</head>
<body>
    <h1>Welcome to Our Website</h1>
    <p>This is a paragraph about our wonderful products and services.</p>
    <h2>Our Services</h2>
    <p>We offer many great services to our customers.</p>
    <h2>About Us</h2>
    <p>We are a leading company in the industry.</p>
    <h2>Contact</h2>
    <p>Reach out to us for more information.</p>
    <img src="hero.jpg" alt="old hero image">
    <img src="product.jpg" alt="">
    <img src="team.jpg">
</body>
</html>"""

SAMPLE_HTML_MINIMAL = """<!DOCTYPE html>
<html>
<head><title>Minimal Page</title></head>
<body><p>Hello world</p></body>
</html>"""

SAMPLE_HTML_NO_HEAD = """<!DOCTYPE html>
<html>
<body><h1>No Head Tag</h1><p>Content here</p></body>
</html>"""

SAMPLE_HTML_NO_SEO = """<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"></head>
<body>
    <p>A page with no title, no meta description, no h1, no images.</p>
</body>
</html>"""


@pytest.fixture
def sample_html_file():
    """Create a temp HTML file with full SEO elements, return path. Cleanup after test."""
    with tempfile.NamedTemporaryFile(
        mode='w', suffix='.html', delete=False, encoding='utf-8'
    ) as f:
        f.write(SAMPLE_HTML_FULL)
        path = f.name
    yield path
    # Cleanup
    if os.path.exists(path):
        os.unlink(path)
    optimized = path.replace(".html", "_seo_optimized.html")
    if os.path.exists(optimized):
        os.unlink(optimized)


@pytest.fixture
def minimal_html_file():
    """Create a minimal HTML file."""
    with tempfile.NamedTemporaryFile(
        mode='w', suffix='.html', delete=False, encoding='utf-8'
    ) as f:
        f.write(SAMPLE_HTML_MINIMAL)
        path = f.name
    yield path
    if os.path.exists(path):
        os.unlink(path)
    optimized = path.replace(".html", "_seo_optimized.html")
    if os.path.exists(optimized):
        os.unlink(optimized)


@pytest.fixture
def no_head_html_file():
    """Create an HTML file without <head> tag."""
    with tempfile.NamedTemporaryFile(
        mode='w', suffix='.html', delete=False, encoding='utf-8'
    ) as f:
        f.write(SAMPLE_HTML_NO_HEAD)
        path = f.name
    yield path
    if os.path.exists(path):
        os.unlink(path)


@pytest.fixture
def no_seo_html_file():
    """Create an HTML file with no SEO tags."""
    with tempfile.NamedTemporaryFile(
        mode='w', suffix='.html', delete=False, encoding='utf-8'
    ) as f:
        f.write(SAMPLE_HTML_NO_SEO)
        path = f.name
    yield path
    if os.path.exists(path):
        os.unlink(path)
    optimized = path.replace(".html", "_seo_optimized.html")
    if os.path.exists(optimized):
        os.unlink(optimized)


# ── Sample AI Response Fixtures ──────────────────────────────

@pytest.fixture
def valid_seo_json():
    """Return a valid SEO JSON string as AI would return it."""
    return '''{
    "title": "Vegan Leather Boots - Premium Sustainable Footwear | SoleCraft",
    "meta_description": "Shop premium vegan leather boots at SoleCraft. Sustainable, stylish footwear crafted for comfort. Free shipping on orders over $50. Discover your perfect pair today!",
    "h1": "Premium Vegan Leather Boots for Every Occasion",
    "h2": [
        "Why Choose Vegan Leather Boots?",
        "Our Best-Selling Sustainable Boot Collection",
        "How to Style Your Vegan Leather Boots"
    ],
    "img_alts": [
        "Premium vegan leather boots in brown displayed on wooden surface",
        "SoleCraft sustainable boot collection lineup",
        "Customer wearing vegan leather Chelsea boots outdoors"
    ],
    "og_tags": {
        "og:title": "Vegan Leather Boots - SoleCraft",
        "og:description": "Discover premium sustainable vegan leather boots. Stylish, comfortable, eco-friendly footwear."
    }
}'''


@pytest.fixture
def valid_seo_dict(valid_seo_json):
    """Return parsed SEO data as a dict."""
    import json
    return json.loads(valid_seo_json)
