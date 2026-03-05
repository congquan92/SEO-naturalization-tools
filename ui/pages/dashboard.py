"""
Dashboard Page - Main "New Optimization" view.
"""

import os
import threading
import customtkinter as ctk
from tkinter import filedialog

from ui.components.file_card import FileCard
from ui.components.input_card import InputCard
from ui.components.log_panel import LogPanel
from core.engine import SEOEngine
from utils import config


class DashboardPage(ctk.CTkFrame):
    """Main optimization page matching the reference screenshot design."""

    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="#f8fafc", corner_radius=0, **kwargs)
        self._is_processing = False

        # ── Scrollable container ────────────────────────────────
        self.container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#cbd5e1",
            scrollbar_button_hover_color="#94a3b8",
        )
        self.container.pack(fill="both", expand=True, padx=0, pady=0)

        # ── Header ──────────────────────────────────────────────
        header = ctk.CTkFrame(self.container, fg_color="transparent")
        header.pack(fill="x", padx=32, pady=(24, 20))

        ctk.CTkLabel(
            header,
            text="New Optimization",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color="#0f172a",
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Configure your HTML file parameters for automated processing.",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color="#64748b",
        ).pack(anchor="w", pady=(4, 0))

        # ── File Card ───────────────────────────────────────────
        self.file_card = FileCard(
            self.container,
            on_change_file=self._select_file,
        )
        self.file_card.pack(fill="x", padx=32, pady=(0, 20))

        # ── Input Cards Row ─────────────────────────────────────
        cards_row = ctk.CTkFrame(self.container, fg_color="transparent")
        cards_row.pack(fill="x", padx=32, pady=(0, 16))
        cards_row.grid_columnconfigure((0, 1, 2), weight=1, uniform="cards")

        self.keyword_card = InputCard(
            cards_row,
            title="Target Keyword",
            placeholder="e.g. vegan leather boots",
            description="Main focus keyword for meta tags and density checks.",
        )
        self.keyword_card.grid(row=0, column=0, padx=(0, 8), sticky="nsew")

        self.brand_card = InputCard(
            cards_row,
            title="Brand Name",
            placeholder="e.g. SoleCraft",
            description="Appended to title tags and used in schema markup.",
        )
        self.brand_card.grid(row=0, column=1, padx=8, sticky="nsew")

        self.location_card = InputCard(
            cards_row,
            title="Target Location",
            placeholder="e.g. Portland, OR",
            description="Optional. Helps with local SEO geo-tagging.",
        )
        self.location_card.grid(row=0, column=2, padx=(8, 0), sticky="nsew")

        # ── Advanced Configuration (Collapsible) ────────────────
        self._advanced_open = False
        self.advanced_toggle = ctk.CTkButton(
            self.container,
            text="  ⚙️  Advanced Configuration                                                                                              ▸",
            anchor="w",
            height=44,
            corner_radius=12,
            fg_color="white",
            hover_color="#f1f5f9",
            text_color="#475569",
            border_width=1,
            border_color="#e2e8f0",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            command=self._toggle_advanced,
        )
        self.advanced_toggle.pack(fill="x", padx=32, pady=(0, 8))

        # Advanced panel (hidden by default)
        self.advanced_panel = ctk.CTkFrame(
            self.container,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#e2e8f0",
        )

        adv_inner = ctk.CTkFrame(self.advanced_panel, fg_color="transparent")
        adv_inner.pack(fill="x", padx=16, pady=14)

        ctk.CTkLabel(
            adv_inner,
            text="TARGET AUDIENCE",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#64748b",
        ).pack(anchor="w", pady=(0, 4))

        self.audience_entry = ctk.CTkEntry(
            adv_inner,
            placeholder_text="e.g. Young professionals aged 25-35 interested in sustainable fashion",
            height=36,
            corner_radius=8,
            border_width=1,
            border_color="#e2e8f0",
            fg_color="#f8fafc",
            font=ctk.CTkFont(family="Segoe UI", size=13),
        )
        self.audience_entry.pack(fill="x")

        # ── Log Panel ───────────────────────────────────────────
        self.log_panel = LogPanel(self.container)
        self.log_panel.pack(fill="x", padx=32, pady=(8, 16))

        # ── Bottom Bar ──────────────────────────────────────────
        bottom = ctk.CTkFrame(self, fg_color="#f8fafc", height=56)
        bottom.pack(fill="x", side="bottom")
        bottom.pack_propagate(False)

        inner_bottom = ctk.CTkFrame(bottom, fg_color="transparent")
        inner_bottom.pack(fill="both", expand=True, padx=32, pady=10)

        # Status indicator
        self.status_frame = ctk.CTkFrame(inner_bottom, fg_color="transparent")
        self.status_frame.pack(side="left")

        self.status_dot = ctk.CTkLabel(
            self.status_frame,
            text="●",
            font=ctk.CTkFont(size=10),
            text_color="#22c55e",
        )
        self.status_dot.pack(side="left", padx=(0, 6))

        self.status_label = ctk.CTkLabel(
            self.status_frame,
            text="System Ready",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#64748b",
        )
        self.status_label.pack(side="left")

        # Clear form button
        self.clear_btn = ctk.CTkButton(
            inner_bottom,
            text="Clear Form",
            width=100,
            height=36,
            corner_radius=8,
            fg_color="transparent",
            hover_color="#e2e8f0",
            text_color="#475569",
            border_width=1,
            border_color="#e2e8f0",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            command=self._clear_form,
        )
        self.clear_btn.pack(side="right", padx=(12, 0))

        # RUN button
        self.run_btn = ctk.CTkButton(
            inner_bottom,
            text="✦  Run SEO Magic",
            width=170,
            height=36,
            corner_radius=8,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            command=self._run_seo,
        )
        self.run_btn.pack(side="right")

    # ── Actions ─────────────────────────────────────────────────

    def _select_file(self):
        """Open file dialog to select an HTML file."""
        last_dir = config.get("last_directory", "")
        file_path = filedialog.askopenfilename(
            title="Select HTML File",
            initialdir=last_dir if last_dir else None,
            filetypes=[("HTML files", "*.html *.htm"), ("All files", "*.*")],
        )
        if file_path:
            self.file_card.set_file(file_path)
            config.set_value("last_directory", os.path.dirname(file_path))

    def _toggle_advanced(self):
        """Toggle the advanced configuration panel."""
        self._advanced_open = not self._advanced_open
        if self._advanced_open:
            self.advanced_panel.pack(fill="x", padx=32, pady=(0, 8), after=self.advanced_toggle)
            self.advanced_toggle.configure(
                text="  ⚙️  Advanced Configuration                                                                                              ▾"
            )
        else:
            self.advanced_panel.pack_forget()
            self.advanced_toggle.configure(
                text="  ⚙️  Advanced Configuration                                                                                              ▸"
            )

    def _clear_form(self):
        """Reset all form fields."""
        self.file_card.clear()
        self.keyword_card.clear()
        self.brand_card.clear()
        self.location_card.clear()
        self.audience_entry.delete(0, "end")
        self.log_panel.clear()
        self._set_status("System Ready", "green")

    def _set_status(self, text: str, color: str = "green"):
        """Update the bottom status bar."""
        color_map = {
            "green": "#22c55e",
            "blue": "#2563eb",
            "red": "#ef4444",
            "yellow": "#f59e0b",
        }
        self.status_dot.configure(text_color=color_map.get(color, color))
        self.status_label.configure(text=text)

    def _run_seo(self):
        """Validate inputs and run SEO optimization in a background thread."""
        if self._is_processing:
            return

        # Validate
        file_path = self.file_card.file_path
        if not file_path or not os.path.exists(file_path):
            self._set_status("⚠ Please select an HTML file first", "red")
            return

        keyword = self.keyword_card.get()
        if not keyword:
            self._set_status("⚠ Please enter a target keyword", "red")
            return

        brand = self.brand_card.get()
        if not brand:
            self._set_status("⚠ Please enter a brand name", "red")
            return

        api_key = config.get("api_key", "")
        if not api_key:
            self._set_status("⚠ Please set your API key in Settings", "red")
            return

        location = self.location_card.get()
        audience = self.audience_entry.get().strip()

        # Start processing
        self._is_processing = True
        self.run_btn.configure(state="disabled", text="⏳ Processing...")
        self._set_status("Processing...", "blue")
        self.log_panel.clear()

        def worker():
            try:
                engine = SEOEngine(api_key)

                def on_log(msg, pct):
                    self.after(0, lambda m=msg, p=pct: self._on_progress(m, p))

                output = engine.process_file(
                    file_path=file_path,
                    keyword=keyword,
                    brand=brand,
                    location=location,
                    audience=audience,
                    on_log=on_log,
                )
                self.after(0, lambda: self._on_complete(output))
            except Exception as e:
                self.after(0, lambda err=str(e): self._on_error(err))

        thread = threading.Thread(target=worker, daemon=True)
        thread.start()

    def _on_progress(self, message: str, percent: int):
        """Handle progress callback from the engine."""
        self.log_panel.append(message)
        self.log_panel.set_progress(percent / 100.0)

    def _on_complete(self, output_path: str):
        """Handle successful completion."""
        self._is_processing = False
        self.run_btn.configure(state="normal", text="✦  Run SEO Magic")
        self._set_status("✓ Optimization Complete!", "green")
        self.log_panel.append(f"\n📁 Output saved to:\n   {output_path}")

    def _on_error(self, error: str):
        """Handle error during processing."""
        self._is_processing = False
        self.run_btn.configure(state="normal", text="✦  Run SEO Magic")
        self._set_status("✗ Error occurred", "red")
        self.log_panel.append(f"\n❌ ERROR: {error}")
