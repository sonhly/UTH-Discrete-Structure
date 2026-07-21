# Graph Theory Application — Project Guide

## 1. Introduction

This project is a menu-driven graph theory application developed with Python and Google Colab.

Users can create, visualize, save, load, convert, and analyze graphs. The project supports directed, undirected, weighted, and unweighted graphs.

Graph algorithms are implemented manually for educational purposes. NetworkX is used only for visualization.

---

## Project Structure

```text
Graph_Project/
├── data/
│   ├── sample_graph.json
│   └── other_sample_graphs.json
│
├── notebooks/
│   └── graph_theory_app.ipynb
│
├── src/
│   └── graph_core.py
│
├── PROJECT_GUIDE.md
└── README.md
```

### File responsibilities

| File | Purpose |
|---|---|
| `README.md` | Short project overview and quick-start instructions |
| `PROJECT_GUIDE.md` | Detailed user and developer documentation |
| `environment_setup.ipynb` | Checks Google Drive, folders, Python, and libraries |
| `algorithm_development.ipynb` | Development and testing workspace |
| `graph_theory_app.ipynb` | Main user-facing application |
| `graph_core.py` | Graph structures, algorithms, conversion, storage, and visualization |
| `data/` | Persistent JSON graph files |

---

# Part I — User Guide

## 3. Requirements

The project requires:

- A Google account
- Google Drive
- Google Colab
- Python 3
- Matplotlib
- NetworkX

Install the required Python libraries with:

```python
!pip install -q networkx matplotlib
```

Google Colab normally includes these libraries, but the installation command ensures they are available.

---

## 4. Google Drive Location

The project currently uses this Google Drive path:

```text
/content/drive/MyDrive/CauTrucRoiRac/Graph_Project
```

If the project is moved to another folder, update `PROJECT_DIR` in the notebooks:

```python
PROJECT_DIR = Path(
    "/content/drive/MyDrive/CauTrucRoiRac/Graph_Project"
)
```

---

## 5. Running the Application

1. Open this notebook in Google Colab:

```text
notebooks/graph_theory_app.ipynb
```

2. Run the notebook cells from top to bottom.

3. Confirm that the module-loading cell displays:

```text
Graph application module loaded.
```

4. Run the **Start Application** cell.

5. Enter one menu option.

6. After the operation finishes, run the **Start Application** cell again to choose another option.

The application processes one menu operation per cell execution. This behavior prevents Colab input prompts from becoming hidden after graph visualizations.

---

## 6. Application Menu

```text
1. Create and visualize a graph
2. Save the graph
3. Load a graph
4. Find the shortest path
5. Breadth-First Search (BFS)
6. Depth-First Search (DFS)
7. Check bipartite graph
8. Convert graph representation
9. Prim's algorithm
10. Kruskal's algorithm
11. Ford-Fulkerson algorithm
12. Fleury's algorithm
13. Hierholzer's algorithm
0. Exit
```

---

## 7. Creating a Graph

Choose option `1`.

### Entering vertices

Separate vertex names with commas:

```text
A, B, C, D
```

Vertex names should be unique.

### Graph type

For a directed graph, enter:

```text
y
```

For an undirected graph, enter:

```text
n
```

Use the same format when selecting whether the graph is weighted.

### Unweighted edges

Enter the source and target:

```text
A B
```

### Weighted edges

Enter the source, target, and weight:

```text
A B 5
```

After creation, the graph information and visualization are displayed automatically.

---

## 8. Saving a Graph

Choose option `2`.

Enter a filename without or with the `.json` extension:

```text
square_graph
```

The application saves it as:

```text
data/square_graph.json
```

Files saved in Google Drive remain available after the Colab runtime ends.

---

## 9. Loading a Graph

Choose option `3`.

The application lists the available JSON files from the `data` folder.

Example:

```text
sample_graph.json
square_graph.json
triangle_graph.json
```

Enter the filename to load.

If loading succeeds:

- The loaded graph becomes the current graph.
- Its information is displayed.
- It is visualized automatically.

If loading fails, the existing current graph is not replaced.

---

## 10. Finding the Shortest Path

Choose option `4`.

