"""Binary heap visualization using NetworkX and matplotlib."""

from __future__ import annotations

import uuid
from typing import Iterable, List, Optional, Sequence

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key: int | float | str, color: str = "skyblue") -> None:
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val = key
        self.color = color  # Additional argument to store node color
        self.id = str(uuid.uuid4())  # Unique identifier for each node


def add_edges(
    graph: nx.DiGraph,
    node: Optional[Node],
    pos: dict[str, tuple[float, float]],
    x: float = 0.0,
    y: float = 0.0,
    layer: int = 1,
) -> nx.DiGraph:
    """Recursively add edges and position info for drawing."""
    if node is None:
        return graph

    graph.add_node(node.id, color=node.color, label=node.val)

    if node.left:
        graph.add_edge(node.id, node.left.id)
        left_x = x - 1 / 2**layer
        pos[node.left.id] = (left_x, y - 1)
        add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

    if node.right:
        graph.add_edge(node.id, node.right.id)
        right_x = x + 1 / 2**layer
        pos[node.right.id] = (right_x, y - 1)
        add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root: Node) -> None:
    """Draw the tree rooted at `tree_root`."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()


def build_heap_tree(heap: Sequence[int | float | str]) -> Optional[Node]:
    """Convert an array-based heap into a linked Node tree."""
    if not heap:
        return None

    nodes: List[Node] = [Node(value) for value in heap]
    for i, node in enumerate(nodes):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        if left_idx < len(nodes):
            node.left = nodes[left_idx]
        if right_idx < len(nodes):
            node.right = nodes[right_idx]
    return nodes[0]


def visualize_heap(heap: Iterable[int | float | str]) -> None:
    """Create and display a binary heap visualization from the given iterable."""
    heap_list = list(heap)
    root = build_heap_tree(heap_list)
    if root is None:
        print("Heap is empty; nothing to visualize.")
        return

    draw_tree(root)


if __name__ == "__main__":
    # Example uses the same labels as the original sample tree
    sample_heap = [0, 4, 1, 5, 10, 3]
    visualize_heap(sample_heap)
