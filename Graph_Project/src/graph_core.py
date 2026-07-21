
from collections import deque
import matplotlib.pyplot as plt
import networkx as nx
import heapq
import json
from pathlib import Path


def create_graph(
    vertices: list,
    edges: list,
    directed: bool = False,
    weighted: bool = False
) -> dict:
    graph = {
        "vertices": vertices,
        "edges": edges,
        "directed": directed,
        "weighted": weighted
    }

    return graph


def validate_graph(graph: dict) -> bool:
    required_keys = {
        "vertices",
        "edges",
        "directed",
        "weighted"
    }

    if not required_keys.issubset(graph.keys()):
        return False

    vertices = graph["vertices"]
    edges = graph["edges"]

    if len(vertices) != len(set(vertices)):
        return False

    vertex_set = set(vertices)

    for edge in edges:
        if graph["weighted"]:
            if len(edge) != 3:
                return False
        else:
            if len(edge) != 2:
                return False

        source = edge[0]
        target = edge[1]

        if source not in vertex_set or target not in vertex_set:
            return False

    return True

def save_graph(graph: dict, filename: str) -> None:
    """
    Save a graph to a JSON file.
    """

    file_path = Path(filename)

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with file_path.open(
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            graph,
            file,
            indent=4
        )


def load_graph(filename: str) -> dict:
    """
    Load a graph from a JSON file.
    """

    with open(filename, "r", encoding="utf-8") as file:
        graph = json.load(file)

    if not validate_graph(graph):
        raise ValueError("Invalid graph data.")
    return graph


def print_graph_info(graph: dict) -> None:
    print("=== Graph Information ===")
    print("Vertices:", graph["vertices"])
    print("Edges:", graph["edges"])
    print("Directed:", graph["directed"])
    print("Weighted:", graph["weighted"])


def to_edge_list(graph: dict) -> list:
    return graph["edges"]


def to_adjacency_list(graph: dict) -> dict:
    adjacency_list = {}

    for vertex in graph["vertices"]:
        adjacency_list[vertex] = []

    for edge in graph["edges"]:
        source = edge[0]
        target = edge[1]

        if graph["weighted"]:
            value = (target, edge[2])
            reverse_value = (source, edge[2])
        else:
            value = target
            reverse_value = source

        adjacency_list[source].append(value)

        if not graph["directed"]:
            adjacency_list[target].append(reverse_value)

    return adjacency_list


def to_adjacency_matrix(graph: dict) -> tuple:
    vertices = graph["vertices"]
    size = len(vertices)

    index = {}

    for position in range(size):
        index[vertices[position]] = position

    matrix = []

    for row in range(size):
        matrix.append([0] * size)

    for edge in graph["edges"]:
        source = edge[0]
        target = edge[1]

        if graph["weighted"]:
            value = edge[2]
        else:
            value = 1

        source_index = index[source]
        target_index = index[target]

        matrix[source_index][target_index] = value

        if not graph["directed"]:
            matrix[target_index][source_index] = value

    return vertices, matrix


def from_edge_list(
    vertices: list,
    edges: list,
    directed: bool = False,
    weighted: bool = False
) -> dict:
    graph = create_graph(
        vertices=list(vertices),
        edges=list(edges),
        directed=directed,
        weighted=weighted
    )

    if not validate_graph(graph):
        raise ValueError("Invalid edge list.")

    return graph


def from_adjacency_list(
    adjacency_list: dict,
    directed: bool = False,
    weighted: bool = False
) -> dict:
    vertices = list(adjacency_list.keys())
    edges = []
    seen_edges = set()

    for source, neighbors in adjacency_list.items():
        for neighbor in neighbors:
            if weighted:
                target, weight = neighbor
                edge = (source, target, weight)
            else:
                target = neighbor
                edge = (source, target)

            if not directed:
                edge_key = frozenset((source, target))

                if edge_key in seen_edges:
                    continue

                seen_edges.add(edge_key)

            edges.append(edge)

    return from_edge_list(
        vertices,
        edges,
        directed,
        weighted
    )


