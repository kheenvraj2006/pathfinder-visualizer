"""
Everything drawn on screen: the button bar, the status panel (current
algorithm, animation speed, path length, execution time, visited count,
grid size) and the grid of cells itself.
"""

import pygame

from settings import (
    WIDTH, HEIGHT, UI_HEIGHT, DARK, BUTTON_COLOR, BUTTON_HOVER_COLOR, WHITE,
)

buttons = {
    "BFS": pygame.Rect(5, HEIGHT + 10, 100, 50),
    "DFS": pygame.Rect(110, HEIGHT + 10, 100, 50),
    "Dijkstra": pygame.Rect(218, HEIGHT + 10, 100, 50),
    "A*": pygame.Rect(325, HEIGHT + 10, 100, 50),
    "MAZE": pygame.Rect(5, HEIGHT + 70, 130, 50),
    "Clear": pygame.Rect(140, HEIGHT + 70, 130, 50),
    "Reset": pygame.Rect(280, HEIGHT + 70, 130, 50),
    "R+": pygame.Rect(440, HEIGHT + 10, 40, 40),
    "R-": pygame.Rect(440, HEIGHT + 56, 40, 40),
    "C+": pygame.Rect(485, HEIGHT + 90, 40, 40),
    "C-": pygame.Rect(535, HEIGHT + 90, 40, 40),
}


def draw_ui(screen, font, state, label=None):
    """Draw the button bar and the status panel.

    `label` lets a caller (e.g. an in-progress algorithm) show a
    specific algorithm name while it runs, exactly like the original
    single-file version did by passing an explicit string into its
    draw() calls. When omitted, the persistently-tracked
    state.current_algorithm is used instead.
    """
    pygame.draw.rect(screen, DARK, (0, WIDTH, WIDTH, UI_HEIGHT))
    mouse = pygame.mouse.get_pos()
    for name, rect in buttons.items():
        color = BUTTON_HOVER_COLOR if rect.collidepoint(mouse) else BUTTON_COLOR
        pygame.draw.rect(screen, color, rect, border_radius=8)
        text_name = font.render(name, True, WHITE)
        text_rect = text_name.get_rect(center=rect.center)
        screen.blit(text_name, text_rect)

    display_label = label if label is not None else state.current_algorithm

    algorithm_text = font.render(f"alogorithm:{display_label}", True, WHITE)
    screen.blit(algorithm_text, (5, HEIGHT + 122))

    speed_text = font.render(f"animation_speed:{state.animation_speed}", True, WHITE)
    screen.blit(speed_text, (345, HEIGHT + 122))

    controls_text = font.render("Down:Fast Up:Slow", True, WHITE)
    screen.blit(controls_text, (170, HEIGHT + 122))

    length_text = font.render(f"length:{state.path_length}", True, WHITE)
    screen.blit(length_text, (490, HEIGHT + 5))

    time_text = font.render(f"Time:{state.time_taken}", True, WHITE)
    screen.blit(time_text, (490, HEIGHT + 25))

    visited_text = font.render(f"visited:{state.node_visited}", True, WHITE)
    screen.blit(visited_text, (490, HEIGHT + 45))

    size_text = font.render(f"size:{state.rows}*{state.cols}", True, WHITE)
    screen.blit(size_text, (490, HEIGHT + 65))


def draw_grid(screen, grid):
    for row in grid:
        for cell in row:
            cell.draw(screen)


def draw(screen, font, grid, state, label=None):
    screen.fill(WHITE)
    draw_grid(screen, grid)
    draw_ui(screen, font, state, label)
    pygame.display.update()
