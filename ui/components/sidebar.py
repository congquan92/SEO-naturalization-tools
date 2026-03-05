"""
Sidebar Navigation Component
"""

import customtkinter as ctk


class Sidebar(ctk.CTkFrame):
    """Left sidebar with navigation buttons."""

    # Color scheme
    BG_COLOR = "#f0f4f8"
    ACTIVE_BG = "#dbeafe"
    ACTIVE_TEXT = "#2563eb"
    INACTIVE_TEXT = "#64748b"
    BRAND_COLOR = "#2563eb"

    NAV_ITEMS = [
        {"id": "dashboard", "label": "Dashboard", "icon": "📊"},
        {"id": "history",   "label": "History",   "icon": "🕐"},
        {"id": "templates", "label": "Templates", "icon": "📄"},
    ]

    def __init__(self, master, on_navigate=None, **kwargs):
        super().__init__(master, width=180, corner_radius=0, fg_color=self.BG_COLOR, **kwargs)
        self.on_navigate = on_navigate
        self._active_id = "dashboard"
        self._buttons = {}

        self.pack_propagate(False)

        # ── Brand header ────────────────────────────────────────
        brand_frame = ctk.CTkFrame(self, fg_color="transparent")
        brand_frame.pack(fill="x", padx=16, pady=(20, 30))

        ctk.CTkLabel(
            brand_frame,
            text="⚡",
            font=ctk.CTkFont(size=20),
            text_color=self.BRAND_COLOR,
        ).pack(side="left", padx=(0, 6))

        ctk.CTkLabel(
            brand_frame,
            text="Clean SEO",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color="#1e293b",
        ).pack(side="left")

        # ── Nav buttons ─────────────────────────────────────────
        for item in self.NAV_ITEMS:
            btn = self._create_nav_button(item)
            btn.pack(fill="x", padx=10, pady=2)
            self._buttons[item["id"]] = btn

        self._update_active_style()

        # ── Bottom section ───────────────────────────────────────
        spacer = ctk.CTkFrame(self, fg_color="transparent")
        spacer.pack(fill="both", expand=True)

        # Settings button
        settings_btn = self._create_nav_button(
            {"id": "settings", "label": "Settings", "icon": "⚙️"}
        )
        settings_btn.pack(fill="x", padx=10, pady=2)
        self._buttons["settings"] = settings_btn

        # Version label
        ctk.CTkLabel(
            self,
            text="v1.0.0 • Local",
            font=ctk.CTkFont(size=11),
            text_color="#94a3b8",
        ).pack(side="bottom", padx=16, pady=(4, 16))

    def _create_nav_button(self, item: dict) -> ctk.CTkButton:
        """Create a sidebar navigation button."""
        btn = ctk.CTkButton(
            self,
            text=f"  {item['icon']}  {item['label']}",
            anchor="w",
            height=36,
            corner_radius=8,
            font=ctk.CTkFont(family="Segoe UI", size=13),
            fg_color="transparent",
            hover_color="#e2e8f0",
            text_color=self.INACTIVE_TEXT,
            command=lambda i=item["id"]: self._on_click(i),
        )
        return btn

    def _on_click(self, item_id: str):
        """Handle nav button click."""
        self._active_id = item_id
        self._update_active_style()
        if self.on_navigate:
            self.on_navigate(item_id)

    def _update_active_style(self):
        """Highlight the active button."""
        for item_id, btn in self._buttons.items():
            if item_id == self._active_id:
                btn.configure(
                    fg_color=self.ACTIVE_BG,
                    text_color=self.ACTIVE_TEXT,
                    font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
                )
            else:
                btn.configure(
                    fg_color="transparent",
                    text_color=self.INACTIVE_TEXT,
                    font=ctk.CTkFont(family="Segoe UI", size=13),
                )

    def set_active(self, item_id: str):
        """Programmatically set the active page."""
        self._active_id = item_id
        self._update_active_style()
