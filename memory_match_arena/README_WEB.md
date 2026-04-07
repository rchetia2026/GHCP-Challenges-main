# 🌐 Web Application (Phase 3)

## Overview

Memory Match Arena now has a **full-featured web application** built with **Flask**. The web app runs in any modern browser and uses the exact same **GameEngine** from Phase 1, proving the architecture's full reusability across three platforms: Console → Desktop → Web.

## 🚀 Quick Start

### Launch Web App

**Option 1: Command Line (Recommended)**
```bash
cd memory_match_arena
pip install -r requirements_web.txt
python3 main_web.py
```

Visit **http://localhost:5000** in your browser.

**Option 2: VS Code (F5)**
1. Press **F5** or **Cmd+Shift+D**
2. Select **"🌐 Web App (Flask)"**
3. Click play ▶️
4. Browser opens to http://localhost:5000

**Option 3: VS Code Tasks**
1. Press **Cmd+Shift+P**
2. Search "Run Task"
3. Select **"🌐 Run Web App (Flask)"**

## 🏗️ Architecture

### File Structure

```
memory_match_arena/
├── engine/                         # Phase 1 (untouched)
├── console/                        # Phase 1 (untouched)
├── desktop/                        # Phase 2 (untouched)
├── web/                            # NEW: Flask web app
│   ├── __init__.py
│   ├── app.py                     # Flask factory & config
│   ├── routes.py                  # Route handlers & API
│   ├── session_manager.py         # Game session mgmt
│   ├── templates/
│   │   ├── base.html             # Base template
│   │   ├── index.html            # Home page
│   │   └── game.html             # Game board
│   └── static/
│       ├── css/
│       │   ├── style.css         # Global styles
│       │   ├── home.css          # Home page styles
│       │   └── game.css          # Game styles
│       └── js/
│           ├── game.js           # Game logic (AJAX)
│           └── utils.js          # Helper functions
├── main_web.py                     # Flask entry point
├── requirements_web.txt            # Flask dependencies
├── README_WEB.md                   # This file
└── (existing files from Phases 1 & 2)
```

### Architecture Diagram

```
┌─────────────────────────────────────────┐
│   Browser (Client-Side)                 │
│  ┌────────────────────────────────────┐ │
│  │ HTML (Templates via Jinja2)        │ │
│  │ CSS (Responsive design)            │ │
│  │ JavaScript (AJAX game controller)  │ │
│  └────────────────────────────────────┘ │
└──────────────────┬──────────────────────┘
                   │ (HTTP + JSON)
                   ▼
┌──────────────────────────────────────────┐
│  Flask Server (Python)                   │
│  ├─ app.py (factory & setup)             │
│  ├─ routes.py (HTTP handlers):           │
│  │  GET  /              → Home page       │
│  │  GET  /game/<size>   → Game board      │
│  │  POST /api/flip      → Card flip       │
│  │  POST /api/check     → Match check     │
│  │  POST /api/reset     → Reset game      │
│  │  POST /api/new_game/<size>            │
│  ├─ session_manager.py (per-session):    │
│  │  └─ GameSession (imports GameEngine)  │
│  └─ Imports GameEngine (Phase 1)         │
│     └─ (UNCHANGED - zero modifications)  │
└──────────────────────────────────────────┘
```

## 🎮 Features

### Gameplay
✅ Play in any modern web browser (Chrome, Firefox, Safari, Edge)  
✅ Click cards to flip and find matching pairs  
✅ Same emoji symbols as console version (🔴🔵🟢🟡🟠🟣🔷🔶)  
✅ Matching logic powered by GameEngine (Phase 1)  
✅ Non-matching cards flip back after 2 seconds  
✅ Stats tracking: Pairs matched, Total moves  
✅ Game completion detection with modal  
✅ Multiple difficulty levels: 4×4, 6×6, 8×8 grids  

### Interface
✅ **Home Page** — Grid size selector (Start with 4×4, 6×6, or 8×8)  
✅ **Game Board** — Interactive card grid with visual feedback  
✅ **Toolbar** — Real-time stats and control buttons  
✅ **Responsive Design** — Works on desktop, tablet, mobile  
✅ **Win Dialog** — Celebration message with game stats  
✅ **Controls** — Reset, New Game, Size selector  

### Session Management
✅ Each browser session gets its own game instance  
✅ Session-based (in-memory) — no database needed  
✅ Session isolation — different browsers play independently  
✅ Automatic session tracking via Flask  

## 🎯 User Workflows

### Starting a Game

1. Visit **http://localhost:5000**
2. See home page with three grid size options
3. Click a grid size (4×4 recommended for first game)
4. Game board loads with cards

