"""Main entry point for Memory Match Arena Desktop Application."""

import tkinter as tk
import sys
from desktop.tkinter_ui import DesktopGame


def main():
    """Start the desktop game."""
    # Parse command line arguments for grid size
    grid_size = 4
    if len(sys.argv) > 1:
        try:
            size = int(sys.argv[1])
            if size in (4, 6, 8):
                grid_size = size
            else:
                print("Invalid grid size. Using 4×4 (valid: 4, 6, 8)")
        except ValueError:
            print("Invalid grid size. Using 4×4 (valid: 4, 6, 8)")

    # Create root window
    root = tk.Tk()

    # Create and run the game
    game = DesktopGame(root, grid_size)
    game.run()


if __name__ == "__main__":
    main()
