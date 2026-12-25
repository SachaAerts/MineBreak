FONT_FAMILY = "Arial"

WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

BOARD_MAX_WIDTH = 920
BOARD_MAX_HEIGHT = 520
BOARD_PADDING = 12
CELL_MAX_SIZE = 40
CELL_GAP = 2

def compute_cell_size(rows, cols):
    return min(
        CELL_MAX_SIZE,
        (BOARD_MAX_WIDTH - 2 * BOARD_PADDING) // cols,
        (BOARD_MAX_HEIGHT - 2 * BOARD_PADDING) // rows,
    )

def compute_board_width(rows, cols):
    return cols * compute_cell_size(rows, cols) + 2 * BOARD_PADDING - CELL_GAP

def compute_board_height(rows, cols):
    return rows * compute_cell_size(rows, cols) + 2 * BOARD_PADDING - CELL_GAP