Enter:

- Start vertex
- Target vertex

The application displays:

- Shortest path
- Total distance
- Highlighted path visualization

The project uses Dijkstra's algorithm.

### Requirements

- The vertices must exist.
- Edge weights must not be negative.
- Unweighted edges are treated as having weight `1`.

---

## 11. Graph Traversal

### Breadth-First Search

Choose option `5`.

BFS visits vertices level by level using a queue.

### Depth-First Search

Choose option `6`.

DFS explores each branch deeply before returning.

For either algorithm:

1. Enter a valid starting vertex.
2. The traversal order is printed.
3. Visited vertices are highlighted.

---

## 12. Bipartite Graph Check

Choose option `7`.

A graph is bipartite if its vertices can be separated into two groups so that adjacent vertices belong to different groups.

The application prints either:

```text
The graph is bipartite.
```

or:

```text
The graph is not bipartite.
```

This operation is primarily intended for undirected graphs.

---

## 13. Graph Representation Conversion

Choose option `8`.

The representation submenu contains:

```text
1. Edge list
2. Adjacency list
3. Adjacency matrix
```

### Edge list

Example:

```python
[("A", "B"), ("B", "C")]
```

### Adjacency list

Example:

```text
A -> ['B']
B -> ['A', 'C']
C -> ['B']
```

### Adjacency matrix

Example:

```text
Vertices: ['A', 'B', 'C']

0 1 0
1 0 1
0 1 0
```

For an unweighted graph:

- `1` represents an edge.
- `0` represents no edge.

For a weighted graph:

- The matrix contains edge weights.
- `0` represents no edge.

---

## 14. Prim's Algorithm

Choose option `9`.

Prim's algorithm constructs a minimum spanning tree by repeatedly adding the lowest-weight edge connected to the current tree.

### Requirements

- The graph must be undirected.
- The graph must be connected.
- Weighted graphs are recommended.
- An unweighted edge is treated as having weight `1`.

The application displays:

- Selected tree edges
- Total tree weight
- Minimum spanning tree visualization

---

## 15. Kruskal's Algorithm

Choose option `10`.

Kruskal's algorithm sorts edges by weight and adds edges that do not create a cycle.

### Requirements

- The graph must be undirected.
- The graph must be connected.
- Weighted graphs are recommended.

The application displays:

- Selected tree edges
- Total tree weight
- Minimum spanning tree visualization

Prim and Kruskal can produce different edge orders while still producing minimum spanning trees with the same total weight.

---

## 16. Ford-Fulkerson Algorithm

Choose option `11`.

Ford-Fulkerson calculates the maximum possible flow from a source vertex to a sink vertex.

### Requirements

- The graph must be directed.
- The graph must be weighted.
- Edge weights represent capacities.
- Capacities must be positive.
- Source and sink must be different vertices.

The application displays:

- Maximum flow value
- Directed network visualization
- Capacity labels

---

## 17. Fleury's Algorithm

Choose option `12`.

Fleury's algorithm finds an Euler trail or Euler circuit while avoiding bridges whenever another edge is available.

### Requirements

- The graph must be undirected.
- Vertices with edges must be connected.
- An Euler circuit requires every vertex to have even degree.
- An Euler trail requires exactly two vertices with odd degree.
- If two odd vertices exist, the start vertex must be one of them.

The application prints and visualizes the resulting trail.

---

## 18. Hierholzer's Algorithm

Choose option `13`.

Hierholzer's algorithm constructs an Euler trail or circuit by creating and combining cycles.

### Requirements

- The current implementation is intended for undirected graphs.
- Vertices with edges must be connected.
- The graph must contain either zero or two odd-degree vertices.
- If two odd vertices exist, start at one of them.

The resulting Euler trail may be different from Fleury's result while still being valid.

---

## 19. Graph JSON Format

A graph is stored using four main fields:

```json
{
    "vertices": ["A", "B", "C"],
    "edges": [
        ["A", "B"],
        ["B", "C"]
    ],
    "directed": false,
    "weighted": false
}
```

A weighted graph stores three values for each edge:

