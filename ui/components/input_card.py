"""
Input Card Component - Labeled text entry with description.
"""

import customtkinter as ctk


class InputCard(ctk.CTkFrame):
    """A styled input card with title, placeholder, and description text."""

    def __init__(
        self,
        master,
        title: str = "LABEL",
        placeholder: str = "Enter value...",
        description: str = "",
        **kwargs,
    ):
        super().__init__(
            master,
            corner_radius=12,
            fg_color="white",
            border_width=1,
            border_color="#e2e8f0",
            **kwargs,
        )

        inner = ctk.CTkFrame(self, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=16, pady=14)

        # Title label
        ctk.CTkLabel(
            inner,
            text=title.upper(),
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
            text_color="#64748b",
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        # Text entry
        self.entry = ctk.CTkEntry(
            inner,
            placeholder_text=placeholder,
            height=36,
            corner_radius=8,
            border_width=1,
            border_color="#e2e8f0",
            fg_color="#f8fafc",
            text_color="#1e293b",
            font=ctk.CTkFont(family="Segoe UI", size=13),
        )
        self.entry.pack(fill="x", pady=(0, 6))

        # Description
        if description:
            ctk.CTkLabel(
                inner,
                text=description,
                font=ctk.CTkFont(family="Segoe UI", size=11),
                text_color="#94a3b8",
                anchor="w",
                wraplength=200,
                justify="left",
            ).pack(fill="x")

    def get(self) -> str:
        """Get the current entry value."""
        return self.entry.get().strip()

    def set(self, value: str):
        """Set the entry value."""
        self.entry.delete(0, "end")
        self.entry.insert(0, value)

    def clear(self):
        """Clear the entry."""
        self.entry.delete(0, "end")
