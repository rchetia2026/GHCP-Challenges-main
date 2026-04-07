"""Core game engine for Memory Match Arena."""

import random
from .card import Card

# Color theme: 8 unique colors for 4x4 grid
COLORS = ["🔴", "🔵", "🟢", "🟡", "🟠", "🟣", "🔷", "🔶"]
# Extended colors for larger grids: 6x6 (12 unique colors) and 8x8 (16 unique colors)
COLORS_EXTENDED = COLORS + ["🟥", "🟩", "🟦", "🟪"]


class GameEngine:
    """Core game logic for Memory Match."""

    def __init__(self, grid_size=4):
        """
        Initialize the game engine.

        Args:
            grid_size: Size of the grid (4, 6, or 8 for 4x4, 6x6, 8x8)

        Raises:
            ValueError: If grid_size is not 4, 6, or 8
        """
        if grid_size not in (4, 6, 8):
            raise ValueError("grid_size must be 4, 6, or 8")

        self.grid_size = grid_size
        self.grid = []
        self.flipped_cards = []  # Track currently flipped cards (max 2)
        self.matched_pairs = 0
        self.total_pairs = (grid_size * grid_size) // 2
        self.move_count = 0

        self._initialize_grid()

    def _initialize_grid(self):
        """Create and shuffle the game grid with card pairs."""
        # Determine available colors based on grid size
        if self.grid_size == 4:
            colors = COLORS[:8]  # 8 colors for 8 cards (4 pairs)
        elif self.grid_size == 6:
            colors = COLORS_EXTENDED[:12]  # 12 colors for 18 cards (9 pairs)
        else:  # grid_size == 8
            colors = COLORS_EXTENDED[:16]  # 16 colors for 32 cards (16 pairs)

        # Create pairs of cards
        deck = []
        for color in colors:
            deck.extend([Card(color), Card(color)])

        # Shuffle the deck
        random.shuffle(deck)

        # Organize into 2D grid
        self.grid = [
            deck[i * self.grid_size : (i + 1) * self.grid_size]
            for i in range(self.grid_size)
        ]

    def flip_card(self, row, col):
        """
        Flip a single card at the given position.

        Args:
            row: Row index (0-based)
            col: Column index (0-based)

        Returns:
            The Card object at that position

        Raises:
            ValueError: If position is invalid or card is already matched/flipped
        """
        if not (0 <= row < self.grid_size and 0 <= col < self.grid_size):
            raise ValueError(
                f"Invalid position: ({row}, {col}). Grid size is {self.grid_size}x{self.grid_size}"
            )

        card = self.grid[row][col]

        if card.is_matched:
            raise ValueError(f"Card at ({row}, {col}) is already matched")

        if card.is_flipped:
            raise ValueError(f"Card at ({row}, {col}) is already flipped")

        card.flip()
        self.flipped_cards.append((row, col, card))

        return card

    def check_match(self):
        """
        Check if the two flipped cards match.

        Returns:
            True if cards match, False otherwise

        Raises:
            ValueError: If not exactly 2 cards are flipped
        """
        if len(self.flipped_cards) != 2:
            raise ValueError("Must have exactly 2 flipped cards to check for match")

        card1 = self.flipped_cards[0][2]
        card2 = self.flipped_cards[1][2]

        if card1.symbol == card2.symbol:
            # Match found
            card1.match()
            card2.match()
            self.matched_pairs += 1
            self.flipped_cards.clear()
            return True
        else:
            # No match
            return False

    def reset_unmatched(self):
        """Reset the two flipped cards if they don't match (call after check_match returned False)."""
        if len(self.flipped_cards) == 2:
            self.flipped_cards[0][2].reset()
            self.flipped_cards[1][2].reset()
            self.flipped_cards.clear()

    def get_game_state(self):
        """
        Get the current game state for rendering.

        Returns:
            Dictionary with grid state and game information
        """
        grid_state = []
        for row in self.grid:
            row_state = []
            for card in row:
                if card.is_matched:
                    row_state.append(("matched", card.symbol))
                elif card.is_flipped:
                    row_state.append(("flipped", card.symbol))
                else:
                    row_state.append(("hidden", "?"))
            grid_state.append(row_state)

        return {
            "grid": grid_state,
            "matched_pairs": self.matched_pairs,
            "total_pairs": self.total_pairs,
            "move_count": self.move_count,
            "game_won": self.is_game_won(),
            "flipped_count": len(self.flipped_cards),
        }

    def is_game_won(self):
        """Check if all pairs have been matched."""
        return self.matched_pairs == self.total_pairs

    def can_flip(self):
        """Check if player can flip another card (max 2 per turn)."""
        return len(self.flipped_cards) < 2

    def is_turn_complete(self):
        """Check if the turn is complete (2 cards flipped)."""
        return len(self.flipped_cards) == 2

    def increment_move_count(self):
        """Increment the move count."""
        self.move_count += 1

    def reset_game(self):
        """Reset the game to initial state."""
        self.grid = []
        self.flipped_cards = []
        self.matched_pairs = 0
        self.move_count = 0
        self._initialize_grid()
