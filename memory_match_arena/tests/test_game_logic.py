"""Unit tests for Memory Match game engine."""

import pytest
from engine.card import Card
from engine.game import GameEngine


class TestCard:
    """Test suite for Card class."""

    def test_card_creation(self):
        """Test card is created correctly."""
        card = Card("RED")
        assert card.symbol == "RED"
        assert card.is_flipped is False
        assert card.is_matched is False

    def test_card_flip(self):
        """Test card flipping."""
        card = Card("BLUE")
        assert card.is_flipped is False
        card.flip()
        assert card.is_flipped is True
        card.flip()
        assert card.is_flipped is False

    def test_card_reset(self):
        """Test card reset."""
        card = Card("GREEN")
        card.flip()
        assert card.is_flipped is True
        card.reset()
        assert card.is_flipped is False

    def test_card_match(self):
        """Test card matching."""
        card = Card("YELLOW")
        card.match()
        assert card.is_matched is True
        assert card.is_flipped is True

    def test_card_flip_when_matched(self):
        """Test that matched cards cannot be flipped."""
        card = Card("ORANGE")
        card.match()
        card.flip()  # Should not change is_flipped when matched
        assert card.is_flipped is True

    def test_card_reset_when_matched(self):
        """Test that matched cards cannot be reset."""
        card = Card("PURPLE")
        card.match()
        original_state = card.is_flipped
        card.reset()  # Should not change when matched
        assert card.is_flipped == original_state


