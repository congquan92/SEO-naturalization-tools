"""
HTML Parser - Read, extract, and inject SEO tags into HTML files.
"""

import os
from bs4 import BeautifulSoup


class HTMLParser:
    """Handles all HTML file reading, extraction, and SEO tag injection."""

    def __init__(self, file_path: str):
        self.file_path = file_path
        with open(file_path, 'r', encoding='utf-8') as f:
            self.html_content = f.read()
        self.soup = BeautifulSoup(self.html_content, 'html.parser')

    # ── Extraction ──────────────────────────────────────────────

    def get_text_content(self, max_chars: int = 3000) -> str:
        """Extract visible text from the HTML for AI context."""
        text = self.soup.get_text(separator=' ', strip=True)
        return text[:max_chars]

    def get_file_info(self) -> dict:
        """Return basic file metadata."""
        size_bytes = os.path.getsize(self.file_path)
        return {
            'name': os.path.basename(self.file_path),
            'size': size_bytes,
            'size_display': self._format_size(size_bytes),
            'directory': os.path.dirname(self.file_path),
            'image_count': len(self.soup.find_all('img')),
            'has_title': self.soup.title is not None,
            'has_meta_desc': self.soup.find("meta", attrs={"name": "description"}) is not None,
        }

    def get_current_tags(self) -> dict:
        """Extract current SEO-related tags for comparison."""
        title = self.soup.title.string if self.soup.title else None
        meta_desc_tag = self.soup.find("meta", attrs={"name": "description"})
        meta_desc = meta_desc_tag.get('content', '') if meta_desc_tag else None
        h1 = self.soup.find('h1')
        h1_text = h1.get_text(strip=True) if h1 else None
        h2s = [h.get_text(strip=True) for h in self.soup.find_all('h2')]
        img_alts = [img.get('alt', '') for img in self.soup.find_all('img')]

        return {
            'title': title,
            'meta_description': meta_desc,
            'h1': h1_text,
            'h2': h2s,
            'img_alts': img_alts,
        }

    # ── Injection ───────────────────────────────────────────────

    def inject_title(self, title: str) -> str:
        """Set or create the <title> tag."""
        if self.soup.title:
            self.soup.title.string = title
            return f"✓ Updated <title> to: {title}"
        elif self.soup.head:
            new_title = self.soup.new_tag("title")
            new_title.string = title
            self.soup.head.append(new_title)
            return f"✓ Created <title>: {title}"
        return "⚠ No <head> found, could not set title"

    def inject_meta_description(self, description: str) -> str:
        """Set or create the meta description tag."""
        desc_tag = self.soup.find("meta", attrs={"name": "description"})
        if desc_tag:
            desc_tag['content'] = description
            return f"✓ Updated meta description ({len(description)} chars)"
        elif self.soup.head:
            new_meta = self.soup.new_tag("meta", attrs={
                "name": "description",
                "content": description
            })
            self.soup.head.append(new_meta)
            return f"✓ Created meta description ({len(description)} chars)"
        return "⚠ No <head> found, could not set meta description"

    def inject_h1(self, h1_text: str) -> str:
        """Update the first H1 tag."""
        h1 = self.soup.find('h1')
        if h1:
            old_text = h1.get_text(strip=True)
            h1.string = h1_text
            return f"✓ Updated H1: '{old_text[:30]}...' → '{h1_text[:30]}...'"
        return "⚠ No H1 tag found in the document"

    def inject_h2_headings(self, h2_list: list) -> str:
        """Update existing H2 tags or add new ones."""
        existing_h2s = self.soup.find_all('h2')
        updated = 0

        for i, h2_text in enumerate(h2_list):
            if i < len(existing_h2s):
                existing_h2s[i].string = h2_text
                updated += 1

        if updated > 0:
            return f"✓ Updated {updated} H2 headings"
        return "ℹ No existing H2 tags to update (suggested H2s saved in metadata)"

    def inject_img_alts(self, alt_list: list) -> str:
        """Set alt attributes on images."""
        images = self.soup.find_all('img')
        updated = 0

        for i, img in enumerate(images):
            if i < len(alt_list):
                img['alt'] = alt_list[i]
                updated += 1

        total = len(images)
        return f"✓ Updated alt text on {updated}/{total} images"

    def inject_og_tags(self, og_data: dict) -> str:
        """Set or create Open Graph meta tags."""
        if not self.soup.head:
            return "⚠ No <head> found, could not set OG tags"

        count = 0
        for prop, content in og_data.items():
            og_prop = prop if prop.startswith('og:') else f'og:{prop}'
            existing = self.soup.find("meta", attrs={"property": og_prop})
            if existing:
                existing['content'] = content
            else:
                new_tag = self.soup.new_tag("meta", attrs={
                    "property": og_prop,
                    "content": content
                })
                self.soup.head.append(new_tag)
            count += 1

        return f"✓ Set {count} Open Graph tags"

    # ── Output ──────────────────────────────────────────────────

    def save(self, output_path: str = None) -> str:
        """Save the modified HTML to a new file."""
        if output_path is None:
            base, ext = os.path.splitext(self.file_path)
            output_path = f"{base}_seo_optimized{ext}"

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(self.soup.prettify())

        return output_path

    # ── Helpers ─────────────────────────────────────────────────

    @staticmethod
    def _format_size(size_bytes: int) -> str:
        """Format file size to human readable string."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.0f}{unit}" if unit == 'B' else f"{size_bytes:.1f}{unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f}TB"
