"""
Templates Page - Placeholder for SEO templates.
"""

import customtkinter as ctk


class TemplatesPage(ctk.CTkFrame):
    """Placeholder page for SEO optimization templates."""

    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="#f8fafc", corner_radius=0, **kwargs)

        # Header
        ctk.CTkLabel(
            self,
            text="Templates",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0f172a",
        ).pack(anchor="w", padx=32, pady=(24, 4))

        ctk.CTkLabel(
            self,
            text="Save and reuse your optimization presets.",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color="#64748b",
        ).pack(anchor="w", padx=32, pady=(0, 24))

        # Empty state
        empty_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=12, border_width=1, border_color="#e2e8f0")
        empty_frame.pack(fill="x", padx=32, pady=(0, 16))

        ctk.CTkLabel(
            empty_frame,
            text="📄",
            font=ctk.CTkFont(size=40),
        ).pack(pady=(40, 8))

        ctk.CTkLabel(
            empty_frame,
            text="No templates created yet",
            font=ctk.CTkFont(family="Segoe UI", size=15, weight="bold"),
            text_color="#475569",
        ).pack()

        ctk.CTkLabel(
            empty_frame,
            text="Create templates to quickly apply common\nSEO configurations to your files.",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#94a3b8",
            justify="center",
        ).pack(pady=(4, 40))
