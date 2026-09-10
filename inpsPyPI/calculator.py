import math

class CollatzCalculator:
    @staticmethod
    def calculate(number):
        sequence = [number]
        num = number
        while num != 1:
            num = num // 2 if num % 2 == 0 else num * 3 + 1
            sequence.append(num)
        return sequence

class AreaCalculator:
    @staticmethod
    def square_area(a):
        """Square: S = a^2"""
        return a**2

    @staticmethod
    def rectangle_area(a, b):
        """Rectangle: S = a * b"""
        return a * b

    @staticmethod
    def parallelogram_area(a, h):
        """Parallelogram: S = a * h"""
        return a * h

    @staticmethod
    def triangle_area(a, h):
        """Triangle: S = 1/2 * a * h"""
        return 0.5 * a * h

    @staticmethod
    def right_triangle_area(a, b):
        """Right Triangle: S = 1/2 * a * b"""
        return 0.5 * a * b

    @staticmethod
    def equilateral_triangle_area(a):
        """Equilateral Triangle: S = (sqrt(3)/4) * a^2"""
        return (math.sqrt(3) / 4) * (a**2)

    @staticmethod
    def trapezoid_area(a, b, h):
        """Trapezoid: S = ((a + b) / 2) * h"""
        return ((a + b) / 2) * h

    @staticmethod
    def rhombus_area(d1, d2):
        """Rhombus: S = (d1 * d2) / 2"""
        return (d1 * d2) / 2

    @staticmethod
    def square_as_rhombus_area(d):
        """Square (as a Rhombus): S = d^2 / 2"""
        return (d**2) / 2

    @staticmethod
    def circle_area(r):
        """Circle: S = pi * r^2"""
        return math.pi * (r**2)

    @staticmethod
    def annulus_area(R, r):
        """Annulus (Ring): S = pi * (R^2 - r^2)"""
        return math.pi * (R**2 - r**2)

    @staticmethod
    def sector_area(r, alpha_degrees):
        """Sector of a Circle: S = (alpha / 360) * pi * r^2"""
        return (alpha_degrees / 360) * math.pi * (r**2)

    @staticmethod
    def segment_area(r, alpha_degrees):
        """Segment of a Circle: S = (alpha / 360) * pi * r^2 - 1/2 * r^2 * sin(alpha)"""
        alpha_radians = math.radians(alpha_degrees)
        sector_part = (alpha_degrees / 360) * math.pi * (r**2)
        triangle_part = 0.5 * (r**2) * math.sin(alpha_radians)
        return sector_part - triangle_part

    @staticmethod
    def ellipse_area(a, b):
        """Ellipse: S = pi * a * b"""
        return math.pi * a * b

    @staticmethod
    def polygon_shoelace_area(vertices):
        """Polygon (Shoelace Formula): S = 1/2 * |sum(x_i * y_{i+1} - x_{i+1} * y_i)|

        'vertices' should be a list of (x, y) tuples in sequential order.
        """
        n = len(vertices)
        area = 0.0
        for i in range(n):
            j = (i + 1) % n
            area += vertices[i][0] * vertices[j][1]
            area -= vertices[j][0] * vertices[i][1]
        return abs(area) / 2.0

    @staticmethod
    def cube_surface_area(a):
        """Cube: S = 6 * a^2"""
        return 6 * (a**2)

    @staticmethod
    def rectangular_parallelepiped_surface_area(a, b, c):
        """Rectangular Parallelepiped: S = 2 * (a*b + a*c + b*c)"""
        return 2 * (a * b + a * c + b * c)

    @staticmethod
    def cylinder_surface_area(r, h):
        """Cylinder: S = 2 * pi * r * (r + h)"""
        return 2 * math.pi * r * (r + h)

    @staticmethod
    def cone_surface_area(r, l):
        """Cone: S = pi * r * (r + l)"""
        return math.pi * r * (r + l)

    @staticmethod
    def frustum_surface_area(R, r, l):
        """Frustum of a Cone: S = pi * (R + r) * l + pi * (R^2 + r^2)"""
        lateral_area = math.pi * (R + r) * l
        base_areas = math.pi * (R**2 + r**2)
        return lateral_area + base_areas

    @staticmethod
    def sphere_surface_area(r):
        """Sphere: S = 4 * pi * r^2"""
        return 4 * math.pi * (r**2)