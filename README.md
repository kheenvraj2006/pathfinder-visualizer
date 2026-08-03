# Pathfinder & Maze Visualizer

An interactive Pygame application for visualizing classic pathfinding
algorithms — BFS, DFS, Dijkstra, and A* — on a grid you build yourself,
including random maze generation, animated search, and live run
statistics.

## Features

- **Interactive grid**: left-click to place the start node, end node,
  and walls; right-click to erase a cell.
- **Four pathfinding algorithms**: BFS, DFS, Dijkstra, and A*, each
  animated step-by-step so you can watch the search frontier expand.
- **Random maze generation** with a single click.
- **Adjustable grid size**: grow/shrink rows and columns independently
  (5–40 each) with the `R+`/`R-` and `C+`/`C-` buttons.
- **Adjustable animation speed** via the Up/Down arrow keys.
- **Reset** (clears search coloring, keeps walls/start/end) and
  **Clear** (wipes the entire grid) controls.
- **Live stats panel**: current algorithm, animation speed, path
  length, nodes visited, execution time (ms), and grid size.

## Installation

1. Make sure you have Python 3.8+ installed.
2. Install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

## Controls

| Action                          | Input                          |
|----------------------------------|---------------------------------|
| Place start node                 | Left-click an empty cell        |
| Place end node                   | Left-click again (after start)  |
| Draw a wall                      | Left-click any other cell       |
| Erase a cell / clear start / end | Right-click the cell            |
| Run BFS / DFS / Dijkstra / A*    | Click the matching button       |
| Generate a random maze           | Click **MAZE**                  |
| Clear the whole grid             | Click **Clear**                 |
| Reset search coloring only       | Click **Reset**                 |
| Grow / shrink rows                | **R+** / **R-** buttons          |
| Grow / shrink columns             | **C+** / **C-** buttons          |
| Speed up / slow down animation   | **Up** / **Down** arrow keys     |
| Quit                             | Close the window                |

## Running the project

```bash
python main.py
```

## Project structure

```
pathfinder_visualizer/
├── main.py          # pygame init, event loop, state management
├── settings.py       # constants: dimensions, colors, defaults
├── cell.py           # the Cell class
├── grid.py            # create_grid / update_all_neighbours / get_clicked_cell
├── maze.py            # random maze_generator
├── algorithms.py       # bfs / dfs / djkstra / astar / reconstruct_path
├── ui.py               # buttons, draw_ui, draw_grid, draw
├── requirements.txt
└── README.md
```

## Screenshots

*(Add screenshots or a short demo GIF of the visualizer here.)*
