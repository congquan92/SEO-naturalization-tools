"""
Log Panel Component - Scrollable real-time log display.
"""

import customtkinter as ctk
from datetime import datetime


class LogPanel(ctk.CTkFrame):
    """Real-time scrollable log panel for optimization progress."""

    def __init__(self, master, **kwargs):
        super().__init__(master, corner_radius=12, fg_color="white", border_width=1, border_color="#e2e8f0", **kwargs)

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=16, pady=(12, 0))

        ctk.CTkLabel(
            header,
            text="📋 Optimization Log",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            text_color="#1e293b",
        ).pack(side="left")

        self.clear_btn = ctk.CTkButton(
            header,
            text="Clear",
            width=60,
            height=26,
            corner_radius=6,
            fg_color="transparent",
            hover_color="#fee2e2",
            text_color="#ef4444",
            font=ctk.CTkFont(size=11),
            command=self.clear,
        )
        self.clear_btn.pack(side="right")

        # Progress bar
        self.progress = ctk.CTkProgressBar(
            self,
            height=4,
            corner_radius=2,
            fg_color="#e2e8f0",
            progress_color="#2563eb",
        )
        self.progress.pack(fill="x", padx=16, pady=(8, 4))
        self.progress.set(0)

        # Scrollable log area
        self.log_text = ctk.CTkTextbox(
            self,
            font=ctk.CTkFont(family="Consolas", size=12),
            fg_color="#f8fafc",
            text_color="#334155",
            corner_radius=8,
            border_width=0,
            wrap="word",
            state="disabled",
            height=180,
        )
        self.log_text.pack(fill="both", expand=True, padx=16, pady=(4, 12))

    def append(self, message: str, timestamp: str = None):
        """Add a log entry."""
        if timestamp is None:
            timestamp = datetime.now().strftime("%H:%M:%S")

        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def set_progress(self, value: float):
        """Set progress bar (0.0 to 1.0)."""
        self.progress.set(max(0.0, min(1.0, value)))

    def clear(self):
        """Clear all log entries."""
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")
        self.progress.set(0)
