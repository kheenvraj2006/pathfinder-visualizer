"""
Grid-level helpers: building the 2D list of Cells, refreshing every
cell's neighbour list, and translating a mouse position into a
(row, col) grid coordinate.
"""

from cell import Cell


def create_grid(rows, cols, cell_size):
    grid = []
    for i in range(rows):
        row_cells = []
        for j in range(cols):
            row_cells.append(Cell(i, j, cell_size))
        grid.append(row_cells)
    return grid


def update_all_neighbours(grid, rows, cols):
    for row in grid:
        for cell in row:
            cell.update_neighbours(grid, rows, cols)


def get_clicked_cell(mouse_position, cell_size, height):
    x, y = mouse_position
    if y >= height:
        return None
    row = y // cell_size
    col = x // cell_size
    return row, col
