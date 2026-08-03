"""
The Cell class: one square of the grid. Knows its own pixel position,
its color/state (empty, wall, start, end, open, closed, path) and its
walkable neighbours.
"""

import pygame

from settings import WHITE, BLACK, GREEN, RED, YELLOW, BLUE, PURPLE, GRAY


class Cell:
    def __init__(self, row, col, cell_size):
        self.row = row
        self.col = col
        self.cell_size = cell_size

        self.x = col * cell_size
        self.y = row * cell_size

        self.color = WHITE
        self.neighbours = []

    def update_neighbours(self, grid, rows, cols):
        self.neighbours = []
        if self.row < rows - 1 and not grid[self.row + 1][self.col].is_wall():
            self.neighbours.append(grid[self.row + 1][self.col])
        if self.row > 0 and not grid[self.row - 1][self.col].is_wall():
            self.neighbours.append(grid[self.row - 1][self.col])
        if self.col < cols - 1 and not grid[self.row][self.col + 1].is_wall():
            self.neighbours.append(grid[self.row][self.col + 1])
        if self.col > 0 and not grid[self.row][self.col - 1].is_wall():
            self.neighbours.append(grid[self.row][self.col - 1])

    # --- state helpers ---
    def make_wall(self):
        self.color = BLACK

    def is_wall(self):
        return self.color == BLACK

    def reset(self):
        self.color = WHITE

    def make_start(self):
        self.color = GREEN

    def is_start(self):
        return self.color == GREEN

    def make_end(self):
        self.color = RED

    def is_end(self):
        return self.color == RED

    def make_open(self):
        self.color = YELLOW

    def make_closed(self):
        self.color = BLUE

    def make_path(self):
        self.color = PURPLE

    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.cell_size, self.cell_size)
        pygame.draw.rect(screen, self.color, rect)
        pygame.draw.rect(screen, GRAY, rect, 1)