def from_adjacency_matrix(
    vertices: list,
    matrix: list,
    directed: bool = False,
    weighted: bool = False
) -> dict:
    size = len(vertices)

    if len(matrix) != size:
        raise ValueError("Matrix size does not match vertices.")

    for row in matrix:
        if len(row) != size:
            raise ValueError("Adjacency matrix must be square.")

    if not directed:
        for row in range(size):
            for column in range(size):
                if matrix[row][column] != matrix[column][row]:
                    raise ValueError(
                        "Undirected matrix must be symmetric."
                    )

    edges = []

    for row in range(size):
        for column in range(size):
            value = matrix[row][column]

            if value == 0:
                continue

            if not directed and column < row:
                continue

            source = vertices[row]
            target = vertices[column]

            if weighted:
                edges.append((source, target, value))
            else:
                edges.append((source, target))

    return from_edge_list(
        vertices,
        edges,
        directed,
        weighted
    )


def _get_neighbors(graph: dict, vertex: str) -> list:
    neighbors = []

    for edge in graph["edges"]:
        source = edge[0]
        target = edge[1]

        if source == vertex:
            neighbors.append(target)

        if not graph["directed"] and target == vertex:
            neighbors.append(source)

    return neighbors

def bfs(graph: dict, start: str) -> list:
    visited = set()
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()

        if vertex in visited:
            continue

        visited.add(vertex)
        order.append(vertex)

        for neighbor in _get_neighbors(graph, vertex):
            if neighbor not in visited:
                queue.append(neighbor)

    return order

def dfs(graph: dict, start: str) -> list:
    visited = set()
    stack = [start]
    order = []

    while stack:
        vertex = stack.pop()

        if vertex in visited:
            continue

        visited.add(vertex)
        order.append(vertex)

        neighbors = _get_neighbors(graph, vertex)

        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                stack.append(neighbor)

    return order

def visualize_graph(
    graph: dict,
    highlighted_vertices: list = None,
    title: str = "Graph"
) -> None:
    network = nx.DiGraph() if graph["directed"] else nx.Graph()

    network.add_nodes_from(graph["vertices"])

    for edge in graph["edges"]:
        network.add_edge(edge[0], edge[1])

    positions = nx.spring_layout(network, seed=7)

    node_colors = []

    for vertex in graph["vertices"]:
        if highlighted_vertices and vertex in highlighted_vertices:
            node_colors.append("orange")
        else:
            node_colors.append("lightblue")

    nx.draw(
        network,
        positions,
        with_labels=True,
        node_color=node_colors,
        node_size=1200,
        arrows=graph["directed"]
    )

    if graph["weighted"]:
        edge_labels = {
            (edge[0], edge[1]): edge[2]
            for edge in graph["edges"]
        }

        nx.draw_networkx_edge_labels(
            network,
            positions,
            edge_labels=edge_labels
        )

    plt.title(title)
    plt.show()

def _get_weighted_neighbors(graph: dict, vertex: str) -> list:
    neighbors = []

    for edge in graph["edges"]:
        source = edge[0]
        target = edge[1]
        weight = edge[2] if graph["weighted"] else 1

        if source == vertex:
            neighbors.append((target, weight))

        if not graph["directed"] and target == vertex:
            neighbors.append((source, weight))

    return neighbors


def dijkstra(graph: dict, start: str, target: str) -> tuple:
    distances = {
        vertex: float("inf")
        for vertex in graph["vertices"]
    }

    previous = {
        vertex: None
        for vertex in graph["vertices"]
    }

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in _get_weighted_neighbors(
            graph,
            current_vertex
        ):
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    path = []
    current_vertex = target

    while current_vertex is not None:
        path.append(current_vertex)
        current_vertex = previous[current_vertex]

    path.reverse()

    return distances[target], path

