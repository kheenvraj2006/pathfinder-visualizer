"""
Random maze generation: clears every non start/end cell and then
turns each one into a wall with a fixed probability.
"""

import random


def maze_generator(grid):
    for row in grid:
        for cell in row:
            if not cell.is_start() and not cell.is_end():
                cell.reset()
                if random.random() < 0.20:
                    cell.make_wall()
