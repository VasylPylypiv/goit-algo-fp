"""Iterative DFS and BFS tree traversal visualizations with color gradients."""

from __future__ import annotations

from collections import deque
from typing import Callable, Iterable, List, Optional, Sequence, Tuple

import matplotlib.pyplot as plt
import networkx as nx

from task4 import Node, add_edges, build_heap_tree


Color = Tuple[int, int, int]


def rgb_to_hex(color: Color) -> str:
    """Convert an (R, G, B) tuple to a hex color string."""
    return "#{:02X}{:02X}{:02X}".format(*color)


def color_gradient(steps: int, start: Color = (25, 40, 70), end: Color = (200, 230, 255)) -> List[str]:
    """
    Build a dark-to-light gradient with the requested number of steps.

    Returns a list of hex color strings.
    """
    if steps <= 0:
        return []
    if steps == 1:
        return [rgb_to_hex(start)]

    gradient = []
    for i in range(steps):
        mix = i / (steps - 1)
        r = int(start[0] + (end[0] - start[0]) * mix)
        g = int(start[1] + (end[1] - start[1]) * mix)
        b = int(start[2] + (end[2] - start[2]) * mix)
        gradient.append(rgb_to_hex((r, g, b)))
    return gradient


def iterative_dfs(root: Optional[Node]) -> List[Node]:
    """Depth-first traversal implemented with an explicit stack."""
    if root is None:
        return []

    order: List[Node] = []
    stack: List[Node] = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def iterative_bfs(root: Optional[Node]) -> List[Node]:
    """Breadth-first traversal implemented with a queue."""
    if root is None:
        return []

    order: List[Node] = []
    queue: deque[Node] = deque([root])
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order


def draw_tree(tree_root: Node, title: str) -> None:
    """Draw the tree rooted at `tree_root` with NetworkX."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
    )
    plt.show()


def visualize_traversal(
    heap: Sequence[int | float | str],
    traversal_fn: Callable[[Optional[Node]], List[Node]],
    title: str,
) -> None:
    """Build a tree from the heap, apply colors in traversal order, and plot it."""
    root = build_heap_tree(heap)
    if root is None:
        print("Heap is empty; nothing to visualize.")
        return

    order = traversal_fn(root)
    colors = color_gradient(len(order))
    for node, color in zip(order, colors):
        node.color = color

    draw_tree(root, title)


def visualize_dfs_and_bfs(heap: Iterable[int | float | str]) -> None:
    """Render both traversals one after another for the provided heap."""
    heap_list = list(heap)
    visualize_traversal(heap_list, iterative_dfs, "DFS (stack-based)")
    visualize_traversal(heap_list, iterative_bfs, "BFS (queue-based)")


if __name__ == "__main__":
    sample_heap = [0, 4, 1, 5, 10, 3]
    visualize_dfs_and_bfs(sample_heap)
