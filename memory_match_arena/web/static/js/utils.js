/**
 * Utility functions for the game
 */

/**
 * Make an AJAX request to the server
 * @param {string} url - The URL to request
 * @param {object} options - Request options (method, body, etc.)
 * @returns {Promise} The response as JSON
 */
async function makeRequest(url, options = {}, timeoutMs = 10000) {
    // Bug fix: use AbortController to enforce a timeout so a hanging server
    // doesn't leave isProcessing=true and permanently deadlock the game
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), timeoutMs);

    const defaultOptions = {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
        },
        signal: controller.signal,
    };

    const finalOptions = { ...defaultOptions, ...options };

    try {
        const response = await fetch(url, finalOptions);
        clearTimeout(timeoutId);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        clearTimeout(timeoutId);
        console.error('Request failed:', error);
        throw error;
    }
}

/**
 * Delay execution for a given number of milliseconds
 * @param {number} ms - Milliseconds to delay
 * @returns {Promise} Resolves after delay
 */
function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Get emoji symbol for display (same as backend)
 * @param {string} symbol - The symbol string from server
 * @returns {string} The symbol to display
 */
function getSymbolDisplay(symbol) {
    return symbol || '⬜';
}

/**
 * Show a notification to the user
 * @param {string} message - The message to show
 * @param {string} type - Type: 'success', 'error', 'info'
 */
function showNotification(message, type = 'info') {
    const container = document.getElementById('notification-container');
    if (!container) {
        console.log(`[${type.toUpperCase()}] ${message}`);
        return;
    }
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 3000);
}
