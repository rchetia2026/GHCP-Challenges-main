"""Console UI for Memory Match game."""

import time
from engine.game import GameEngine


class ConsoleGame:
    """Manages the console-based user interface and game loop."""

    def __init__(self, grid_size=4):
        """
        Initialize the console game.

        Args:
            grid_size: Size of the grid (4, 6, or 8)
        """
        self.engine = GameEngine(grid_size)
        self.grid_size = grid_size
        self.start_time = time.time()

    def display_header(self):
        """Display game header."""
        print("\n" + "=" * 50)
        print("🧠 MEMORY MATCH ARENA 🧠".center(50))
        print("=" * 50 + "\n")

    def display_grid(self):
        """Display the current game grid."""
        state = self.engine.get_game_state()
        grid = state["grid"]

        # Display column indices
        print("   ", end="")
        for col in range(self.grid_size):
            print(f"  {col} ", end="")
        print()

        # Display grid rows
        for row_idx, row in enumerate(grid):
            print(f"{row_idx}: ", end="")
            for status, symbol in row:
                if status == "matched":
                    print(f" {symbol} ", end="")
                elif status == "flipped":
                    print(f" {symbol} ", end="")
                else:  # hidden
                    print(" ⬜ ", end="")
            print()

        print()

    def display_stats(self):
        """Display game statistics."""
        state = self.engine.get_game_state()
        elapsed = int(time.time() - self.start_time)
        mins, secs = divmod(elapsed, 60)
        print(f"Pairs matched: {state['matched_pairs']}/{state['total_pairs']}")
        print(f"Moves: {state['move_count']}")
        print(f"Time:  {mins:02d}:{secs:02d}")
        print()

    def get_player_input(self):
        """
        Get and validate player input (row and column).

        Returns:
            Tuple of (row, col) or None if player wants to quit
        """
        while True:
            try:
                user_input = input("Enter row and column (e.g., '0 0') or 'q' to quit: ").strip()

                if user_input.lower() == "q":
                    return None

                parts = user_input.split()
                if len(parts) != 2:
                    print("❌ Please enter two numbers separated by a space.\n")
                    continue

                row, col = int(parts[0]), int(parts[1])

                if not (0 <= row < self.grid_size and 0 <= col < self.grid_size):
                    print(
                        f"❌ Invalid position. Please use 0-{self.grid_size - 1} for row and column.\n"
                    )
                    continue

                return (row, col)

            except ValueError:
                print("❌ Please enter valid numbers.\n")
            except KeyboardInterrupt:
                print("\n\nGame interrupted.")
                return None

    def display_feedback(self, is_match):
        """
        Display feedback for a completed turn.

        Args:
            is_match: True if cards matched, False if they don't
        """
        if is_match:
            print("✅ Match found! Cards stay revealed.\n")
            time.sleep(1)
        else:
            print("❌ No match. Cards flip back...\n")
            time.sleep(2)  # Delay before flipping back
            self.display_grid()

    def display_game_over(self):
        """Display game completion message."""
        print("=" * 50)
        print("🎉 CONGRATULATIONS! YOU WON! 🎉".center(50))
        print("=" * 50)
        state = self.engine.get_game_state()
        elapsed = int(time.time() - self.start_time)
        mins, secs = divmod(elapsed, 60)
        print(f"\nAll {state['total_pairs']} pairs matched in {state['move_count']} moves!")
        print(f"Time: {mins:02d}:{secs:02d}")
        if state['move_count'] > 0:
            efficiency = (state['total_pairs'] / state['move_count']) * 100
            rating = ("Excellent" if efficiency >= 80 else
                      "Good"      if efficiency >= 60 else
                      "Fair"      if efficiency >= 40 else "Keep Practicing")
            print(f"Efficiency: {efficiency:.0f}% — {rating}")
        print()

    def play_turn(self):
        """
        Execute a single turn: get 2 flips from player and check for match.

        Returns:
            True if turn completed successfully, False if player quit or error
        """
        turn_completed = False  # Bug fix: only count moves for fully completed turns

        # First flip
        print("Flip card 1:")
        move1 = self.get_player_input()
        if move1 is None:
            return False

        try:
            self.engine.flip_card(move1[0], move1[1])
            self.display_grid()
        except ValueError as e:
            print(f"❌ Error: {e}\n")
            # Bug fix: reset card state before clearing the tracking list to avoid orphaned flipped cards
            for _, _, card in self.engine.flipped_cards:
                card.reset()
            self.engine.flipped_cards.clear()
            return True  # Continue turn, restart

        # Second flip
        print("Flip card 2:")
        move2 = self.get_player_input()
        if move2 is None:
            return False

        try:
            self.engine.flip_card(move2[0], move2[1])
            self.display_grid()
        except ValueError as e:
            print(f"❌ Error: {e}\n")
            # Bug fix: reset card state before clearing the tracking list to avoid orphaned flipped cards
            for _, _, card in self.engine.flipped_cards:
                card.reset()
            self.engine.flipped_cards.clear()
            return True  # Continue turn, restart

        # Check for match
        is_match = self.engine.check_match()
        turn_completed = True
        self.display_feedback(is_match)

        if not is_match:
            self.engine.reset_unmatched()
            # Bug fix: display_feedback(is_match=False) already calls display_grid(); removed duplicate call

        if turn_completed:
            self.engine.increment_move_count()
        return True

    def run_game_loop(self):
        """Main game loop."""
        self.display_header()
        print(f"Playing on a {self.grid_size}x{self.grid_size} grid.")
        print("Match all pairs to win!\n")

        while True:
            self.display_grid()
            self.display_stats()

            # Bug fix: play the turn first, then check for win so the winning move
            # is counted before the game-over screen and a quit can't trigger a false win
            if not self.play_turn():
                print("\nThanks for playing!")
                break

            if self.engine.is_game_won():
                self.display_grid()
                self.display_stats()
                self.display_game_over()
                break

        # Ask to play again
        while True:
            again = input("\nPlay again? (yes/no): ").strip().lower()
            if again in ("yes", "y"):
                self.engine.reset_game()
                self.start_time = time.time()
                self.run_game_loop()
                break
            elif again in ("no", "n", "q"):
                print("\nThanks for playing Memory Match Arena! 👋\n")
                break
            else:
                print("Please enter 'yes' or 'no'.")