def is_bipartite(graph: dict) -> bool:
    colors = {}

    for start in graph["vertices"]:
        if start in colors:
            continue

        colors[start] = 0
        queue = deque([start])

        while queue:
            vertex = queue.popleft()

            for neighbor in _get_neighbors(graph, vertex):
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[vertex]
                    queue.append(neighbor)

                elif colors[neighbor] == colors[vertex]:
                    return False

    return True

def prim(graph: dict) -> tuple:
    """
    Build a Minimum Spanning Tree using Prim's algorithm.

    Returns:
        A tuple containing:
        - selected edges
        - total weight
    """

    if graph["directed"]:
        raise ValueError("Prim requires an undirected graph.")

    if not graph["vertices"]:
        return [], 0

    # Start from the first vertex
    start = graph["vertices"][0]

    # Store vertices already included in the tree
    visited = {start}

    # Store candidate edges ordered by weight
    priority_queue = []

    # Add edges connected to the starting vertex
    for neighbor, weight in _get_weighted_neighbors(graph, start):
        heapq.heappush(
            priority_queue,
            (weight, start, neighbor)
        )

    result = []
    total_weight = 0

    # Repeatedly choose the cheapest edge
    while priority_queue:
        weight, source, target = heapq.heappop(priority_queue)

        # Ignore edges leading to an existing vertex
        if target in visited:
            continue

        # Add the new edge and vertex to the tree
        visited.add(target)
        result.append((source, target, weight))
        total_weight += weight

        # Add new candidate edges
        for neighbor, next_weight in _get_weighted_neighbors(
            graph,
            target
        ):
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (next_weight, target, neighbor)
                )

    return result, total_weight

def kruskal(graph: dict) -> tuple:
    """
    Build a Minimum Spanning Tree using Kruskal's algorithm.

    Returns:
        A tuple containing:
        - selected edges
        - total weight
    """

    if graph["directed"]:
        raise ValueError("Kruskal requires an undirected graph.")

    # Initially, every vertex belongs to its own set
    parent = {}

    for vertex in graph["vertices"]:
        parent[vertex] = vertex

    def find(vertex):
        # Find the representative of the vertex's set
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]

        return vertex

    def union(source, target):
        # Find the representatives of both vertices
        source_root = find(source)
        target_root = find(target)

        # Same representative means adding this edge creates a cycle
        if source_root == target_root:
            return False

        # Merge the two sets
        parent[source_root] = target_root
        return True

    # Store all edges as (weight, source, target)
    edges = []

    for edge in graph["edges"]:
        source = edge[0]
        target = edge[1]
        weight = edge[2] if graph["weighted"] else 1

        edges.append((weight, source, target))

    # Process edges from smallest to largest weight
    edges.sort()

    result = []
    total_weight = 0

    for weight, source, target in edges:
        # Add the edge only if it does not create a cycle
        if union(source, target):
            result.append((source, target, weight))
            total_weight += weight

    return result, total_weight


def ford_fulkerson(
    graph: dict,
    source: str,
    sink: str
) -> int:
    """
    Find the maximum flow from source to sink.
    """

    if not graph["directed"]:
        raise ValueError(
            "Ford-Fulkerson requires a directed graph."
        )

    # Build the capacity matrix
    capacity = {}

    for vertex in graph["vertices"]:
        capacity[vertex] = {}

        for target in graph["vertices"]:
            capacity[vertex][target] = 0

    for edge in graph["edges"]:
        start = edge[0]
        end = edge[1]
        value = edge[2]

        capacity[start][end] += value

    max_flow = 0

    while True:
        # Find an augmenting path using BFS
        parent = {source: None}
        queue = deque([source])

        while queue and sink not in parent:
            current = queue.popleft()

            for neighbor in graph["vertices"]:
                remaining = capacity[current][neighbor]

                if remaining > 0 and neighbor not in parent:
                    parent[neighbor] = current
                    queue.append(neighbor)

        # No augmenting path remains
        if sink not in parent:
            break

        # Find the smallest capacity on the path
        path_flow = float("inf")
        current = sink

        while current != source:
            previous = parent[current]
            path_flow = min(
                path_flow,
                capacity[previous][current]
            )
            current = previous

        # Update residual capacities
        current = sink

        while current != source:
            previous = parent[current]

            capacity[previous][current] -= path_flow
            capacity[current][previous] += path_flow

            current = previous

        max_flow += path_flow

    return max_flow


