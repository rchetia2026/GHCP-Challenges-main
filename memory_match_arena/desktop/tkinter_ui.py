"""Desktop GUI for Memory Match game using Tkinter."""

import tkinter as tk
from tkinter import messagebox, simpledialog
import time
from engine.game import GameEngine
from .card_button import CardButton
from .styles import (
    get_window_size,
    COLOR_WINDOW_BG,
    COLOR_BUTTON_BG,
    FONT_TITLE,
    FONT_STATS,
    FONT_BUTTON,
    BUTTON_SIZE,
    BUTTON_PADDING,
    GRID_MARGIN,
    TOOLBAR_HEIGHT,
    DELAY_AFTER_MISMATCH,
    DELAY_BEFORE_CHECK,
    DELAY_DISABLE_BUTTONS,
)


class DesktopGame:
    """Manages the desktop GUI and game logic integration."""

    def __init__(self, root, grid_size=4):
        """
        Initialize the desktop game.

        Args:
            root: Tkinter root window
            grid_size: Size of grid (4, 6, or 8)
        """
        self.root = root
        self.grid_size = grid_size
        self.engine = GameEngine(grid_size)
        self.card_buttons = []  # 2D array of CardButton widgets
        self.buttons_enabled = True
        self.animation_in_progress = False
        self.timer_seconds = 0
        self.timer_running = False

        self.setup_window()
        self.create_menu_bar()
        self.create_toolbar()
        self.create_card_grid()
        self.update_grid_display()
        self._bind_shortcuts()

    def setup_window(self):
        """Configure the main window."""
        width, height = get_window_size(self.grid_size)
        self.root.title("🧠 Memory Match Arena")
        self.root.geometry(f"{width}x{height}")
        self.root.config(bg=COLOR_WINDOW_BG)
        self.root.resizable(False, False)

    def create_menu_bar(self):
        """Create menu bar with File and Game menus."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Game (4×4)", command=lambda: self.new_game(4))
        file_menu.add_command(label="New Game (6×6)", command=lambda: self.new_game(6))
        file_menu.add_command(label="New Game (8×8)", command=lambda: self.new_game(8))
        file_menu.add_separator()
        file_menu.add_command(label="Quit", command=self.root.quit)

        # Game menu
        game_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Game", menu=game_menu)
        game_menu.add_command(label="Reset Game", command=self.reset_game)
        game_menu.add_command(label="Statistics", command=self.show_stats)

    def create_toolbar(self):
        """Create toolbar with game statistics."""
        self.toolbar = tk.Frame(self.root, bg=COLOR_BUTTON_BG, height=TOOLBAR_HEIGHT)
        self.toolbar.pack(side=tk.TOP, fill=tk.X, padx=GRID_MARGIN, pady=GRID_MARGIN)

        # Title
        title_label = tk.Label(
            self.toolbar, text="🧠 Memory Match Arena", font=FONT_TITLE, bg=COLOR_BUTTON_BG
        )
        title_label.pack(side=tk.TOP)

        # Stats frame
        stats_frame = tk.Frame(self.toolbar, bg=COLOR_BUTTON_BG)
        stats_frame.pack(side=tk.TOP)

        # Pairs matched
        self.pairs_label = tk.Label(
            stats_frame,
            text="Pairs: 0/0",
            font=FONT_STATS,
            bg=COLOR_BUTTON_BG,
        )
        self.pairs_label.pack(side=tk.LEFT, padx=20)

        # Moves
        self.moves_label = tk.Label(
            stats_frame,
            text="Moves: 0",
            font=FONT_STATS,
            bg=COLOR_BUTTON_BG,
        )
        self.moves_label.pack(side=tk.LEFT, padx=20)

        # Timer
        self.timer_label = tk.Label(
            stats_frame,
            text="Time: 00:00",
            font=FONT_STATS,
            bg=COLOR_BUTTON_BG,
        )
        self.timer_label.pack(side=tk.LEFT, padx=20)

        # Reset button
        reset_btn = tk.Button(
            stats_frame,
            text="Reset",
            font=FONT_STATS,
            command=self.reset_game,
            bg=COLOR_BUTTON_BG,
            relief=tk.RAISED,
        )
        reset_btn.pack(side=tk.LEFT, padx=10)

        self._start_timer()

    def _start_timer(self):
        """Start (or restart) the elapsed-time ticker."""
        self.timer_seconds = 0
        self.timer_running = True
        self._tick_timer()

    def _tick_timer(self):
        """Recurring 1-second callback that updates the timer label."""
        if not self.timer_running:
            return
        self.timer_seconds += 1
        mins, secs = divmod(self.timer_seconds, 60)
        self.timer_label.config(text=f"Time: {mins:02d}:{secs:02d}")
        self.root.after(1000, self._tick_timer)

    def _stop_timer(self):
        """Stop the ticker."""
        self.timer_running = False

    def _bind_shortcuts(self):
        """Bind keyboard shortcuts to game actions."""
        self.root.bind('<r>', lambda e: self.reset_game())
        self.root.bind('<R>', lambda e: self.reset_game())
        self.root.bind('<n>', lambda e: self._prompt_new_game())
        self.root.bind('<N>', lambda e: self._prompt_new_game())
        self.root.bind('<Escape>', lambda e: self.root.quit())

    def _prompt_new_game(self):
        """Ask the player for a grid size and start a new game."""
        size = simpledialog.askinteger(
            "New Game",
            "Choose grid size (4, 6, or 8):",
            initialvalue=self.grid_size,
            minvalue=4,
            maxvalue=8,
        )
        if size in (4, 6, 8):
            self.new_game(size)

    def create_card_grid(self):
        """Create the grid of card buttons."""
        # Clear any existing grid
        if self.card_buttons:
            for row in self.card_buttons:
                for button in row:
                    button.destroy()
            self.card_buttons.clear()

        # Create new grid frame
        if hasattr(self, "grid_frame"):
            self.grid_frame.destroy()
        self.grid_frame = tk.Frame(self.root, bg=COLOR_WINDOW_BG)
        self.grid_frame.pack(fill=tk.BOTH, expand=True, padx=GRID_MARGIN, pady=GRID_MARGIN)

        # Create buttons
        for row in range(self.grid_size):
            button_row = []
            for col in range(self.grid_size):
                btn = CardButton(
                    self.grid_frame,
                    row,
                    col,
                    self.on_card_click,
                    size=BUTTON_SIZE,
                )
                btn.grid(row=row, column=col, padx=BUTTON_PADDING, pady=BUTTON_PADDING)
                button_row.append(btn)
            self.card_buttons.append(button_row)

    def on_card_click(self, row, col):
        """
        Handle card button click.

        Args:
            row: Row of clicked card
            col: Column of clicked card
        """
        # Bug fix: set the guard flag and disable buttons as the very first action so
        # that any queued click events are blocked before any state is read or changed
        if self.animation_in_progress or not self.buttons_enabled:
            return
        self.animation_in_progress = True
        self.disable_all_buttons()

        try:
            # Check if we can flip this card
            card = self.engine.grid[row][col]
            if card.is_matched or card.is_flipped:
                self.enable_all_buttons()
                self.animation_in_progress = False
                return

            # Flip the card
            self.engine.flip_card(row, col)
            self.card_buttons[row][col].show_card(card.symbol)

            # Check if turn is complete (2 cards flipped)
            if self.engine.is_turn_complete():
                # Give a moment to see both cards
                self.root.after(DELAY_BEFORE_CHECK, self.check_turn_complete)
            else:
                self.enable_all_buttons()
                self.animation_in_progress = False

        except Exception:
            # Bug fix: reset any partially-modified engine state before re-enabling buttons
            for _, _, card in self.engine.flipped_cards:
                card.reset()
            self.engine.flipped_cards.clear()
            self.enable_all_buttons()
            self.animation_in_progress = False

    def check_turn_complete(self):
        """Check if flipped cards match and handle accordingly."""
        try:
            is_match = self.engine.check_match()
            self.engine.increment_move_count()

            if is_match:
                # Cards matched - update display and keep them visible
                for row, col, card in self.engine.flipped_cards:
                    self.card_buttons[row][col].match_card()
                self.engine.flipped_cards.clear()
                self.update_stats()

                # Check if game is won
                if self.engine.is_game_won():
                    self.root.after(500, self.show_win_dialog)
                else:
                    self.enable_all_buttons()
                    self.animation_in_progress = False
            else:
                # No match - flip cards back after delay
                self.root.after(DELAY_AFTER_MISMATCH, self.flip_back_cards)

        except Exception as e:
            print(f"Error checking turn: {e}")
            self.enable_all_buttons()
            self.animation_in_progress = False

    def flip_back_cards(self):
        """Flip non-matching cards back to hidden state."""
        try:
            for row, col, card in self.engine.flipped_cards:
                self.card_buttons[row][col].hide_card()
            self.engine.reset_unmatched()
            self.update_stats()
            self.enable_all_buttons()
            self.animation_in_progress = False
        except Exception as e:
            print(f"Error flipping back: {e}")
            self.enable_all_buttons()
            self.animation_in_progress = False

    def update_grid_display(self):
        """Update grid display to match engine state."""
        state = self.engine.get_game_state()
        for row_idx, row in enumerate(state["grid"]):
            for col_idx, (status, symbol) in enumerate(row):
                button = self.card_buttons[row_idx][col_idx]
                if status == "matched":
                    button.match_card()
                elif status == "flipped":
                    button.show_card(symbol)
                else:  # hidden
                    button.hide_card()

    def update_stats(self):
        """Update the stats display."""
        state = self.engine.get_game_state()
        self.pairs_label.config(
            text=f"Pairs: {state['matched_pairs']}/{state['total_pairs']}"
        )
        self.moves_label.config(text=f"Moves: {state['move_count']}")

    def show_win_dialog(self):
        """Show game won dialog."""
        self._stop_timer()
        state = self.engine.get_game_state()
        mins, secs = divmod(self.timer_seconds, 60)
        message = (
            f"🎉 Congratulations! 🎉\n\n"
            f"All {state['total_pairs']} pairs matched!\n"
            f"Moves: {state['move_count']}\n"
            f"Time:  {mins:02d}:{secs:02d}"
        )
        messagebox.showinfo("Game Won!", message + "\n\nClick OK to continue.")

        self.enable_all_buttons()
        self.animation_in_progress = False

    def disable_all_buttons(self):
        """Disable all card buttons."""
        for row in self.card_buttons:
            for button in row:
                if not button.is_matched():
                    button.disable()

    def enable_all_buttons(self):
        """Enable all non-matched card buttons."""
        for row in self.card_buttons:
            for button in row:
                if not button.is_matched():
                    button.enable()

    def reset_game(self):
        """Reset the current game."""
        self.engine.reset_game()
        self.update_grid_display()
        self.update_stats()
        self.enable_all_buttons()
        self.animation_in_progress = False
        self._start_timer()

    def new_game(self, grid_size):
        """Start a new game with different grid size."""
        if grid_size == self.grid_size:
            self.reset_game()
        else:
            self.grid_size = grid_size
            self.engine = GameEngine(grid_size)
            self.setup_window()
            self.create_card_grid()
            self.update_grid_display()
            self.update_stats()
            self.enable_all_buttons()
            self.animation_in_progress = False
            self._start_timer()

    def show_stats(self):
        """Show game statistics dialog."""
        state = self.engine.get_game_state()
        stats_msg = f"Game Statistics\n\n"
        stats_msg += f"Grid Size: {self.grid_size}×{self.grid_size}\n"
        stats_msg += f"Total Pairs: {state['total_pairs']}\n"
        stats_msg += f"Pairs Matched: {state['matched_pairs']}\n"
        stats_msg += f"Total Moves: {state['move_count']}\n"
        if state['total_pairs'] > 0:
            match_percentage = (state['matched_pairs'] / state['total_pairs']) * 100
            stats_msg += f"Progress: {match_percentage:.1f}%"

        messagebox.showinfo("Statistics", stats_msg)

    def run(self):
        """Start the game event loop."""
        self.root.mainloop()
