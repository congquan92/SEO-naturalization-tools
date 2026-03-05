"""
File Card Component - Shows selected HTML file info.
"""

import os
import customtkinter as ctk


class FileCard(ctk.CTkFrame):
    """Card displaying selected HTML file with icon, name, size, and path."""

    def __init__(self, master, on_change_file=None, **kwargs):
        super().__init__(
            master,
            corner_radius=12,
            fg_color="#f0f7ff",
            border_width=1,
            border_color="#dbeafe",
            height=80,
            **kwargs,
        )
        self.on_change_file = on_change_file
        self.file_path = None

        self.pack_propagate(False)

        # ── Inner layout ────────────────────────────────
        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=12)

        # HTML Icon
        self.icon_label = ctk.CTkLabel(
            inner,
            text="HTML",
            width=48,
            height=48,
            corner_radius=8,
            fg_color="#2563eb",
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        )
        self.icon_label.pack(side="left", padx=(0, 12))

        # File info (name + size + path)
        info_frame = ctk.CTkFrame(inner, fg_color="transparent")
        info_frame.pack(side="left", fill="both", expand=True)

        self.name_label = ctk.CTkLabel(
            info_frame,
            text="No file selected",
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color="#1e293b",
            anchor="w",
        )
        self.name_label.pack(fill="x")

        self.detail_label = ctk.CTkLabel(
            info_frame,
            text="Click 'Change File' to select an HTML file",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color="#64748b",
            anchor="w",
        )
        self.detail_label.pack(fill="x")

        # Change file button
        self.change_btn = ctk.CTkButton(
            inner,
            text="Change File",
            width=100,
            height=32,
            corner_radius=6,
            fg_color="transparent",
            hover_color="#dbeafe",
            text_color="#2563eb",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            command=self._on_change,
        )
        self.change_btn.pack(side="right")

    def set_file(self, file_path: str):
        """Update the card with file information."""
        self.file_path = file_path
        name = os.path.basename(file_path)
        size = os.path.getsize(file_path)
        size_str = self._format_size(size)
        directory = os.path.dirname(file_path)

        # Shorten directory if too long
        if len(directory) > 40:
            directory = "..." + directory[-37:]

        self.name_label.configure(text=name)
        self.detail_label.configure(text=f"{size_str}   📁 {directory}")

    def clear(self):
        """Reset the card."""
        self.file_path = None
        self.name_label.configure(text="No file selected")
        self.detail_label.configure(text="Click 'Change File' to select an HTML file")

    def _on_change(self):
        if self.on_change_file:
            self.on_change_file()

    @staticmethod
    def _format_size(size_bytes: int) -> str:
        for unit in ['B', 'KB', 'MB']:
            if size_bytes < 1024:
                return f"{size_bytes:.0f}{unit}" if unit == 'B' else f"{size_bytes:.1f}{unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f}GB"
