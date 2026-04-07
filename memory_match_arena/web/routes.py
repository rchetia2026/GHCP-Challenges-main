"""Flask routes for Memory Match web application."""

from flask import Blueprint, render_template, request, jsonify, session
from web.session_manager import session_manager

game_bp = Blueprint("game", __name__)


def get_session_id():
    """Get or create a session ID."""
    if "game_session_id" not in session:
        import uuid

        session["game_session_id"] = str(uuid.uuid4())
    return session["game_session_id"]


@game_bp.route("/")
def index():
    """Home page - grid size selector."""
    return render_template("index.html")


@game_bp.route("/game/<int:grid_size>")
def game(grid_size):
    """Game page - board display."""
    if grid_size not in (4, 6, 8):
        grid_size = 4
    session_id = get_session_id()
    # Bug fix: persist grid_size in the Flask session so /api/state can restore the
    # correct board size if the SessionManager entry has been evicted
    session["game_grid_size"] = grid_size
    game_session = session_manager.get_session(session_id, grid_size)
    return render_template("game.html", grid_size=grid_size)


@game_bp.route("/api/state", methods=["GET"])
def api_state():
    """Get current game state."""
    session_id = get_session_id()
    # Bug fix: use stored grid_size so an expired session is re-created at the right size
    grid_size = session.get("game_grid_size", 4)
    game_session = session_manager.get_session(session_id, grid_size)
    return jsonify(game_session.get_state())


@game_bp.route("/api/flip", methods=["POST"])
def api_flip():
    """Flip a card."""
    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "message": "Invalid request body"}), 400

    row = data.get("row")
    col = data.get("col")

    if row is None or col is None:
        return jsonify({"status": "error", "message": "Missing row or col"}), 400

    # Bug fix: validate types and bounds before passing to engine to prevent IndexError 500s
    if not isinstance(row, int) or not isinstance(col, int):
        return jsonify({"status": "error", "message": "Row and col must be integers"}), 400

    session_id = get_session_id()
    game_session = session_manager.get_session(session_id, session.get("game_grid_size", 4))
    grid_size = game_session.grid_size
    if not (0 <= row < grid_size and 0 <= col < grid_size):
        return jsonify({"status": "error", "message": "Position out of bounds"}), 400

    result = game_session.flip_card(row, col)
    return jsonify(result)


@game_bp.route("/api/check", methods=["POST"])
def api_check():
    """Check if flipped cards match."""
    session_id = get_session_id()
    game_session = session_manager.get_session(session_id)
    result = game_session.check_match()

    # If no match, automatically reset
    if not result.get("is_match", False) and result.get("status") == "ok":
        game_session.reset_unmatched()

    return jsonify(result)


@game_bp.route("/api/reset", methods=["POST"])
def api_reset():
    """Reset the current game."""
    session_id = get_session_id()
    game_session = session_manager.get_session(session_id)
    result = game_session.reset()
    return jsonify(result)


@game_bp.route("/api/new_game/<int:grid_size>", methods=["POST"])
def api_new_game(grid_size):
    """Start a new game with different grid size."""
    if grid_size not in (4, 6, 8):
        grid_size = 4

    session_id = get_session_id()
    game_session = session_manager.get_session(session_id)
    result = game_session.new_game(grid_size)
    return jsonify(result)