class TestGameEngine:
    """Test suite for GameEngine class."""

    def test_game_initialization_4x4(self):
        """Test 4x4 game initialization."""
        engine = GameEngine(4)
        assert engine.grid_size == 4
        assert engine.matched_pairs == 0
        assert engine.total_pairs == 8
        assert engine.move_count == 0
        assert len(engine.grid) == 4
        assert len(engine.grid[0]) == 4

    def test_game_initialization_6x6(self):
        """Test 6x6 game initialization."""
        engine = GameEngine(6)
        assert engine.grid_size == 6
        assert engine.total_pairs == 18
        assert len(engine.grid) == 6
        assert len(engine.grid[0]) == 6

    def test_game_initialization_8x8(self):
        """Test 8x8 game initialization."""
        engine = GameEngine(8)
        assert engine.grid_size == 8
        assert engine.total_pairs == 32
        assert len(engine.grid) == 8
        assert len(engine.grid[0]) == 8

    def test_invalid_grid_size(self):
        """Test invalid grid size raises error."""
        with pytest.raises(ValueError):
            GameEngine(3)
        with pytest.raises(ValueError):
            GameEngine(5)
        with pytest.raises(ValueError):
            GameEngine(10)

    def test_grid_has_pairs(self):
        """Test that grid has matching pairs."""
        engine = GameEngine(4)
        # Count symbols
        symbol_count = {}
        for row in engine.grid:
            for card in row:
                symbol = card.symbol
                symbol_count[symbol] = symbol_count.get(symbol, 0) + 1
        # Each symbol should appear exactly twice (as a pair)
        for count in symbol_count.values():
            assert count == 2

    def test_flip_card_valid(self):
        """Test flipping a valid card."""
        engine = GameEngine(4)
        card = engine.flip_card(0, 0)
        assert card.is_flipped is True
        assert len(engine.flipped_cards) == 1

    def test_flip_card_invalid_position(self):
        """Test flipping a card at invalid position."""
        engine = GameEngine(4)
        with pytest.raises(ValueError):
            engine.flip_card(-1, 0)
        with pytest.raises(ValueError):
            engine.flip_card(0, 4)
        with pytest.raises(ValueError):
            engine.flip_card(5, 5)

    def test_flip_already_flipped_card(self):
        """Test cannot flip an already flipped card."""
        engine = GameEngine(4)
        engine.flip_card(0, 0)
        with pytest.raises(ValueError):
            engine.flip_card(0, 0)

    def test_flip_matched_card(self):
        """Test cannot flip a matched card."""
        engine = GameEngine(4)
        # Find a matching pair
        card1 = engine.flip_card(0, 0)
        for row_idx, row in enumerate(engine.grid):
            for col_idx, card2 in enumerate(row):
                if card1.symbol == card2.symbol and (row_idx != 0 or col_idx != 0):
                    engine.flip_card(row_idx, col_idx)
                    engine.check_match()
                    with pytest.raises(ValueError):
                        engine.flip_card(0, 0)
                    return
        pytest.fail("Could not find matching pair")

    def test_check_match_true(self):
        """Test matching logic detects a match."""
        engine = GameEngine(4)
        # Find a matching pair
        card1 = engine.flip_card(0, 0)
        for row_idx, row in enumerate(engine.grid):
            for col_idx, card2 in enumerate(row):
                if card1.symbol == card2.symbol and (row_idx != 0 or col_idx != 0):
                    engine.flip_card(row_idx, col_idx)
                    is_match = engine.check_match()
                    assert is_match is True
                    assert engine.matched_pairs == 1
                    return
        pytest.fail("Could not find matching pair")

    def test_check_match_false(self):
        """Test matching logic detects a mismatch."""
        engine = GameEngine(4)
        # Find two non-matching cards
        card1 = engine.flip_card(0, 0)
        for row_idx, row in enumerate(engine.grid):
            for col_idx, card2 in enumerate(row):
                if card1.symbol != card2.symbol and (row_idx != 0 or col_idx != 0):
                    engine.flip_card(row_idx, col_idx)
                    is_match = engine.check_match()
                    assert is_match is False
                    assert engine.matched_pairs == 0
                    return
        pytest.fail("Could not find non-matching pair")

    def test_check_match_requires_two_cards(self):
        """Test check_match requires exactly 2 flipped cards."""
        engine = GameEngine(4)
        engine.flip_card(0, 0)
        with pytest.raises(ValueError):
            engine.check_match()

    def test_reset_unmatched(self):
        """Test resetting non-matched cards."""
        engine = GameEngine(4)
        card1 = engine.flip_card(0, 0)
        for row_idx, row in enumerate(engine.grid):
            for col_idx, card2 in enumerate(row):
                if card1.symbol != card2.symbol and (row_idx != 0 or col_idx != 0):
                    engine.flip_card(row_idx, col_idx)
                    engine.check_match()
                    engine.reset_unmatched()
                    assert engine.grid[0][0].is_flipped is False
                    assert engine.grid[row_idx][col_idx].is_flipped is False
                    assert len(engine.flipped_cards) == 0
                    return
        pytest.fail("Could not find non-matching pair")

    def test_can_flip(self):
        """Test can_flip logic."""
        engine = GameEngine(4)
        assert engine.can_flip() is True
        engine.flip_card(0, 0)
        assert engine.can_flip() is True
        engine.flip_card(0, 1)
        assert engine.can_flip() is False

    def test_is_turn_complete(self):
        """Test is_turn_complete logic."""
        engine = GameEngine(4)
        assert engine.is_turn_complete() is False
        engine.flip_card(0, 0)
        assert engine.is_turn_complete() is False
        engine.flip_card(0, 1)
        assert engine.is_turn_complete() is True

    def test_is_game_won_initial(self):
        """Test game is not won initially."""
        engine = GameEngine(4)
        assert engine.is_game_won() is False

    def test_is_game_won_all_matched(self):
        """Test game is won when all pairs matched."""
        engine = GameEngine(4)
        # Match all pairs
        for row in engine.grid:
            for card in row:
                card.match()
        engine.matched_pairs = engine.total_pairs
        assert engine.is_game_won() is True

    def test_increment_move_count(self):
        """Test move count increments."""
        engine = GameEngine(4)
        assert engine.move_count == 0
        engine.increment_move_count()
        assert engine.move_count == 1
        engine.increment_move_count()
        assert engine.move_count == 2

    def test_reset_game(self):
        """Test game reset."""
        engine = GameEngine(4)
        engine.flip_card(0, 0)
        engine.move_count = 5
        engine.matched_pairs = 2
        engine.reset_game()
        assert engine.move_count == 0
        assert engine.matched_pairs == 0
        assert len(engine.flipped_cards) == 0
        assert engine.is_game_won() is False

    def test_get_game_state(self):
        """Test get_game_state returns correct structure."""
        engine = GameEngine(4)
        state = engine.get_game_state()
        assert "grid" in state
        assert "matched_pairs" in state
        assert "total_pairs" in state
        assert "move_count" in state
        assert "game_won" in state
        assert "flipped_count" in state
        assert state["matched_pairs"] == 0
        assert state["total_pairs"] == 8
        assert state["move_count"] == 0
        assert state["game_won"] is False
        assert state["flipped_count"] == 0

    def test_get_game_state_after_flip(self):
        """Test get_game_state reflects flipped cards."""
        engine = GameEngine(4)
        engine.flip_card(0, 0)
        state = engine.get_game_state()
        assert state["flipped_count"] == 1
        # Check grid shows flipped card
        grid_row = state["grid"][0]
        assert grid_row[0][0] == "flipped"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
