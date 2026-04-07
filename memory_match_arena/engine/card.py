"""Card class for Memory Match game."""


class Card:
    """Represents a single card in the memory game."""

    def __init__(self, symbol):
        """
        Initialize a card.

        Args:
            symbol: The card's symbol (color name, e.g., "RED", "BLUE")
        """
        self.symbol = symbol
        self.is_flipped = False
        self.is_matched = False

    def flip(self):
        """Flip the card (if not already matched)."""
        if not self.is_matched:
            self.is_flipped = not self.is_flipped

    def reset(self):
        """Reset card to face-down state (if not matched)."""
        if not self.is_matched:
            self.is_flipped = False

    def match(self):
        """Mark this card as matched."""
        self.is_matched = True
        self.is_flipped = True

    def __repr__(self):
        """String representation for debugging."""
        status = "matched" if self.is_matched else ("flipped" if self.is_flipped else "down")
        return f"Card({self.symbol}, {status})"
