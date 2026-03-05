"""
Tests for core.parser - HTMLParser
"""

import os
import pytest
from core.parser import HTMLParser


class TestHTMLParserExtraction:
    """Test HTML content extraction methods."""

    def test_get_text_content(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        text = parser.get_text_content()
        assert "Welcome to Our Website" in text
        assert "wonderful products" in text

    def test_get_text_content_max_chars(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        text = parser.get_text_content(max_chars=50)
        assert len(text) <= 50

    def test_get_file_info(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        info = parser.get_file_info()
        assert info['name'].endswith('.html')
        assert info['size'] > 0
        assert info['image_count'] == 3
        assert info['has_title'] is True
        assert info['has_meta_desc'] is True

    def test_get_file_info_no_seo(self, no_seo_html_file):
        parser = HTMLParser(no_seo_html_file)
        info = parser.get_file_info()
        assert info['has_title'] is False
        assert info['has_meta_desc'] is False
        assert info['image_count'] == 0

    def test_get_current_tags(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        tags = parser.get_current_tags()
        assert tags['title'] == "Old Page Title"
        assert tags['meta_description'] == "Old meta description here"
        assert tags['h1'] == "Welcome to Our Website"
        assert len(tags['h2']) == 3
        assert "Our Services" in tags['h2']
        assert len(tags['img_alts']) == 3

    def test_get_current_tags_minimal(self, minimal_html_file):
        parser = HTMLParser(minimal_html_file)
        tags = parser.get_current_tags()
        assert tags['title'] == "Minimal Page"
        assert tags['meta_description'] is None
        assert tags['h1'] is None
        assert tags['h2'] == []


class TestHTMLParserInjection:
    """Test SEO tag injection methods."""

    # ── Title ────────────────────────────────────────────────

    def test_inject_title_updates_existing(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        result = parser.inject_title("New SEO Title | Brand")
        assert "Updated" in result
        assert parser.soup.title.string == "New SEO Title | Brand"

    def test_inject_title_creates_when_missing(self, no_seo_html_file):
        parser = HTMLParser(no_seo_html_file)
        result = parser.inject_title("Created Title")
        assert "Created" in result
        assert parser.soup.title.string == "Created Title"

    # ── Meta Description ─────────────────────────────────────

    def test_inject_meta_desc_updates_existing(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        desc = "New compelling meta description for better CTR and conversions"
        result = parser.inject_meta_description(desc)
        assert "Updated" in result
        tag = parser.soup.find("meta", attrs={"name": "description"})
        assert tag['content'] == desc

    def test_inject_meta_desc_creates_when_missing(self, minimal_html_file):
        parser = HTMLParser(minimal_html_file)
        desc = "Auto-generated meta description"
        result = parser.inject_meta_description(desc)
        assert "Created" in result
        tag = parser.soup.find("meta", attrs={"name": "description"})
        assert tag is not None
        assert tag['content'] == desc

    def test_inject_meta_desc_no_head(self, no_head_html_file):
        parser = HTMLParser(no_head_html_file)
        result = parser.inject_meta_description("test")
        assert "No <head>" in result

    # ── H1 ───────────────────────────────────────────────────

    def test_inject_h1_updates_existing(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        result = parser.inject_h1("New Optimized H1")
        assert "Updated H1" in result
        assert parser.soup.find('h1').string == "New Optimized H1"

    def test_inject_h1_no_h1_tag(self, no_seo_html_file):
        parser = HTMLParser(no_seo_html_file)
        result = parser.inject_h1("Missing H1")
        assert "No H1" in result

    # ── H2 Headings ──────────────────────────────────────────

    def test_inject_h2_updates_existing(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        new_h2s = ["SEO Heading 1", "SEO Heading 2", "SEO Heading 3"]
        result = parser.inject_h2_headings(new_h2s)
        assert "Updated 3 H2" in result
        h2_texts = [h.get_text() for h in parser.soup.find_all('h2')]
        assert h2_texts == new_h2s

    def test_inject_h2_partial_update(self, sample_html_file):
        """When fewer H2s are provided than exist, only update those provided."""
        parser = HTMLParser(sample_html_file)
        result = parser.inject_h2_headings(["Only First"])
        assert "Updated 1 H2" in result

    def test_inject_h2_no_existing(self, minimal_html_file):
        parser = HTMLParser(minimal_html_file)
        result = parser.inject_h2_headings(["New H2"])
        assert "No existing H2" in result

    # ── Image Alt Tags ───────────────────────────────────────

    def test_inject_img_alts(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        alts = ["Hero banner image", "Product showcase", "Team photo"]
        result = parser.inject_img_alts(alts)
        assert "3/3" in result
        images = parser.soup.find_all('img')
        for i, img in enumerate(images):
            assert img['alt'] == alts[i]

    def test_inject_img_alts_fewer_alts_than_images(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        result = parser.inject_img_alts(["Only first alt"])
        assert "1/3" in result

    def test_inject_img_alts_no_images(self, no_seo_html_file):
        parser = HTMLParser(no_seo_html_file)
        result = parser.inject_img_alts(["alt1"])
        assert "0/0" in result

    # ── Open Graph Tags ──────────────────────────────────────

    def test_inject_og_tags_creates_new(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        og = {"og:title": "OG Title", "og:description": "OG Desc"}
        result = parser.inject_og_tags(og)
        assert "2 Open Graph" in result
        assert parser.soup.find("meta", attrs={"property": "og:title"}) is not None
        assert parser.soup.find("meta", attrs={"property": "og:description"}) is not None

    def test_inject_og_tags_updates_existing(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        # First injection
        parser.inject_og_tags({"og:title": "First"})
        # Second injection (updates)
        parser.inject_og_tags({"og:title": "Updated"})
        tag = parser.soup.find("meta", attrs={"property": "og:title"})
        assert tag['content'] == "Updated"

    def test_inject_og_tags_no_head(self, no_head_html_file):
        parser = HTMLParser(no_head_html_file)
        result = parser.inject_og_tags({"og:title": "test"})
        assert "No <head>" in result


class TestHTMLParserSave:
    """Test saving the modified HTML."""

    def test_save_creates_optimized_file(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        parser.inject_title("Test Title")
        output = parser.save()
        assert output.endswith("_seo_optimized.html")
        assert os.path.exists(output)

    def test_save_custom_path(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        custom_path = sample_html_file.replace(".html", "_custom.html")
        output = parser.save(output_path=custom_path)
        assert output == custom_path
        assert os.path.exists(output)
        # Cleanup
        os.unlink(output)

    def test_save_preserves_injected_content(self, sample_html_file):
        parser = HTMLParser(sample_html_file)
        parser.inject_title("Saved Title Check")
        parser.inject_meta_description("Saved meta check")
        output = parser.save()

        with open(output, 'r', encoding='utf-8') as f:
            content = f.read()
        assert "Saved Title Check" in content
        assert "Saved meta check" in content


class TestHTMLParserFormatSize:
    """Test the file size formatter utility."""

    def test_bytes(self):
        assert HTMLParser._format_size(500) == "500B"

    def test_kilobytes(self):
        result = HTMLParser._format_size(2048)
        assert "KB" in result

    def test_megabytes(self):
        result = HTMLParser._format_size(5 * 1024 * 1024)
        assert "MB" in result
