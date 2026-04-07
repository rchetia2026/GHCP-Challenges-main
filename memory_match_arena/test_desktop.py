"""Quick test of desktop application structure."""

import tkinter as tk
from desktop.tkinter_ui import DesktopGame
from engine.game import GameEngine


def test_desktop_initialization():
    """Test that desktop app initializes correctly."""
    print("🧪 Testing Desktop Application Initialization...\n")

    # Test with 4x4 grid
    print("✓ Creating Tkinter root window")
    root = tk.Tk()

    print("✓ Initializing DesktopGame with 4×4 grid")
    game = DesktopGame(root, grid_size=4)

    print("✓ DesktopGame created successfully")
    print(f"  Grid size: {game.grid_size}x{game.grid_size}")
    print(f"  Card buttons created: {len(game.card_buttons)}x{len(game.card_buttons[0])}")
    print(f"  GameEngine total pairs: {game.engine.total_pairs}")

    # Test button grid
    print("\n✓ Verifying card button grid:")
    for row_idx, row in enumerate(game.card_buttons):
        for col_idx, button in enumerate(row):
            assert button.row == row_idx
            assert button.col == col_idx
            assert button.is_hidden()
    print("  All buttons created with correct positions")

    # Test stats labels exist
    print("\n✓ Verifying UI components:")
    assert hasattr(game, "pairs_label")
    assert hasattr(game, "moves_label")
    print("  Toolbar and stats labels verified")

    # Test engine integration
    print("\n✓ Testing engine integration:")
    initial_state = game.engine.get_game_state()
    print(f"  Initial matched pairs: {initial_state['matched_pairs']}")
    print(f"  Initial moves: {initial_state['move_count']}")
    assert initial_state['matched_pairs'] == 0
    assert initial_state['move_count'] == 0
    print("  Engine state verified")

    # Test different grid sizes
    print("\n✓ Testing different grid sizes:")
    for size in [4, 6, 8]:
        root2 = tk.Tk()
        game2 = DesktopGame(root2, grid_size=size)
        total_cards = size * size
        assert len(game2.card_buttons) == size
        assert len(game2.card_buttons[0]) == size
        print(f"  {size}×{size} grid: {total_cards} cards created ✓")
        root2.destroy()

    root.destroy()

    print("\n" + "=" * 50)
    print("✅ Desktop Application Verification Complete!")
    print("=" * 50)
    print("\nThe desktop app is ready to use. Launch it with:")
    print("  python3 main_desktop.py [4|6|8]")
    print("\nOr use VS Code: F5 → Select '🖥️ Desktop App'")


if __name__ == "__main__":
    test_desktop_initialization()