def _reachable_count(start: str, edges: list) -> int:
    adjacency = {}

    for vertex_a, vertex_b in edges:
        adjacency.setdefault(vertex_a, [])
        adjacency.setdefault(vertex_b, [])

        adjacency[vertex_a].append(vertex_b)
        adjacency[vertex_b].append(vertex_a)

    visited = set()
    stack = [start]

    while stack:
        vertex = stack.pop()

        if vertex in visited:
            continue

        visited.add(vertex)
        stack.extend(adjacency.get(vertex, []))

    return len(visited)

def _is_bridge(
    current: str,
    edge: tuple,
    remaining_edges: list
) -> bool:
    # Count reachable vertices before removal
    before = _reachable_count(
        current,
        remaining_edges
    )

    # Remove the candidate edge
    test_edges = remaining_edges.copy()
    test_edges.remove(edge)

    # Count reachable vertices after removal
    after = _reachable_count(
        current,
        test_edges
    )

    return after < before

def fleury(
    graph: dict,
    start: str = None
) -> list:
    """
    Find an Euler trail using Fleury's algorithm.
    """

    if graph["directed"]:
        raise ValueError(
            "Fleury requires an undirected graph."
        )

    remaining_edges = []

    for edge in graph["edges"]:
        remaining_edges.append(
            (edge[0], edge[1])
        )

    if start is None:
        start = graph["vertices"][0]

    trail = [start]
    current = start

    while remaining_edges:
        choices = []

        for edge in remaining_edges:
            if current in edge:
                choices.append(edge)

        if not choices:
            raise ValueError(
                "The graph does not have an Euler trail."
            )

        selected_edge = choices[0]

        # Avoid bridges when another edge is available
        if len(choices) > 1:
            for edge in choices:
                if not _is_bridge(
                    current,
                    edge,
                    remaining_edges
                ):
                    selected_edge = edge
                    break

        remaining_edges.remove(selected_edge)

        source = selected_edge[0]
        target = selected_edge[1]

        if current == source:
            current = target
        else:
            current = source

        trail.append(current)

    return trail

def hierholzer(
    graph: dict,
    start: str = None
) -> list:
    """
    Find an Euler trail using Hierholzer's algorithm.
    """

    if not graph["vertices"]:
        return []

    if start is None:
        start = graph["vertices"][0]

    adjacency = {
        vertex: []
        for vertex in graph["vertices"]
    }

    # Store edge IDs to handle each edge once
    for edge_id, edge in enumerate(graph["edges"]):
        source = edge[0]
        target = edge[1]

        adjacency[source].append(
            (target, edge_id)
        )

        if not graph["directed"]:
            adjacency[target].append(
                (source, edge_id)
            )

    stack = [start]
    circuit = []
    used_edges = set()

    while stack:
        current = stack[-1]

        # Remove already-used edges
        while (
            adjacency[current]
            and adjacency[current][-1][1] in used_edges
        ):
            adjacency[current].pop()

        if not adjacency[current]:
            circuit.append(stack.pop())
        else:
            neighbor, edge_id = adjacency[current].pop()

            if edge_id in used_edges:
                continue

            used_edges.add(edge_id)
            stack.append(neighbor)

    if len(used_edges) != len(graph["edges"]):
        raise ValueError(
            "The graph does not have an Euler trail."
        )

    circuit.reverse()

    return circuit
