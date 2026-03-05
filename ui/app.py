"""
Main App Window - Root window with sidebar and page routing.
"""

import customtkinter as ctk
from ui.components.sidebar import Sidebar
from ui.pages.dashboard import DashboardPage
from ui.pages.history import HistoryPage
from ui.pages.templates import TemplatesPage
from ui.pages.settings import SettingsPage


class App(ctk.CTk):
    """Root application window with sidebar navigation and page routing."""

    APP_TITLE = "Clean SEO - AI-Powered HTML Optimizer"
    APP_SIZE = (960, 640)
    MIN_SIZE = (800, 520)

    def __init__(self):
        super().__init__()

        # ── Window setup ────────────────────────────────────────
        self.title(self.APP_TITLE)
        self.geometry(f"{self.APP_SIZE[0]}x{self.APP_SIZE[1]}")
        self.minsize(*self.MIN_SIZE)
        self._center_window()

        # Use light appearance
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        # ── Layout ──────────────────────────────────────────────
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Sidebar
        self.sidebar = Sidebar(self, on_navigate=self._navigate)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Content area
        self.content_frame = ctk.CTkFrame(self, fg_color="#f8fafc", corner_radius=0)
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

        # ── Pages (lazy loaded) ─────────────────────────────────
        self._pages = {}
        self._current_page = None
        self._navigate("dashboard")

    def _navigate(self, page_id: str):
        """Switch to the specified page."""
        if self._current_page == page_id:
            return

        # Hide current page
        if self._current_page and self._current_page in self._pages:
            self._pages[self._current_page].grid_forget()

        # Create page if not cached
        if page_id not in self._pages:
            page_class = {
                "dashboard": DashboardPage,
                "history": HistoryPage,
                "templates": TemplatesPage,
                "settings": SettingsPage,
            }.get(page_id)

            if page_class:
                self._pages[page_id] = page_class(self.content_frame)

        # Show page
        if page_id in self._pages:
            self._pages[page_id].grid(row=0, column=0, sticky="nsew")
            self._current_page = page_id

    def _center_window(self):
        """Center the window on screen."""
        self.update_idletasks()
        w, h = self.APP_SIZE
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")
