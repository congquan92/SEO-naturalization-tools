"""
Tests for core.prompt - PromptBuilder
"""

import pytest
from core.prompt import PromptBuilder


class TestPromptBuild:
    """Test prompt construction."""

    def test_build_contains_keyword(self):
        prompt = PromptBuilder.build("Page text", "vegan boots", "SoleCraft", "", "")
        assert "vegan boots" in prompt

    def test_build_contains_brand(self):
        prompt = PromptBuilder.build("Page text", "keyword", "MyBrand", "", "")
        assert "MyBrand" in prompt

    def test_build_contains_location(self):
        prompt = PromptBuilder.build("Page text", "kw", "brand", "", "Portland, OR")
        assert "Portland, OR" in prompt

    def test_build_contains_audience(self):
        prompt = PromptBuilder.build("Page text", "kw", "brand", "Young professionals", "")
        assert "Young professionals" in prompt

    def test_build_default_audience(self):
        """When audience is empty, a default should be used."""
        prompt = PromptBuilder.build("Page text", "kw", "brand", "", "")
        assert "General web users" in prompt

    def test_build_default_location(self):
        """When location is empty, Global should be used."""
        prompt = PromptBuilder.build("Page text", "kw", "brand", "", "")
        assert "Global" in prompt

    def test_build_includes_html_text(self):
        prompt = PromptBuilder.build("Unique page content here xyz", "kw", "b", "", "")
        assert "Unique page content here xyz" in prompt

    def test_build_requests_json_output(self):
        prompt = PromptBuilder.build("text", "kw", "b", "", "")
        assert "JSON" in prompt


class TestPromptParseResponse:
    """Test AI response parsing."""

    def test_parse_valid_json(self, valid_seo_json):
        data = PromptBuilder.parse_response(valid_seo_json)
        assert data['title'] == "Vegan Leather Boots - Premium Sustainable Footwear | SoleCraft"
        assert isinstance(data['h2'], list)
        assert len(data['h2']) == 3
        assert isinstance(data['img_alts'], list)
        assert 'og:title' in data['og_tags']

    def test_parse_markdown_fenced_json(self, valid_seo_json):
        """AI often wraps JSON in ```json ... ``` fences."""
        fenced = f"```json\n{valid_seo_json}\n```"
        data = PromptBuilder.parse_response(fenced)
        assert data['title'] is not None
        assert len(data['h2']) == 3

    def test_parse_markdown_fenced_no_lang(self, valid_seo_json):
        """Code fence without language specifier."""
        fenced = f"```\n{valid_seo_json}\n```"
        data = PromptBuilder.parse_response(fenced)
        assert data['title'] is not None

    def test_parse_json_with_extra_text(self, valid_seo_json):
        """AI sometimes adds explanation text around the JSON."""
        wrapped = f"Here is the SEO data:\n{valid_seo_json}\nI hope this helps!"
        data = PromptBuilder.parse_response(wrapped)
        assert data['title'] is not None

    def test_parse_empty_response_raises(self):
        with pytest.raises(ValueError, match="Empty AI response"):
            PromptBuilder.parse_response("")

    def test_parse_invalid_json_raises(self):
        with pytest.raises(ValueError, match="Failed to parse"):
            PromptBuilder.parse_response("This is not JSON at all")

    def test_parse_missing_fields_raises(self):
        """JSON that's valid but missing required SEO fields."""
        with pytest.raises(ValueError, match="missing required fields"):
            PromptBuilder.parse_response('{"title": "Test", "h1": "H1"}')

    def test_parse_string_h2_converted_to_list(self):
        """If AI returns h2 as a string instead of list, it should be auto-wrapped."""
        json_str = '''{
            "title": "T", "meta_description": "D", "h1": "H",
            "h2": "single heading",
            "img_alts": ["a"],
            "og_tags": {"og:title": "t", "og:description": "d"}
        }'''
        data = PromptBuilder.parse_response(json_str)
        assert isinstance(data['h2'], list)
        assert data['h2'] == ["single heading"]

    def test_parse_string_img_alts_converted_to_list(self):
        """If AI returns img_alts as a string, it should be auto-wrapped."""
        json_str = '''{
            "title": "T", "meta_description": "D", "h1": "H",
            "h2": ["a"],
            "img_alts": "single alt",
            "og_tags": {"og:title": "t", "og:description": "d"}
        }'''
        data = PromptBuilder.parse_response(json_str)
        assert isinstance(data['img_alts'], list)
        assert data['img_alts'] == ["single alt"]
