"""Test web application structure and Flask setup."""

import sys
from web.app import create_app


def test_flask_setup():
    """Test Flask app creation and configuration."""
    print("🧪 Testing Flask Web App Setup...\n")

    # Test app creation
    print("✓ Creating Flask app...")
    app = create_app()
    assert app is not None
    print("  Flask app created successfully")

    # Test configuration
    print("✓ Verifying configuration...")
    assert app.config["SECRET_KEY"] is not None
    print("  SECRET_KEY configured")

    # Test blueprint registration
    print("✓ Checking route registration...")
    assert len(app.url_map._rules) > 3  # Should have multiple routes
    print(f"  {len(app.url_map._rules)} routes registered")

    # List routes
    print("\n✓ Available routes:")
    for rule in sorted(app.url_map.iter_rules(), key=lambda r: str(r)):
        if rule.endpoint != 'static':
            print(f"    {rule.rule:30} → {rule.endpoint}")

    # Test route methods
    print("\n✓ Testing route configuration...")
    with app.test_client() as client:
        # Test home page
        resp = client.get('/')
        assert resp.status_code == 200
        print("  GET / → 200 ✓")

        # Test game page
        resp = client.get('/game/4')
        assert resp.status_code == 200
        print("  GET /game/4 → 200 ✓")

        # Test API endpoints
        resp = client.get('/api/state')
        assert resp.status_code == 200
        assert resp.content_type == 'application/json'
        print("  GET /api/state → 200 (JSON) ✓")

        # Test POST endpoints
        resp = client.post('/api/reset')
        assert resp.status_code == 200
        print("  POST /api/reset → 200 ✓")

    print("\n" + "=" * 60)
    print("✅ Web Application Verification Complete!")
    print("=" * 60)
    print("\nThe web app is ready to run. Launch with:")
    print("  python3 main_web.py")
    print("\nThen visit: http://localhost:5000")


if __name__ == "__main__":
    try:
        test_flask_setup()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
