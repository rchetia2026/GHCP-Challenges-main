/**
 * Game Controller - manages the game board and interactions
 */
class GameController {
    constructor(gridSize = 4) {
        this.gridSize = gridSize;
        this.gameState = null;
        this.selectedCards = [];
        this.isProcessing = false;
        this.boardElement = document.getElementById('game-board');
        this.flippedCards = new Set(); // Track which cards are currently flipped
    }

    /**
     * Initialize the game
     */
    async initialize() {
        try {
            // Load initial game state
            const state = await makeRequest('/api/state');
            this.gameState = state;
            this.renderBoard();
            this.updateStats();
        } catch (error) {
            showNotification('Failed to initialize game', 'error');
            console.error(error);
        }
    }

    /**
     * Render the game board
     */
    renderBoard() {
        if (!this.gameState) return;

        // Clear board
        this.boardElement.innerHTML = '';
        this.boardElement.className = `game-board grid-${this.gameState.grid_size}`;

        const grid = this.gameState.grid;
        for (let row = 0; row < grid.length; row++) {
            for (let col = 0; col < grid[row].length; col++) {
                const [status, symbol] = grid[row][col];
                const button = this.createCardButton(row, col, status, symbol);
                this.boardElement.appendChild(button);
            }
        }
    }

    /**
     * Create a single card button
     */
    createCardButton(row, col, status, symbol) {
        const button = document.createElement('button');
        button.className = `card-btn ${status}`;
        button.id = `card-${row}-${col}`;
        button.dataset.row = row;
        button.dataset.col = col;

        // Set display content
        if (status === 'matched') {
            button.textContent = getSymbolDisplay(symbol);
            button.disabled = true;
        } else if (status === 'flipped') {
            button.textContent = getSymbolDisplay(symbol);
        } else {
            button.textContent = '⬜';
        }

        // Add click handler
        button.addEventListener('click', () => this.onCardClick(row, col));

        return button;
    }

    /**
     * Handle card click
     */
    async onCardClick(row, col) {
        // Prevent clicks during processing or if already selected
        if (this.isProcessing || this.flippedCards.has(`${row}-${col}`)) {
            return;
        }

        // Check if card is already matched
        const [status] = this.gameState.grid[row][col];
        if (status === 'matched') {
            return;
        }

        // Bug fix: set guard immediately after all synchronous checks so any click
        // event queued before this handler completes its first await is blocked
        this.isProcessing = true;

        try {
            // Flip the card via API
            const result = await makeRequest('/api/flip', {
                method: 'POST',
                body: JSON.stringify({ row, col }),
            });

            if (result.status === 'error') {
                showNotification(result.message, 'error');
                this.isProcessing = false;
                return;
            }

            // Update game state
            this.gameState = result.state;
            this.flippedCards.add(`${row}-${col}`);
            this.updateCardDisplay(row, col, 'flipped', result.state.grid[row][col][1]);

            // If two cards are flipped, check for match
            if (this.flippedCards.size === 2) {
                await delay(300); // Brief delay to show both cards
                await this.checkMatch();
            } else {
                this.isProcessing = false;
            }
        } catch (error) {
            showNotification('Failed to flip card', 'error');
            console.error(error);
            this.isProcessing = false;
        }
    }

    /**
     * Check if flipped cards match
     */
    async checkMatch() {
        try {
            const result = await makeRequest('/api/check', {
                method: 'POST',
            });

            if (result.status === 'error') {
                showNotification(result.message, 'error');
                this.isProcessing = false;
                return;
            }

            this.gameState = result.state;
            const isMatch = result.is_match;

            if (isMatch) {
                // Cards matched - mark as matched
                for (const cardKey of this.flippedCards) {
                    const [row, col] = cardKey.split('-').map(Number);
                    const symbol = this.gameState.grid[row][col][1];
                    this.updateCardDisplay(row, col, 'matched', symbol);
                }
                showNotification('Match found! 🎉', 'success');

                // Check for game win
                if (this.gameState.game_won) {
                    await delay(500);
                    this.showWinDialog();
                }
            } else {
                // Cards don't match - flip back after delay
                await delay(1000);
                for (const cardKey of this.flippedCards) {
                    const [row, col] = cardKey.split('-').map(Number);
                    this.updateCardDisplay(row, col, 'hidden', '⬜');
                }
                showNotification('No match, try again! 🔄', 'info');
            }

            this.flippedCards.clear();
            this.updateStats();
            this.isProcessing = false;
        } catch (error) {
            showNotification('Failed to check match', 'error');
            console.error(error);
            this.isProcessing = false;
        }
    }

    /**
     * Update display for a single card
     */
    updateCardDisplay(row, col, status, symbol) {
        const button = document.getElementById(`card-${row}-${col}`);
        if (!button) return;

        button.className = `card-btn ${status}`;
        button.textContent = getSymbolDisplay(symbol);
        button.disabled = status === 'matched';
    }

    /**
     * Update stats display
     */
    updateStats() {
        if (!this.gameState) return;
        document.getElementById('pairs-matched').textContent = this.gameState.matched_pairs;
        document.getElementById('total-pairs').textContent = this.gameState.total_pairs;
        document.getElementById('move-count').textContent = this.gameState.move_count;
    }

    /**
     * Show win dialog
     */
    showWinDialog() {
        document.getElementById('win-moves').textContent = this.gameState.move_count;
        document.getElementById('win-grid').textContent = `${this.gameState.grid_size}×${this.gameState.grid_size}`;

        const modal = document.getElementById('win-modal');
        const overlay = document.getElementById('modal-overlay');
        modal.style.display = 'block';
        overlay.style.display = 'block';
    }

    /**
     * Hide win dialog
     */
    hideWinDialog() {
        const modal = document.getElementById('win-modal');
        const overlay = document.getElementById('modal-overlay');
        modal.style.display = 'none';
        overlay.style.display = 'none';
    }

    /**
     * Reset the game
     */
    async reset() {
        try {
            this.isProcessing = true;
            this.hideWinDialog();

            const result = await makeRequest('/api/reset', {
                method: 'POST',
            });

            this.gameState = result.state;
            this.flippedCards.clear();
            this.renderBoard();
            this.updateStats();
            this.isProcessing = false;
        } catch (error) {
            showNotification('Failed to reset game', 'error');
            console.error(error);
            this.isProcessing = false;
        }
    }

    /**
     * Show game size selector
     */
    showGameSizeSelector() {
        // Simple dialog to choose grid size
        const size = prompt('Choose grid size (4, 6, or 8):', '4');
        if (size && ['4', '6', '8'].includes(size)) {
            this.startNewGame(parseInt(size));
        }
    }

    /**
     * Start a new game with different grid size
     */
    async startNewGame(gridSize) {
        try {
            this.isProcessing = true;
            this.hideWinDialog();

            const result = await makeRequest(`/api/new_game/${gridSize}`, {
                method: 'POST',
            });

            this.gridSize = gridSize;
            this.gameState = result.state;
            this.flippedCards.clear();
            this.renderBoard();
            this.updateStats();
            this.isProcessing = false;
        } catch (error) {
            showNotification('Failed to start new game', 'error');
            console.error(error);
            this.isProcessing = false;
        }
    }
}
