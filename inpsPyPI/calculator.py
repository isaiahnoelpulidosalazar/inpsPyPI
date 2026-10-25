from __future__ import annotations

import math
from collections.abc import Iterator, Sequence


def _non_negative(**values: float) -> None:
    for name, v in values.items():
        if v < 0:
            raise ValueError(f"{name} must be >= 0, got {v}")


class CollatzCalculator:
    @staticmethod
    def iterate(number: int) -> Iterator[int]:
        """Lazily yield the Collatz sequence (O(1) memory)."""
        # Validate eagerly: 0 or negatives previously caused an infinite loop.
        if isinstance(number, bool) or not isinstance(number, int) or number < 1:
            raise ValueError(f"number must be a positive integer, got {number!r}")
        return CollatzCalculator._walk(number)

    @staticmethod
    def _walk(n: int) -> Iterator[int]:
        yield n
        while n != 1:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            yield n

    @staticmethod
    def calculate(number: int) -> list[int]:
        return list(CollatzCalculator.iterate(number))


class AreaCalculator:
    @staticmethod
    def square_area(a: float) -> float:
        """Square: S = a^2"""
        _non_negative(a=a)
        return a * a

    @staticmethod
    def rectangle_area(a: float, b: float) -> float:
        """Rectangle: S = a * b"""
        _non_negative(a=a, b=b)
        return a * b

    @staticmethod
    def parallelogram_area(a: float, h: float) -> float:
        """Parallelogram: S = a * h"""
        _non_negative(a=a, h=h)
        return a * h

    @staticmethod
    def triangle_area(a: float, h: float) -> float:
        """Triangle: S = 1/2 * a * h"""
        _non_negative(a=a, h=h)
        return 0.5 * a * h

    @staticmethod
    def right_triangle_area(a: float, b: float) -> float:
        """Right Triangle: S = 1/2 * a * b"""
        _non_negative(a=a, b=b)
        return 0.5 * a * b

    @staticmethod
    def equilateral_triangle_area(a: float) -> float:
        """Equilateral Triangle: S = (sqrt(3)/4) * a^2"""
        _non_negative(a=a)
        return (math.sqrt(3) / 4) * a * a

    @staticmethod
    def trapezoid_area(a: float, b: float, h: float) -> float:
        """Trapezoid: S = ((a + b) / 2) * h"""
        _non_negative(a=a, b=b, h=h)
        return ((a + b) / 2) * h

    @staticmethod
    def rhombus_area(d1: float, d2: float) -> float:
        """Rhombus: S = (d1 * d2) / 2"""
        _non_negative(d1=d1, d2=d2)
        return (d1 * d2) / 2

    @staticmethod
    def square_as_rhombus_area(d: float) -> float:
        """Square (as a Rhombus): S = d^2 / 2"""
        _non_negative(d=d)
        return (d * d) / 2

    @staticmethod
    def circle_area(r: float) -> float:
        """Circle: S = pi * r^2"""
        _non_negative(r=r)
        return math.pi * r * r

    @staticmethod
    def annulus_area(R: float, r: float) -> float:
        """Annulus (Ring): S = pi * (R^2 - r^2)"""
        _non_negative(R=R, r=r)
        if R < r:
            raise ValueError("outer radius R must be >= inner radius r")
        return math.pi * (R * R - r * r)

    @staticmethod
    def sector_area(r: float, alpha_degrees: float) -> float:
        """Sector of a Circle: S = (alpha / 360) * pi * r^2"""
        _non_negative(r=r)
        return (alpha_degrees / 360) * math.pi * r * r

    @staticmethod
    def segment_area(r: float, alpha_degrees: float) -> float:
        """Segment of a Circle: S = sector - 1/2 * r^2 * sin(alpha)"""
        # Reuses sector_area instead of duplicating the formula.
        triangle = 0.5 * r * r * math.sin(math.radians(alpha_degrees))
        return AreaCalculator.sector_area(r, alpha_degrees) - triangle

    @staticmethod
    def ellipse_area(a: float, b: float) -> float:
        """Ellipse: S = pi * a * b"""
        _non_negative(a=a, b=b)
        return math.pi * a * b

    @staticmethod
    def polygon_shoelace_area(vertices: Sequence[tuple[float, float]]) -> float:
        """Polygon (Shoelace Formula): S = 1/2 * |sum(x_i * y_{i+1} - x_{i+1} * y_i)|

        'vertices' should be a list of (x, y) tuples in sequential order.
        """
        if len(vertices) < 3:
            raise ValueError("a polygon needs at least 3 vertices")
        shifted = [*vertices[1:], vertices[0]]  # pair each vertex with its successor
        twice_area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(vertices, shifted))
        return abs(twice_area) / 2.0

    @staticmethod
    def cube_surface_area(a: float) -> float:
        """Cube: S = 6 * a^2"""
        _non_negative(a=a)
        return 6 * a * a

    @staticmethod
    def rectangular_parallelepiped_surface_area(a: float, b: float, c: float) -> float:
        """Rectangular Parallelepiped: S = 2 * (a*b + a*c + b*c)"""
        _non_negative(a=a, b=b, c=c)
        return 2 * (a * b + a * c + b * c)

    @staticmethod
    def cylinder_surface_area(r: float, h: float) -> float:
        """Cylinder: S = 2 * pi * r * (r + h)"""
        _non_negative(r=r, h=h)
        return 2 * math.pi * r * (r + h)

    @staticmethod
    def cone_surface_area(r: float, l: float) -> float:
        """Cone: S = pi * r * (r + l)"""
        _non_negative(r=r, l=l)
        return math.pi * r * (r + l)

    @staticmethod
    def frustum_surface_area(R: float, r: float, l: float) -> float:
        """Frustum of a Cone: S = pi * (R + r) * l + pi * (R^2 + r^2)"""
        _non_negative(R=R, r=r, l=l)
        return math.pi * (R + r) * l + math.pi * (R * R + r * r)

    @staticmethod
    def sphere_surface_area(r: float) -> float:
        """Sphere: S = 4 * pi * r^2"""
        _non_negative(r=r)
        return 4 * math.pi * r * r
