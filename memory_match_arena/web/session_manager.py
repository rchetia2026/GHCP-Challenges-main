"""Session management for web-based games."""

import threading

from engine.game import GameEngine


class GameSession:
    """Represents a single game session."""

    def __init__(self, grid_size=4):
        """Initialize a game session."""
        self.grid_size = grid_size
        self.engine = GameEngine(grid_size)

    def get_state(self):
        """Return current game state as JSON-serializable dict."""
        state = self.engine.get_game_state()
        return {
            "grid_size": self.grid_size,
            "matched_pairs": state["matched_pairs"],
            "total_pairs": state["total_pairs"],
            "move_count": state["move_count"],
            "game_won": state["game_won"],
            "grid": state["grid"],
        }

    def flip_card(self, row, col):
        """Flip a card and return updated state."""
        try:
            self.engine.flip_card(row, col)
            return {"status": "ok", "state": self.get_state()}
        except ValueError as e:
            return {"status": "error", "message": str(e)}

    def check_match(self):
        """Check if flipped cards match."""
        try:
            is_match = self.engine.check_match()
            self.engine.increment_move_count()
            return {
                "status": "ok",
                "is_match": is_match,
                "state": self.get_state(),
            }
        except ValueError as e:
            return {"status": "error", "message": str(e), "is_match": False}

    def reset_unmatched(self):
        """Reset non-matching cards to hidden state."""
        self.engine.reset_unmatched()
        return {"status": "ok", "state": self.get_state()}

    def reset(self):
        """Reset the game."""
        self.engine.reset_game()
        return {"status": "ok", "state": self.get_state()}

    def new_game(self, grid_size):
        """Start a new game with different grid size."""
        self.grid_size = grid_size
        self.engine = GameEngine(grid_size)
        return {"status": "ok", "state": self.get_state()}


class SessionManager:
    """Manage game sessions per browser session."""

    def __init__(self):
        """Initialize session manager."""
        self.sessions = {}  # session_id -> GameSession
        self._lock = threading.Lock()  # Bug fix: guard against concurrent session creation

    def get_session(self, session_id, grid_size=4):
        """Get or create a game session."""
        with self._lock:
            if session_id not in self.sessions:
                self.sessions[session_id] = GameSession(grid_size)
            return self.sessions[session_id]

    def remove_session(self, session_id):
        """Remove a session."""
        with self._lock:
            if session_id in self.sessions:
                del self.sessions[session_id]


# Global session manager
session_manager = SessionManager()
