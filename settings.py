"""
Central place for every constant used across the project:
window/grid dimensions, default grid size, colors, and font settings.
Keeping these in one module means every other file can import exactly
the values it needs without re-declaring magic numbers.
"""

# --- Window / grid layout ---
WIDTH = 600
HEIGHT = 600
UI_HEIGHT = 140
FPS = 60

# --- Grid size defaults & limits ---
DEFAULT_ROWS = 20
DEFAULT_COLS = 20
MIN_ROWS = 5
MAX_ROWS = 40
MIN_COLS = 5
MAX_COLS = 40

# --- Animation speed (ms delay between animation frames) ---
DEFAULT_ANIMATION_SPEED = 30
ANIMATION_SPEED_STEP = 5
MIN_ANIMATION_SPEED = 5  # matches original: stops decreasing once <= 5

# --- Font ---
FONT_NAME = "arial"
FONT_SIZE = 14

# --- Colors ---
DARK = (18, 18, 18)
BUTTON_COLOR = (110, 110, 110)
BUTTON_HOVER_COLOR = (140, 140, 140)

WHITE = (255, 255, 255)
GRAY = (0, 200, 200)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)     # start node
RED = (255, 0, 0)       # end node
YELLOW = (200, 200, 0)  # open / frontier node
BLUE = (0, 0, 255)      # closed / visited node
PURPLE = (128, 0, 128)  # final path
