"""
Pathfinding algorithms. Each one is an async generator-style coroutine
that animates its own progress frame-by-frame via ui.draw(), and updates
the shared `state` object (node_visited, path_length, time_taken) as it
runs -- the same role `nonlocal` played in the original single-file
version, just carried by an object instead of a closure.
"""

import asyncio
import time
from queue import Queue, PriorityQueue

import pygame

from ui import draw


async def reconstruct_path(screen, font, grid, came_from, current, start, state, label):
    state.path_length = 0
    while current in came_from:
        current = came_from[current]
        if current != start:
            current.make_path()
            state.path_length += 1
        draw(screen, font, grid, state, label)
        await asyncio.sleep(0)  # yields to the browser — every loop that spans >1 frame needs this


async def bfs(screen, font, grid, start, end, state):
    label = "BFS"
    start_time = time.perf_counter()
    state.node_visited = 0
    queue = Queue()
    queue.put(start)
    visited = {start}
    came_from = {}

    while not queue.empty():
        current = queue.get()
        state.node_visited += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        if current == end:
            await reconstruct_path(screen, font, grid, came_from, current, start, state, label)
            print("path found")
            state.time_taken = round((time.perf_counter() - start_time) * 1000, 2)
            return True

        for neighbour in current.neighbours:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.put(neighbour)
                came_from[neighbour] = current

                if neighbour != end:
                    neighbour.make_open()

        if current != start:
            current.make_closed()

        draw(screen, font, grid, state, label)
        await asyncio.sleep(state.animation_speed / 1000)  # yields to the browser + paces the animation

    print("path not found")
    return False


async def dfs(screen, font, grid, start, end, state):
    label = "DFS"
    start_time = time.perf_counter()
    state.node_visited = 0
    stack = [start]
    visited = {start}
    came_from = {}

    while stack:
        current = stack.pop()
        state.node_visited += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        if current == end:
            await reconstruct_path(screen, font, grid, came_from, current, start, state, label)
            print("path found")
            state.time_taken = round((time.perf_counter() - start_time) * 1000, 2)
            return True

        if current != start:
            current.make_closed()

        for neighbour in current.neighbours:
            if neighbour not in visited:
                visited.add(neighbour)
                stack.append(neighbour)
                came_from[neighbour] = current

                if neighbour != end:
                    neighbour.make_open()

        draw(screen, font, grid, state, label)
        await asyncio.sleep(state.animation_speed / 1000)  # yields to the browser + paces the animation

    print("path not found")
    return False


async def djkstra(screen, font, grid, start, end, state):
    label = "Dijkstra"
    start_time = time.perf_counter()
    state.node_visited = 0
    count = 0
    pq = PriorityQueue()
    pq.put((0, count, start))
    distance = {start: 0}
    came_from = {}
    visited = set()

    while not pq.empty():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        current_distance, _, current = pq.get()

        if current in visited:
            continue
        state.node_visited += 1
        visited.add(current)

        if current == end:
            await reconstruct_path(screen, font, grid, came_from, current, start, state, label)
            print("path found")
            state.time_taken = round((time.perf_counter() - start_time) * 1000, 2)
            return True

        if current != start:
            current.make_closed()

        for neighbour in current.neighbours:
            new_distance = current_distance + 1
            if neighbour not in distance or new_distance < distance[neighbour]:
                count += 1
                distance[neighbour] = new_distance
                came_from[neighbour] = current
                pq.put((new_distance, count, neighbour))

                if neighbour != end and neighbour not in visited:
                    neighbour.make_open()

        draw(screen, font, grid, state, label)
        await asyncio.sleep(state.animation_speed / 1000)  # yields to the browser + paces the animation

    print("path not found")
    return False


def heuristic(cell1, cell2):
    x1, y1 = cell1.row, cell1.col
    x2, y2 = cell2.row, cell2.col
    return abs(x1 - x2) + abs(y1 - y2)


async def astar(screen, font, grid, start, end, state):
    label = "A*"
    start_time = time.perf_counter()
    state.node_visited = 0
    count = 0
    open_set = PriorityQueue()
    open_set.put((0, count, start))
    g_score = {start: 0}
    f_score = {start: heuristic(start, end)}
    came_from = {}
    visited = set()

    while not open_set.empty():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        _, _, current = open_set.get()

        if current in visited:
            continue
        state.node_visited += 1
        visited.add(current)

        if current == end:
            await reconstruct_path(screen, font, grid, came_from, current, start, state, label)
            print("path found")
            state.time_taken = round((time.perf_counter() - start_time) * 1000, 2)
            return True

        if current != start:
            current.make_closed()

        for neighbour in current.neighbours:
            g_temp = g_score[current] + 1
            if neighbour not in g_score or g_temp < g_score[neighbour]:
                count += 1
                g_score[neighbour] = g_temp
                f_score[neighbour] = heuristic(neighbour, end) + g_temp
                came_from[neighbour] = current
                open_set.put((f_score[neighbour], count, neighbour))

                if neighbour != end and neighbour not in visited:
                    neighbour.make_open()

        draw(screen, font, grid, state, label)
        await asyncio.sleep(state.animation_speed / 1000)  # yields to the browser + paces the animation

    print("path not found")
    return False
