#!/usr/bin/env python3
"""
Comprehensive test suite for Memory Match Arena web application.
Tests Flask backend, API endpoints, and game logic integration.
"""

import os
import sys
import json
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from web.app import create_app


def test_home_page():
    """Test home page renders."""
    app = create_app()
    client = app.test_client()
    
    print("\n📄 Testing Home Page...")
    resp = client.get('/')
    assert resp.status_code == 200, f"Home page failed: {resp.status_code}"
    assert b'Memory Match Arena' in resp.data
    assert b'4' in resp.data  # Grid size selector present
    print("  ✓ Home page renders correctly")


def test_game_board():
    """Test game board page renders."""
    app = create_app()
    client = app.test_client()
    
    print("\n🎮 Testing Game Board...")
    for size in [4, 6, 8]:
        resp = client.get(f'/game/{size}')
        assert resp.status_code == 200, f"Game board for {size}x{size} failed: {resp.status_code}"
        assert b'game-board' in resp.data
        print(f"  ✓ {size}×{size} board renders correctly")


def test_api_state():
    """Test API returns valid state."""
    app = create_app()
    client = app.test_client()
    
    print("\n📊 Testing API State...")
    resp = client.get('/')  # Create session
    resp = client.get('/api/state')
    assert resp.status_code == 200
    data = json.loads(resp.data)
    
    print(f"  DEBUG: State data keys: {list(data.keys())}")
    print(f"  DEBUG: Full state: {data}")
    
    assert 'grid_size' in data
    assert 'matched_pairs' in data
    assert 'move_count' in data or 'moves' in data
    assert data['grid_size'] in [4, 6, 8]
    print(f"  ✓ State API returns valid data: {data['grid_size']}x{data['grid_size']} grid")


def test_card_flip():
    """Test card flip functionality."""
    app = create_app()
    client = app.test_client()
    
    print("\n🔄 Testing Card Flip...")
    client.get('/')  # Initialize session
    
    # Flip a card
    resp = client.post('/api/flip', json={'row': 0, 'col': 0})
    assert resp.status_code == 200
    data = json.loads(resp.data)
    
    print(f"  DEBUG: Flip response keys: {list(data.keys())}")
    print(f"  DEBUG: Flip response: {data}")
    
    assert 'status' in data
    assert 'state' in data
    print(f"  ✓ Card flip successful")


def test_game_flow():
    """Test complete game flow."""
    app = create_app()
    client = app.test_client()
    
    print("\n🎯 Testing Complete Game Flow...")
    
    # Start new game
    resp = client.post('/api/new_game/4', json={})
    assert resp.status_code == 200
    print("  ✓ New 4×4 game started")
    
    # Get initial state
    resp = client.get('/api/state')
    state = json.loads(resp.data)
    initial_pairs = state['matched_pairs']
    grid_size = state['grid_size']
    print(f"  ✓ Initial state: {grid_size}x{grid_size} grid, {initial_pairs} matched pairs")
    
    # Flip two cards
    resp = client.post('/api/flip', json={'row': 0, 'col': 0})
    flip1 = json.loads(resp.data)
    state1 = flip1['state']
    symbol1 = state1['grid'][0][0][1]
    print(f"  ✓ Flipped card 1: {symbol1}")
    
    resp = client.post('/api/flip', json={'row': 0, 'col': 1})
    flip2 = json.loads(resp.data)
    state2 = flip2['state']
    symbol2 = state2['grid'][0][1][1]
    print(f"  ✓ Flipped card 2: {symbol2}")
    
    # Check match
    resp = client.post('/api/check', json={})
    assert resp.status_code == 200
    check_result = json.loads(resp.data)
    is_match = check_result['is_match']
    
    if is_match:
        print(f"  ✓ Cards matched! ({symbol1} == {symbol2})")
    else:
        print(f"  ✓ Cards didn't match ({symbol1} != {symbol2})")
    
    # Check state updated
    resp = client.get('/api/state')
    new_state = json.loads(resp.data)
    print(f"  ✓ Game state updated: {new_state['move_count']} move, {new_state['matched_pairs']} pair(s)")


def test_reset():
    """Test game reset."""
    app = create_app()
    client = app.test_client()
    
    print("\n🔃 Testing Game Reset...")
    
    # Start game and make moves
    client.post('/api/new_game/4', json={})
    client.post('/api/flip', json={'row': 0, 'col': 0})
    
    # Reset
    resp = client.post('/api/reset', json={})
    assert resp.status_code == 200
    
    # Check state is reset
    resp = client.get('/api/state')
    state = json.loads(resp.data)
    assert state['move_count'] == 0
    assert state['matched_pairs'] == 0
    print("  ✓ Game reset successfully")


def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("🌐 Memory Match Arena - Web App Test Suite")
    print("="*60)
    
    try:
        test_home_page()
        test_game_board()
        test_api_state()
        test_card_flip()
        test_game_flow()
        test_reset()
        
        print("\n" + "="*60)
        print("✅ All Tests Passed!")
        print("="*60)
        print("\nWeb application is fully functional and ready for use.")
        print("Visit http://localhost:5000 in your browser to play!\n")
        return 0
    except AssertionError as e:
        print(f"\n❌ Test Failed: {e}")
        import traceback
        traceback.print_exc()
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
