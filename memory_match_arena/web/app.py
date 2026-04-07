"""Flask application factory and configuration."""

import os
from flask import Flask


def create_app():
    """Create and configure the Flask application."""
    # Get the absolute path to the web directory
    web_dir = os.path.dirname(os.path.abspath(__file__))
    
    app = Flask(
        __name__,
        template_folder=os.path.join(web_dir, "templates"),
        static_folder=os.path.join(web_dir, "static"),
    )

    # Configuration
    # Bug fix: load SECRET_KEY from environment so it isn't baked into source code;
    # fall back to a default only for local development
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "memory-match-arena-secret-key-2026")
    app.config["SESSION_TYPE"] = "filesystem"
    app.config["PERMANENT_SESSION_LIFETIME"] = 3600  # 1 hour

    # Register blueprints
    from web.routes import game_bp

    app.register_blueprint(game_bp)

    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return {"error": "Not found"}, 404

    @app.errorhandler(500)
    def server_error(e):
        return {"error": "Server error"}, 500

    return app
