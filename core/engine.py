"""
SEO Engine - Main orchestrator that ties together AI prompts and HTML parsing.
"""

from google import genai
from core.parser import HTMLParser
from core.prompt import PromptBuilder


class SEOEngine:
    """Orchestrates the SEO optimization pipeline."""

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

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

        try:
            response = self.client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
            )
            ai_text = response.text
            log("   ✓ AI response received", 50)
        except Exception as e:
            raise RuntimeError(f"AI API call failed: {e}")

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
