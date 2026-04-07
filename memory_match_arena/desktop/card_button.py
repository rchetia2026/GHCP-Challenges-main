"""Custom CardButton widget for Memory Match game."""

import tkinter as tk
from .styles import (
    COLOR_HIDDEN,
    COLOR_FLIPPED,
    COLOR_MATCHED,
    COLOR_BUTTON_BG,
    COLOR_TEXT,
    COLOR_MATCHED_TEXT,
    BUTTON_SIZE,
    BUTTON_FONT_SIZE,
    CARD_HIDDEN,
)


class CardButton(tk.Button):
    """Custom button widget representing a game card."""

    def __init__(self, parent, row, col, on_click_callback, size=BUTTON_SIZE):
        """
        Initialize a card button.

        Args:
            parent: Parent widget
            row: Row index in grid
            col: Column index in grid
            on_click_callback: Function to call when button is clicked
            size: Size of button in pixels
        """
        self.row = row
        self.col = col
        self.size = size
        self.state_display = "hidden"  # "hidden", "flipped", "matched"
        self.symbol = None  # Current symbol displayed

        # Create button with fixed character size
        super().__init__(
            parent,
            text=CARD_HIDDEN,
            font=("Arial", BUTTON_FONT_SIZE, "bold"),
            width=4,
            height=2,
            bg=COLOR_HIDDEN,
            fg=COLOR_TEXT,
            relief=tk.RAISED,
            bd=2,
            cursor="hand2",
            command=lambda: on_click_callback(self.row, self.col),
        )

    def show_card(self, symbol):
        """
        Display the card with a symbol (flipped state).

        Args:
            symbol: The symbol to display (emoji)
        """
        self.symbol = symbol
        self.state_display = "flipped"
        self.config(text=symbol, bg=COLOR_FLIPPED, fg=COLOR_TEXT)

    def hide_card(self):
        """Hide the card (show as face-down, ⬜)."""
        self.symbol = None
        self.state_display = "hidden"
        self.config(text=CARD_HIDDEN, bg=COLOR_HIDDEN, fg=COLOR_TEXT)

    def match_card(self):
        """Mark card as matched (stays visible but grayed out)."""
        self.state_display = "matched"
        self.config(bg=COLOR_MATCHED, fg=COLOR_MATCHED_TEXT, state="disabled")

    def reset(self):
        """Reset card to hidden state and enable."""
        self.symbol = None
        self.state_display = "hidden"
        self.config(text=CARD_HIDDEN, bg=COLOR_HIDDEN, fg=COLOR_TEXT, state="normal")

    def enable(self):
        """Enable button for clicking."""
        self.config(state="normal")

    def disable(self):
        """Disable button to prevent clicking."""
        self.config(state="disabled")

    def is_hidden(self):
        """Check if card is in hidden state."""
        return self.state_display == "hidden"

    def is_flipped(self):
        """Check if card is in flipped state."""
        return self.state_display == "flipped"

    def is_matched(self):
        """Check if card is in matched state."""
        return self.state_display == "matched"
