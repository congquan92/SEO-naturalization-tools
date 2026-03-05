"""
Prompt Builder - Constructs AI prompts and parses JSON responses.
"""

import json
import re


class PromptBuilder:
    """Builds structured prompts for the AI model and parses responses."""

    @staticmethod
    def build(html_text: str, keyword: str, brand: str, audience: str, location: str) -> str:
        """Build the SEO optimization prompt for the AI model."""
        prompt = f"""You are an international SEO expert with 10 years of experience.
Your task is to optimize SEO for an HTML file based on the content provided below.

## Input Data

**Page Content (extracted text):**
{html_text}

**Primary Keyword:** {keyword}
**Brand Name:** {brand}
**Target Audience:** {audience if audience else "General web users"}
**Location:** {location if location else "Global"}

## Requirements

1. **Title**: Under 60 characters, primary keyword at the beginning, brand name at the end.
2. **Meta Description**: 150-160 characters, compelling for high CTR, contains primary and secondary keywords.
3. **H1 Heading**: Rewrite the H1 tag with the primary keyword naturally integrated.
4. **H2 Headings**: Suggest at least 3 H2 tags with keywords naturally integrated.
5. **Image Alt Tags**: Create descriptive alt text for images based on context and keywords.
6. **Open Graph Tags**: Generate og:title and og:description for social sharing.

## Output Format

Return ONLY valid JSON (no markdown, no code fences, no extra text):
{{
    "title": "...",
    "meta_description": "...",
    "h1": "...",
    "h2": ["...", "...", "..."],
    "img_alts": ["description 1", "description 2"],
    "og_tags": {{
        "og:title": "...",
        "og:description": "..."
    }}
}}"""
        return prompt

    @staticmethod
    def parse_response(ai_text: str) -> dict:
        """Parse the AI response text into a structured dictionary.
        
        Handles common AI response issues:
        - Markdown code fences around JSON
        - Extra text before/after JSON
        - Invalid JSON formatting
        """
        if not ai_text:
            raise ValueError("Empty AI response received.")

        # Remove markdown code fences if present
        cleaned = ai_text.strip()
        cleaned = re.sub(r'^```(?:json)?\s*', '', cleaned)
        cleaned = re.sub(r'\s*```$', '', cleaned)
        cleaned = cleaned.strip()

        # Try to extract JSON object from the text
        json_match = re.search(r'\{[\s\S]*\}', cleaned)
        if json_match:
            cleaned = json_match.group(0)

        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Failed to parse AI response as JSON: {e}\n"
                f"Raw response:\n{ai_text[:500]}"
            )

        # Validate required fields
        required_fields = ['title', 'meta_description', 'h1', 'h2', 'img_alts', 'og_tags']
        missing = [f for f in required_fields if f not in data]
        if missing:
            raise ValueError(f"AI response missing required fields: {', '.join(missing)}")

        # Ensure list fields are actually lists
        if isinstance(data.get('h2'), str):
            data['h2'] = [data['h2']]
        if isinstance(data.get('img_alts'), str):
            data['img_alts'] = [data['img_alts']]

        return data