```json
{
    "vertices": ["A", "B", "C"],
    "edges": [
        ["A", "B", 5],
        ["B", "C", 2]
    ],
    "directed": false,
    "weighted": true
}
```

The third value is the edge weight or capacity.

---

## 20. Common Errors

### `NameError: graph_core is not defined`

Cause:

- The application module-loading cell has not been executed.
- The Colab runtime was restarted.

Solution:

1. Mount Google Drive.
2. Run the **Load Application Module** cell again.
3. Run the remaining cells in order.

### `AttributeError: module 'graph_core' has no attribute ...`

Cause:

- `graph_core.py` was changed after the module was loaded.
- The function is missing or has a different name.

Solution:

1. Save `graph_core.py`.
2. Rerun the **Load Application Module** cell.
3. Confirm the function name matches exactly.

### `FileNotFoundError`

Cause:

- The project path or filename is incorrect.
- Google Drive is not mounted.

Solution:

1. Confirm Drive is mounted.
2. Confirm `PROJECT_DIR`.
3. Confirm the file exists in `src` or `data`.

### Drive mount point contains files

Cause:

- `/content/drive` is a local directory instead of a real Drive mount.

Check with:

```python
import os
print(os.path.ismount("/content/drive"))
```

A correct mount returns:

```text
True
```

### The menu does not appear after a visualization

The application performs one operation per execution.

Run the **Start Application** cell again to display the menu.

### An algorithm rejects the current graph

Different algorithms require different graph types. Check whether the current graph is:

- Directed or undirected
- Weighted or unweighted
- Connected
- Free of negative weights
- Valid for an Euler trail or circuit

---

# Part II — Developer Guide

## 21. Application Architecture

The project separates user interaction from algorithm implementation:

```text
graph_theory_app.ipynb
        |
        | calls
        v
src/graph_core.py
        |
        | reads and writes
        v
data/*.json
```

### Application notebook responsibilities

- Display the menu
- Read user input
- Validate operation-specific input
- Call graph functions
- Display results

### Graph module responsibilities

- Represent graphs
- Validate graph structures
- Convert representations
- Save and load JSON files
- Implement graph algorithms
- Visualize graphs

This separation prevents algorithm code from being duplicated across notebooks.

---

## 22. Editing `graph_core.py`

Open the Colab Files panel and navigate to:

```text
drive/MyDrive/CauTrucRoiRac/Graph_Project/src/graph_core.py
```

Click the file to open the Colab text editor.

After editing:

1. Save the file with `Ctrl+S`.
2. Return to the application notebook.
3. Re-run **Load Application Module**.
4. Test the changed function.

---

## 23. Loading the Shared Module

The notebooks load `graph_core.py` using `importlib`:

```python
from pathlib import Path
import importlib.util

PROJECT_DIR = Path(
    "/content/drive/MyDrive/CauTrucRoiRac/Graph_Project"
)

SOURCE_FILE = PROJECT_DIR / "src" / "graph_core.py"

spec = importlib.util.spec_from_file_location(
    "graph_core",
    SOURCE_FILE
)

graph_core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(graph_core)
```

Every Colab notebook has a separate runtime state. Therefore, each notebook must mount Drive and load the module independently.

---

## 24. Adding a New Algorithm

To add a new algorithm:

1. Define the algorithm in `src/graph_core.py`.
2. Add short comments explaining the important steps.
3. Save the source file.
4. Add an application handler function in `graph_theory_app.ipynb`.
5. Add the new option to `show_menu()`.
6. Add a matching branch in `run_app()`.
7. Reload `graph_core.py`.
8. Test valid and invalid graph inputs.
9. Add the new feature to `README.md` and this guide.

Example menu branch:

```python
elif choice == "14":
    run_new_algorithm(current_graph)
```

Keep algorithm logic inside `graph_core.py`. The notebook handler should focus on user input and result presentation.

---

## 27. Final Delivery Contents

The delivered project should contain:

```text
Graph_Project/
├── data/
├── notebooks/
│   ├── environment_setup.ipynb
│   ├── algorithm_development.ipynb
│   └── graph_theory_app.ipynb
├── src/
│   └── graph_core.py
├── PROJECT_GUIDE.md
└── README.md
```