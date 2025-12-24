"""Fractal drawing: Pythagoras tree using recursion."""

from __future__ import annotations

import turtle
from typing import Callable, List, Tuple

ColorFunc = Callable[[int], Tuple[int, int, int]]


def draw_polygon(points: List[complex]) -> None:
    """Draw a closed polygon defined by complex plane points."""
    turtle.penup()
    turtle.goto(points[0].real, points[0].imag)
    turtle.pendown()
    for point in points[1:]:
        turtle.goto(point.real, point.imag)
    turtle.goto(points[0].real, points[0].imag)


def draw_tree(origin: complex, base: complex, level: int, color_fn: ColorFunc) -> None:
    """Recursively draw the Pythagoras tree squares."""
    if level <= 0:
        return

    turtle.pencolor(color_fn(level))

    # Square corners built from an origin point and a base vector.
    perpendicular = base * 1j
    p0 = origin
    p1 = origin + base
    p2 = p1 + perpendicular
    p3 = origin + perpendicular

    draw_polygon([p0, p1, p2, p3])

    # The apex of the right triangle on the square's top edge.
    top = p3 + (base + perpendicular) / 2

    # Vectors for the child squares are scaled/rotated versions of the parent.
    left_base = (base + perpendicular) / 2
    right_base = (base - perpendicular) / 2

    draw_tree(p3, left_base, level - 1, color_fn)
    draw_tree(top, right_base, level - 1, color_fn)


def main() -> None:
    turtle.title("Pythagoras Tree")
    turtle.speed(0)
    turtle.hideturtle()
    turtle.colormode(255)

    try:
        level = int(
            turtle.numinput(
                "Recursion Level",
                "Enter recursion level (recommended 6-10):",
                default=8,
                minval=1,
                maxval=12,
            )
            or 0
        )
    except (TypeError, ValueError):
        level = 0

    if level <= 0:
        print("No recursion level provided. Exiting.")
        return

    # Start from the bottom center of the screen.
    screen = turtle.Screen()
    width, height = screen.window_width(), screen.window_height()
    base_length = min(width, height) * 0.15
    start_point = complex(0, -height * 0.35)
    base_vector = base_length + 0j

    # Color gradient from base (brown) to leaves (green).
    def color_for_depth(depth: int) -> tuple[int, int, int]:
        mix = depth / level
        r = int(139 * (1 - mix) + 34 * mix)
        g = int(69 * (1 - mix) + 139 * mix)
        b = int(19 * (1 - mix) + 34 * mix)
        return r, g, b

    draw_tree(start_point, base_vector, level, color_for_depth)
    screen.mainloop()


if __name__ == "__main__":
    main()
