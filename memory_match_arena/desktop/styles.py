"""Styling constants and colors for desktop Tkinter GUI."""

# Card emoji symbols (matching console theme)
CARD_SYMBOLS = ["🔴", "🔵", "🟢", "🟡", "🟠", "🟣", "🔷", "🔶"]
CARD_HIDDEN = "⬜"

# Colors
COLOR_HIDDEN = "#E0E0E0"  # Light gray for hidden cards
COLOR_FLIPPED = "#F0F0F0"  # Lighter gray for flipped cards
COLOR_MATCHED = "#C8E6C9"  # Light green for matched cards
COLOR_BUTTON_BG = "#F5F5F5"  # Button background
COLOR_BUTTON_HOVER = "#E8E8E8"  # Button hover
COLOR_BUTTON_DISABLED = "#D0D0D0"  # Disabled button
COLOR_TEXT = "#333333"  # Dark text
COLOR_MATCHED_TEXT = "#90A955"  # Green-ish text for matched
COLOR_WINDOW_BG = "#FAFAFA"  # Window background

# Button dimensions
BUTTON_SIZE = 80  # Size of each card button
BUTTON_PADDING = 5  # Padding between buttons
BUTTON_FONT_SIZE = 32  # Size of emoji on button

# Window dimensions based on grid
WINDOW_WIDTH_4X4 = 450
WINDOW_HEIGHT_4X4 = 550

WINDOW_WIDTH_6X6 = 650
WINDOW_HEIGHT_6X6 = 750

WINDOW_WIDTH_8X8 = 850
WINDOW_HEIGHT_8X8 = 950

# Get window dimensions based on grid size
def get_window_size(grid_size):
    """Return (width, height) for window based on grid size."""
    if grid_size == 4:
        return WINDOW_WIDTH_4X4, WINDOW_HEIGHT_4X4
    elif grid_size == 6:
        return WINDOW_WIDTH_6X6, WINDOW_HEIGHT_6X6
    else:  # 8
        return WINDOW_WIDTH_8X8, WINDOW_HEIGHT_8X8

# Fonts
FONT_TITLE = ("Arial", 18, "bold")
FONT_STATS = ("Arial", 12)
FONT_BUTTON = ("Arial", BUTTON_FONT_SIZE, "bold")
FONT_DIALOG = ("Arial", 12)

# Animation delays (in milliseconds)
DELAY_AFTER_MISMATCH = 2000  # 2 seconds before flipping back
DELAY_BEFORE_CHECK = 300  # Slight delay before checking match
DELAY_DISABLE_BUTTONS = 100  # Disable buttons during animation

# Grid layout
GRID_MARGIN = 10  # Margin around grid
TOOLBAR_HEIGHT = 80  # Height of toolbar with stats
