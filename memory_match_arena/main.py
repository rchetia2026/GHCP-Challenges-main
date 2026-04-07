"""Main entry point for Memory Match Arena."""

from console.ui import ConsoleGame


def main():
    """Start the game."""
    print("\n🎮 Welcome to Memory Match Arena!\n")

    while True:
        try:
            grid_input = input("Choose grid size (4 for 4x4, 6 for 6x6, 8 for 8x8) [default: 4]: ").strip()

            if grid_input == "":
                grid_size = 4
            else:
                grid_size = int(grid_input)

            if grid_size not in (4, 6, 8):
                print("❌ Please enter 4, 6, or 8.\n")
                continue

            break
        except ValueError:
            print("❌ Please enter a valid number.\n")

    game = ConsoleGame(grid_size)
    game.run_game_loop()


if __name__ == "__main__":
    main()