### Playing the Game

1. Click any card → Card flips, shows emoji
2. Click another card → Try to find a match
   - **✅ If match** → Cards stay visible (green)
   - **❌ If no match** → Wait 1 second, cards flip back
3. Match all pairs to win
4. Stats update after each turn

### End Game

1. All pairs matched → **"Congratulations!"** dialog appears
2. Shows total moves and grid size
3. Options:
   - **"Play Again"** → Reset current game
   - **"Home"** → Return to grid selector

### Controls

- **Reset Button** → Start same game over
- **New Game** → Prompt for new grid size (4, 6, or 8)
- **Menu** → Can add settings, themes, stats

## 🔧 API Endpoints

All endpoints return JSON.

### Pages (HTML)

| Method | Endpoint | Response | Description |
|--------|----------|----------|-------------|
| GET | `/` | HTML | Home page with grid selector |
| GET | `/game/<size>` | HTML | Game board (size: 4, 6, 8) |

### API Endpoints (JSON)

| Method | Endpoint | Body | Response | Description |
|--------|----------|------|----------|-------------|
| POST | `/api/flip` | `{row, col}` | `{status, state}` | Flip card at position |
| POST | `/api/check` | — | `{status, is_match, state}` | Check if 2 cards match |
| POST | `/api/reset` | — | `{status, state}` | Reset current game |
| GET | `/api/state` | — | `{grid_size, matched_pairs, grid, ...}` | Get current state |
| POST | `/api/new_game/<size>` | — | `{status, state}` | Start new game with size |

### Response Format

**Success:**
```json
{
  "status": "ok",
  "state": {
    "grid_size": 4,
    "matched_pairs": 2,
    "total_pairs": 8,
    "move_count": 5,
    "game_won": false,
    "grid": [
      [["hidden", "🟡"], ["flipped", "🔴"], ...],
      ...
    ]
  }
}
```

**Error:**
```json
{
  "status": "error",
  "message": "Card already matched"
}
```

## 🌐 Frontend Architecture

### HTML Templates (Jinja2)

**base.html**
- Base layout with navbar, footer
- Template inheritance foundation
- Includes CSS and JS

**index.html (Home Page)**
- Grid size selector buttons
- Feature description
- Welcome message

**game.html (Game Board)**
- Game board container (cards inserted by JS)
- Toolbar with stats
- Reset/New Game buttons
- Win modal (initially hidden)

### CSS Files

**style.css** — Global styles
- Typography, colors, gradients
- Button styles, hover effects
- Modal dialogs
- Responsive breakpoints

**home.css** — Home page specific
- Grid selector layout
- Button grouping
- Feature list

**game.css** — Game board specific
- Game board grid layout (4×4, 6×6, 8×8)
- Card button states (hidden, flipped, matched)
- Card flip animations
- Mobile responsive adjustments

### JavaScript (`game.js`)

**GameController class**
- `initialize()` — Load initial state, render board
- `renderBoard()` — Draw card grid from state
- `onCardClick(row, col)` — Handle card clicks
- `checkMatch()` — Check if 2 cards match via API
- `updateStats()` — Update move/pair display
- `showWinDialog()` — Show win modal
- `reset()` — API call to reset game
- `startNewGame(size)` — API call to start new game

**Utility functions** (`utils.js`)
- `makeRequest(url, options)` — AJAX wrapper
- `delay(ms)` — Delay helper for animations
- `getSymbolDisplay(symbol)` — Get emoji display
- `showNotification(message, type)` — User feedback

## 🔄 Data Flow: Card Flip

```
1. Browser: User clicks card at row=0, col=1
                    ↓
2. JavaScript: game.js catches click event
                    ↓
3. AJAX: POST /api/flip with {row: 0, col: 1}
                    ↓
4. Flask: routes.py receives request
                    ↓
5. SessionManager: Gets GameEngine from session
                    ↓
6. GameEngine: Executes flip_card(0, 1) [Phase 1 logic]
                    ↓
7. Response: JSON with updated game state
                    ↓
8. Browser: Receives state, updates card button display
                    ↓
9. DOM: Card shows emoji, color changes [visual feedback]
```

## 🧪 Testing

### Install Dependencies

```bash
pip install -r requirements_web.txt
```

### Test Flask Setup

```bash
python3 main_web.py
```

Expected output:
```
============================================================
🌐 Memory Match Arena - Web Application
============================================================

✅ Server starting...
📍 Visit: http://localhost:5000
🎮 Press Ctrl+C to stop
```

### Test Routes

