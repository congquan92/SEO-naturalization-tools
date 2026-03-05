"""
SEO Engine - Main orchestrator that ties together AI prompts and HTML parsing.
"""

import re
import time

from google import genai
from core.parser import HTMLParser
from core.prompt import PromptBuilder


class SEOEngine:
    """Orchestrates the SEO optimization pipeline."""

    MODEL_NAME = "gemini-2.5-flash"
    MAX_API_RETRIES = 3

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

    @staticmethod
    def _is_quota_error(error_text: str) -> bool:
        """Detect quota/rate-limit errors from Gemini API responses."""
        lower = error_text.lower()
        return (
            "resource_exhausted" in lower
            or ("429" in lower and "quota" in lower)
            or "quota exceeded for metric" in lower
        )

    @staticmethod
    def _is_daily_quota_exhausted(error_text: str) -> bool:
        """Detect daily quota exhaustion where retries are unlikely to help."""
        return "perday" in error_text.lower() or "per day" in error_text.lower()

    @staticmethod
    def _extract_retry_seconds(error_text: str) -> int:
        """Extract retry delay in seconds from provider message, defaulting to 0."""
        # Supports messages like "Please retry in 59.44s" or "retryDelay': '59s'"
        match = re.search(r"retry in\s+([0-9]+(?:\.[0-9]+)?)s", error_text, re.IGNORECASE)
        if match:
            return max(1, int(float(match.group(1))))

        match = re.search(r"retryDelay['\"]?\s*:\s*['\"]([0-9]+)s", error_text, re.IGNORECASE)
        if match:
            return max(1, int(match.group(1)))

        return 0

    def _generate_with_quota_handling(self, prompt: str, log=None) -> str:
        """Call Gemini API with limited retries for temporary quota/rate-limit issues."""
        for attempt in range(1, self.MAX_API_RETRIES + 1):
            try:
                response = self.client.models.generate_content(
                    model=self.MODEL_NAME,
                    contents=prompt,
                )
                return response.text
            except Exception as e:
                error_text = str(e)

                if not self._is_quota_error(error_text):
                    raise RuntimeError(f"AI API call failed: {e}")

                if self._is_daily_quota_exhausted(error_text):
                    raise RuntimeError(
                        "Gemini API daily quota has been exhausted. "
                        "Please check billing/plan limits and try again tomorrow."
                    )

                if attempt >= self.MAX_API_RETRIES:
                    raise RuntimeError(
                        "Gemini API rate limit exceeded after retries. "
                        "Please wait about 1 minute and try again."
                    )

                wait_seconds = self._extract_retry_seconds(error_text)
                if wait_seconds <= 0:
                    wait_seconds = 10 * attempt

                wait_seconds = min(wait_seconds, 90)
                if log:
                    log(
                        f"   ⚠ API quota/rate limit hit. Retrying in {wait_seconds}s "
                        f"({attempt}/{self.MAX_API_RETRIES})",
                        28,
                    )
                time.sleep(wait_seconds)

        raise RuntimeError("AI API call failed unexpectedly.")

    def process_file(
        self,
        file_path: str,
        keyword: str,
        brand: str,
        location: str = "",
        audience: str = "",
        on_log=None,
    ) -> str:
        """
        Full pipeline: extract → AI prompt → inject → save.

        Args:
            file_path: Path to the HTML file.
            keyword: Primary SEO keyword.
            brand: Brand name.
            location: Target geographic location.
            audience: Target audience description.
            on_log: Callback function(message: str, percent: int) for progress updates.

        Returns:
            Path to the optimized HTML file.
        """

        def log(msg: str, pct: int = 0):
            if on_log:
                on_log(msg, pct)

        # Step 1: Parse HTML
        log("📂 Reading HTML file...", 5)
        parser = HTMLParser(file_path)
        file_info = parser.get_file_info()
        log(f"   File: {file_info['name']} ({file_info['size_display']})", 10)
        log(f"   Images found: {file_info['image_count']}", 12)

        # Step 2: Extract text content
        log("🔍 Extracting page content for AI analysis...", 15)
        page_text = parser.get_text_content(max_chars=3000)
        log(f"   Extracted {len(page_text)} characters of text", 20)

        # Step 3: Build prompt and call AI
        log("🤖 Calling Gemini AI for SEO suggestions...", 25)
        prompt = PromptBuilder.build(
            html_text=page_text,
            keyword=keyword,
            brand=brand,
            audience=audience,
            location=location,
        )

        ai_text = self._generate_with_quota_handling(prompt, log=log)
        log("   ✓ AI response received", 50)

        # Step 4: Parse AI response
        log("📋 Parsing AI suggestions...", 55)
        try:
            seo_data = PromptBuilder.parse_response(ai_text)
            log("   ✓ JSON parsed successfully", 60)
        except ValueError as e:
            raise RuntimeError(f"Failed to parse AI response: {e}")

        # Step 5: Inject SEO tags
        log("💉 Injecting SEO optimizations into HTML...", 65)

        msg = parser.inject_title(seo_data['title'])
        log(f"   {msg}", 70)

        msg = parser.inject_meta_description(seo_data['meta_description'])
        log(f"   {msg}", 75)

        msg = parser.inject_h1(seo_data['h1'])
        log(f"   {msg}", 78)

        msg = parser.inject_h2_headings(seo_data['h2'])
        log(f"   {msg}", 82)

        msg = parser.inject_img_alts(seo_data['img_alts'])
        log(f"   {msg}", 88)

        msg = parser.inject_og_tags(seo_data['og_tags'])
        log(f"   {msg}", 92)

        # Step 6: Save
        log("💾 Saving optimized file...", 95)
        output_path = parser.save()
        log(f"   ✓ Saved to: {output_path}", 100)
        log("🎉 SEO optimization complete!", 100)

        return output_path
