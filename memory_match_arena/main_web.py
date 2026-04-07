"""Main entry point for Memory Match Arena Flask web application."""

import os
from web.app import create_app


def main():
    """Start the Flask web application."""
    app = create_app()

    # Set Flask environment
    os.environ['FLASK_ENV'] = 'development'
    os.environ['FLASK_APP'] = 'main_web.py'

    # Run the app
    print("\n" + "=" * 60)
    print("🌐 Memory Match Arena - Web Application")
    print("=" * 60)
    print("\n✅ Server starting...")
    print("📍 Visit: http://localhost:5000")
    print("🎮 Press Ctrl+C to stop\n")

    app.run(debug=True, host='127.0.0.1', port=5000)


if __name__ == '__main__':
    main()
