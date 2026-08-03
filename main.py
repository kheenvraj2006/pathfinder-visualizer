"""
Entry point: sets up pygame, owns the mutable application state, and
runs the main event loop (mouse clicks for placing start/end/walls and
pressing buttons, keyboard for animation speed). Run with:

    python main.py
"""

import asyncio

import pygame

from settings import (
    WIDTH, HEIGHT, UI_HEIGHT, FPS,
    DEFAULT_ROWS, DEFAULT_COLS, MIN_ROWS, MAX_ROWS, MIN_COLS, MAX_COLS,
    DEFAULT_ANIMATION_SPEED, ANIMATION_SPEED_STEP, MIN_ANIMATION_SPEED,
    FONT_NAME, FONT_SIZE,
    YELLOW, PURPLE, BLUE,
)
from grid import create_grid, update_all_neighbours, get_clicked_cell
from maze import maze_generator
from algorithms import bfs, dfs, djkstra, astar
from ui import buttons, draw


class State:
    """Holds every piece of mutable state the original version tracked
    via closures/nonlocal: grid size, animation speed, current
    algorithm label, run statistics, and the selected start/end cells.
    """

    def __init__(self):
        self.rows = DEFAULT_ROWS
        self.cols = DEFAULT_COLS
        self.cell_size = min(WIDTH // self.rows, HEIGHT // self.cols)

        self.node_visited = 0
        self.path_length = 0
        self.time_taken = 0

        self.current_algorithm = None
        self.animation_speed = DEFAULT_ANIMATION_SPEED

        self.start = None
        self.end = None

    def recalc_cell_size(self):
        self.cell_size = min(WIDTH // self.rows, HEIGHT // self.cols)


async def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT + UI_HEIGHT))
    pygame.display.set_caption("Pathfinder and Maze visualizer")
    font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)
    clock = pygame.time.Clock()

    state = State()
    grid = create_grid(state.rows, state.cols, state.cell_size)

    running = True
    while running:
        draw(screen, font, grid, state)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos

                if buttons["BFS"].collidepoint(pos):
                    if state.start and state.end:
                        state.current_algorithm = "BFS"
                        update_all_neighbours(grid, state.rows, state.cols)
                        await bfs(screen, font, grid, state.start, state.end, state)

                elif buttons["DFS"].collidepoint(pos):
                    if state.start and state.end:
                        state.current_algorithm = "DFS"
                        update_all_neighbours(grid, state.rows, state.cols)
                        await dfs(screen, font, grid, state.start, state.end, state)

                elif buttons["Dijkstra"].collidepoint(pos):
                    if state.start and state.end:
                        state.current_algorithm = "Dijkstra"
                        update_all_neighbours(grid, state.rows, state.cols)
                        await djkstra(screen, font, grid, state.start, state.end, state)

                elif buttons["A*"].collidepoint(pos):
                    if state.start and state.end:
                        state.current_algorithm = "A*"
                        update_all_neighbours(grid, state.rows, state.cols)
                        await astar(screen, font, grid, state.start, state.end, state)

                elif buttons["Clear"].collidepoint(pos):
                    state.start = None
                    state.end = None
                    grid = create_grid(state.rows, state.cols, state.cell_size)

                elif buttons["Reset"].collidepoint(pos):
                    for row in grid:
                        for cell in row:
                            if cell.color in (YELLOW, PURPLE, BLUE):
                                cell.reset()
                    state.node_visited = 0
                    state.path_length = 0
                    state.time_taken = 0

                elif buttons["MAZE"].collidepoint(pos):
                    maze_generator(grid)

                elif buttons["R+"].collidepoint(pos):
                    state.rows = min(MAX_ROWS, state.rows + 1)
                    state.recalc_cell_size()
                    grid = create_grid(state.rows, state.cols, state.cell_size)
                    state.start = None
                    state.end = None

                elif buttons["R-"].collidepoint(pos):
                    state.rows = max(MIN_ROWS, state.rows - 1)
                    state.recalc_cell_size()
                    grid = create_grid(state.rows, state.cols, state.cell_size)
                    state.start = None
                    state.end = None

                elif buttons["C+"].collidepoint(pos):
                    state.cols = min(MAX_COLS, state.cols + 1)
                    state.recalc_cell_size()
                    grid = create_grid(state.rows, state.cols, state.cell_size)
                    state.start = None
                    state.end = None

                elif buttons["C-"].collidepoint(pos):
                    state.cols = max(MIN_COLS, state.cols - 1)
                    state.recalc_cell_size()
                    grid = create_grid(state.rows, state.cols, state.cell_size)
                    state.start = None
                    state.end = None

                else:
                    clicked = get_clicked_cell(event.pos, state.cell_size, HEIGHT)
                    if clicked:
                        row, col = clicked
                        cell = grid[row][col]

                        if event.button == 1:
                            if state.start is None and cell != state.end:
                                state.start = cell
                                cell.make_start()
                            elif state.end is None and cell != state.start:
                                state.end = cell
                                cell.make_end()
                            elif cell != state.start and cell != state.end:
                                cell.make_wall()

                        elif event.button == 3:
                            cell.reset()
                            if cell == state.start:
                                state.start = None
                            elif cell == state.end:
                                state.end = None

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    state.animation_speed += ANIMATION_SPEED_STEP
                elif event.key == pygame.K_DOWN:
                    if state.animation_speed > MIN_ANIMATION_SPEED:
                        state.animation_speed -= ANIMATION_SPEED_STEP

        pygame.display.flip()  # show frame
        clock.tick(FPS)        # 60 FPS
        await asyncio.sleep(0)  # yields to the browser

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