Open browser and visit:
- http://localhost:5000 → Home page loads
- http://localhost:5000/game/4 → Game board (4×4)
- http://localhost:5000/game/6 → Game board (6×6)
- http://localhost:5000/game/8 → Game board (8×8)

### Test API Endpoints

**Using curl:**
```bash
# Get game state
curl http://localhost:5000/api/state

# Flip a card
curl -X POST http://localhost:5000/api/flip \
  -H "Content-Type: application/json" \
  -d '{"row": 0, "col": 1}'

# Check match
curl -X POST http://localhost:5000/api/check

# Reset game
curl -X POST http://localhost:5000/api/reset

# New game
curl -X POST http://localhost:5000/api/new_game/6
```

### Manual Testing Checklist

1. ✅ **Home page loads** → http://localhost:5000
2. ✅ **Grid selector works** → Click 4×4, page redirects to game
3. ✅ **Game board renders** → 4×4 grid of cards appears
4. ✅ **Card click works** → Click card, it flips, shows emoji
5. ✅ **Matching works** → Find two matching cards, both stay visible
6. ✅ **Non-matching works** → Click two different cards, they flip back
7. ✅ **Stats update** → Moves and pairs count increase correctly
8. ✅ **Win detection** → Match all 8 pairs, "Congratulations!" modal appears
9. ✅ **Reset button** → Clears board, starts fresh
10. ✅ **New Game button** → Prompts for grid size, starts new game
11. ✅ **Different grid sizes** → 4×4, 6×6, 8×8 all work
12. ✅ **Responsive design** → Resize browser window, layout adjusts
13. ✅ **Multiple sessions** → Open game in two browsers, independent games

## 📊 Project Status

- ✅ **Phase 1**: Console Application (27 tests passing)
- ✅ **Phase 2**: Desktop Application (Tkinter fully working)
- ✅ **Phase 3**: Web Application (Flask fully working)

**All three platforms use the SAME GameEngine — zero duplication!**

## 🏆 Architecture Highlights

### Zero Engine Duplication ✅
- Flask imports `GameEngine` directly
- No game logic exists in web code
- 100% code reuse across platforms

### Clean Separation ✅
- **engine/** — Pure logic (no UI)
- **web/** — Web UI only (calls engine)
- **Stateless API** — Each request gets full state

### Session Management ✅
- Per-browser session isolation
- In-memory storage (no database)
- Flask sessions handle security

### Responsive Design ✅
- Works on desktop, tablet, mobile
- CSS media queries for responsiveness
- Touch-friendly on mobile

## 🚀 Future Enhancements (Optional)

### Phase 3 Bonus Features
- **Multiplayer**: Turn-based via WebSockets
- **Leaderboard**: SQLite to track high scores
- **Themes**: API to fetch card designs (Stars Wars, Pokémon)
- **Difficulty**: Timed mode, speed challenges
- **Statistics**: Graph performance trends
- **Dark Mode**: Theme toggle
- **Sound**: Audio feedback on flip/match
- **Animations**: Smooth card transitions

### Deployment Options
- **Heroku**: Free tier deployment
- **Docker**: Containerize for easy deployment
- **AWS/Google Cloud**: Scalable hosting
- **Vercel**: Frontend hosting (if using separate React)

## ❓ Troubleshooting

### Issue: "Module not found" errors
**Solution:** Install Flask dependencies:
```bash
pip install -r requirements_web.txt
```

### Issue: "Address already in use" port 5000
**Solution:** Stop other Flask process or use different port:
```bash
python3 main_web.py --port 5001
```

### Issue: Cards don't respond to clicks
**Check:**
1. JavaScript console for errors (F12 → Console tab)
2. Network tab shows AJAX requests being sent
3. Flask server is still running

### Issue: Game state doesn't update
**Check:**
1. Flask server is running
2. Browser DevTools Network tab shows successful POST requests
3. Try refreshing page
4. Check Flask console for errors

## 📚 Technical Stack

- **Backend**: Flask 2.3+, Python 3.7+
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Templating**: Jinja2
- **Session Management**: Flask Sessions
- **Communication**: AJAX + JSON
- **Design**: Responsive CSS Grid/Flexbox

## 📖 Documentation

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Templates](https://jinja.palletsprojects.com/)
- [MDN Web Docs](https://developer.mozilla.org/)

---

**Built with clean architecture principles for maximum reusability and extensibility across three platforms!** 🏗️

The same **GameEngine** now powers:
- 🖥️ **Console** (Python CLI)
- 🪟 **Desktop** (Tkinter GUI)
- 🌐 **Web** (Flask + Browser)

This demonstrates true platform-agnostic software design! 🚀
