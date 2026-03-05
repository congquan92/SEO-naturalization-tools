"""
Settings Page - API Key configuration.
"""

import customtkinter as ctk
from utils import config


class SettingsPage(ctk.CTkFrame):
    """Settings page for API key and app configuration."""

    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="#f8fafc", corner_radius=0, **kwargs)

        container = ctk.CTkScrollableFrame(self, fg_color="transparent")
        container.pack(fill="both", expand=True)

        # ── Header ──────────────────────────────────────────────
        ctk.CTkLabel(
            container,
            text="Settings",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0f172a",
        ).pack(anchor="w", padx=32, pady=(24, 4))

        ctk.CTkLabel(
            container,
            text="Configure your API keys and application preferences.",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color="#64748b",
        ).pack(anchor="w", padx=32, pady=(0, 24))

        # ── API Key Card ────────────────────────────────────────
        card = ctk.CTkFrame(
            container,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#e2e8f0",
        )
        card.pack(fill="x", padx=32, pady=(0, 16))

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            inner,
            text="🔑  Google Gemini API Key",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color="#1e293b",
        ).pack(anchor="w", pady=(0, 4))

        ctk.CTkLabel(
            inner,
            text="Get your API key from Google AI Studio (aistudio.google.com)",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#64748b",
        ).pack(anchor="w", pady=(0, 12))

        # API Key entry row
        key_row = ctk.CTkFrame(inner, fg_color="transparent")
        key_row.pack(fill="x")

        self.api_entry = ctk.CTkEntry(
            key_row,
            placeholder_text="Enter your Gemini API key...",
            height=40,
            corner_radius=8,
            border_width=1,
            border_color="#e2e8f0",
            fg_color="#f8fafc",
            show="•",
            font=ctk.CTkFont(family="Segoe UI", size=13),
        )
        self.api_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        # Load existing key
        existing_key = config.get("api_key", "")
        if existing_key:
            self.api_entry.insert(0, existing_key)

        self.toggle_btn = ctk.CTkButton(
            key_row,
            text="👁",
            width=40,
            height=40,
            corner_radius=8,
            fg_color="#f1f5f9",
            hover_color="#e2e8f0",
            text_color="#475569",
            font=ctk.CTkFont(size=14),
            command=self._toggle_visibility,
        )
        self.toggle_btn.pack(side="left", padx=(0, 8))

        self.save_btn = ctk.CTkButton(
            key_row,
            text="Save Key",
            width=100,
            height=40,
            corner_radius=8,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            command=self._save_key,
        )
        self.save_btn.pack(side="left")

        # Status message
        self.status_label = ctk.CTkLabel(
            inner,
            text="",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#22c55e",
        )
        self.status_label.pack(anchor="w", pady=(8, 0))

        self._key_visible = False

        # ── About Card ──────────────────────────────────────────
        about_card = ctk.CTkFrame(
            container,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#e2e8f0",
        )
        about_card.pack(fill="x", padx=32, pady=(0, 16))

        about_inner = ctk.CTkFrame(about_card, fg_color="transparent")
        about_inner.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            about_inner,
            text="ℹ️  About Clean SEO",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color="#1e293b",
        ).pack(anchor="w", pady=(0, 8))

        ctk.CTkLabel(
            about_inner,
            text="Clean SEO is an AI-powered tool that automatically optimizes\n"
                 "your HTML files for search engines. It uses Google Gemini to\n"
                 "generate SEO-friendly titles, descriptions, headings, and alt tags.",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#64748b",
            justify="left",
        ).pack(anchor="w")

    def _toggle_visibility(self):
        """Toggle API key visibility."""
        self._key_visible = not self._key_visible
        self.api_entry.configure(show="" if self._key_visible else "•")
        self.toggle_btn.configure(text="🙈" if self._key_visible else "👁")

    def _save_key(self):
        """Save the API key to config."""
        key = self.api_entry.get().strip()
        if key:
            config.set_value("api_key", key)
            self.status_label.configure(text="✓ API key saved successfully!", text_color="#22c55e")
        else:
            self.status_label.configure(text="⚠ Please enter a valid API key", text_color="#ef4444")
