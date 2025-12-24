"""Dijkstra shortest paths using a binary min-heap."""

from __future__ import annotations

from heapq import heappop, heappush
from typing import Dict, List, Optional, Tuple


class Graph:
    def __init__(self) -> None:
        self.adjacency: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, u: str, v: str, weight: float, bidirectional: bool = True) -> None:
        """Add an edge; by default the graph is undirected."""
        if weight < 0:
            raise ValueError("Dijkstra requires non-negative edge weights")
        self.adjacency.setdefault(u, []).append((v, weight))
        if bidirectional:
            self.adjacency.setdefault(v, []).append((u, weight))
        else:
            self.adjacency.setdefault(v, [])

    def neighbors(self, node: str) -> List[Tuple[str, float]]:
        return self.adjacency.get(node, [])

    def vertices(self) -> List[str]:
        nodes = set(self.adjacency.keys())
        for neighbors in self.adjacency.values():
            for neighbor, _ in neighbors:
                nodes.add(neighbor)
        return list(nodes)


def dijkstra(graph: Graph, start: str) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """Compute shortest paths from start using a priority queue."""
    nodes = graph.vertices()
    if start not in nodes:
        raise ValueError(f"Start vertex {start!r} is not in the graph")

    distances = {vertex: float("inf") for vertex in nodes}
    previous: Dict[str, Optional[str]] = {vertex: None for vertex in nodes}
    distances[start] = 0.0

    heap: List[Tuple[float, str]] = []
    heappush(heap, (0.0, start))

    while heap:
        current_distance, current = heappop(heap)
        if current_distance > distances[current]:
            continue  # Skip outdated queue entry.

        for neighbor, weight in graph.neighbors(current):
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heappush(heap, (new_distance, neighbor))

    return distances, previous


def reconstruct_path(
    previous: Dict[str, Optional[str]], start: str, target: str
) -> List[str]:
    path = []
    current: Optional[str] = target
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous[current]

    if not path or path[-1] != start:
        return []
    path.reverse()
    return path


def build_sample_graph() -> Graph:
    graph = Graph()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 5)
    graph.add_edge("B", "D", 10)
    graph.add_edge("C", "E", 3)
    graph.add_edge("E", "D", 4)
    graph.add_edge("D", "F", 11)
    return graph


def main() -> None:
    graph = build_sample_graph()
    start = "A"
    distances, previous = dijkstra(graph, start)

    print(f"Shortest distances from {start}:")
    for vertex in sorted(distances):
        print(f"{vertex}: {distances[vertex]}")

    target = "F"
    path = reconstruct_path(previous, start, target)
    if path:
        print(f"Path to {target}: {' -> '.join(path)} (weight {distances[target]})")
    else:
        print(f"No path to {target}")


if __name__ == "__main__":
    main()
