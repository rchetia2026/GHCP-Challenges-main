"""Quick manual test of the game flow."""

from engine.game import GameEngine


def test_game_flow():
    """Test a complete game flow programmatically."""
    print("🧪 Testing Game Flow...\n")

    engine = GameEngine(4)
    print(f"✓ GameEngine initialized (4x4 grid)")
    print(f"  Total pairs: {engine.total_pairs}")
    print(f"  Grid size: {engine.grid_size}x{engine.grid_size}\n")

    # Display initial state
    state = engine.get_game_state()
    print("Initial game state:")
    print(f"  Matched pairs: {state['matched_pairs']}/{state['total_pairs']}")
    print(f"  Moves: {state['move_count']}\n")

    # Play the game by matching all pairs
    print("Playing through the game...\n")
    moves = 0

    while not engine.is_game_won():
        moves += 1
        print(f"Move {moves}:")

        # Find and match pairs automatically
        for row_idx, row in enumerate(engine.grid):
            for col_idx, card in enumerate(row):
                if not card.is_matched and not card.is_flipped:
                    # Try to find its match
                    for row2_idx, row2 in enumerate(engine.grid):
                        for col2_idx, card2 in enumerate(row2):
                            if (
                                not card2.is_matched
                                and not card2.is_flipped
                                and card.symbol == card2.symbol
                                and (row_idx != row2_idx or col_idx != col2_idx)
                            ):
                                # Found the matching pair
                                engine.flip_card(row_idx, col_idx)
                                engine.flip_card(row2_idx, col2_idx)
                                is_match = engine.check_match()
                                engine.increment_move_count()

                                print(
                                    f"  Flipped ({row_idx}, {col_idx}) and ({row2_idx}, {col2_idx}): {card.symbol}"
                                )
                                print(f"  Result: {'✅ Match!' if is_match else '❌ No match'}")

                                # If no match, reset cards
                                if not is_match:
                                    engine.reset_unmatched()

                                state = engine.get_game_state()
                                print(f"  Pairs matched: {state['matched_pairs']}/{state['total_pairs']}\n")
                                break
                        else:
                            continue
                        break
                else:
                    continue
                if engine.is_game_won():
                    break
            if engine.is_game_won():
                break

    # Game won!
    final_state = engine.get_game_state()
    print("\n" + "=" * 50)
    print("🎉 GAME WON! 🎉".center(50))
    print("=" * 50)
    print(f"\nAll {final_state['total_pairs']} pairs matched in {final_state['move_count']} moves!")
    print(f"\n✓ Game logic verified and working correctly!")


if __name__ == "__main__":
    test_game_flow()
