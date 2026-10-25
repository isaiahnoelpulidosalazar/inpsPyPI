import math
import unittest

from inpsPyPI.calculator import AreaCalculator as A
from inpsPyPI.calculator import CollatzCalculator


class TestCollatz(unittest.TestCase):
    def test_sequence(self):
        self.assertEqual(CollatzCalculator.calculate(6), [6, 3, 10, 5, 16, 8, 4, 2, 1])
        self.assertEqual(CollatzCalculator.calculate(1), [1])

    def test_iterate_is_lazy(self):
        it = CollatzCalculator.iterate(27)
        self.assertEqual(next(it), 27)

    def test_invalid_input_raises_instead_of_looping_forever(self):
        for bad in (0, -5, 2.5, True, "7"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    CollatzCalculator.calculate(bad)


class TestAreaCalculator(unittest.TestCase):
    def test_2d(self):
        self.assertEqual(A.square_area(4), 16)
        self.assertEqual(A.rectangle_area(4, 5), 20)
        self.assertEqual(A.parallelogram_area(4, 5), 20)
        self.assertEqual(A.triangle_area(10, 4), 20)
        self.assertEqual(A.right_triangle_area(3, 4), 6)
        self.assertAlmostEqual(A.equilateral_triangle_area(2), math.sqrt(3))
        self.assertEqual(A.trapezoid_area(2, 4, 5), 15)
        self.assertEqual(A.rhombus_area(4, 6), 12)
        self.assertEqual(A.square_as_rhombus_area(4), 8)
        self.assertAlmostEqual(A.circle_area(5), 78.5398, places=3)
        self.assertAlmostEqual(A.annulus_area(5, 3), math.pi * 16)
        self.assertAlmostEqual(A.sector_area(5, 60), 13.0900, places=3)
        self.assertAlmostEqual(A.segment_area(5, 60), 2.26465, places=4)
        self.assertAlmostEqual(A.ellipse_area(2, 3), 6 * math.pi)

    def test_polygon(self):
        self.assertEqual(A.polygon_shoelace_area([(0, 0), (4, 0), (4, 3), (0, 3)]), 12.0)
        # orientation-independent
        self.assertEqual(A.polygon_shoelace_area([(0, 3), (4, 3), (4, 0), (0, 0)]), 12.0)
        with self.assertRaises(ValueError):
            A.polygon_shoelace_area([(0, 0), (1, 1)])

    def test_3d(self):
        self.assertEqual(A.cube_surface_area(3), 54)
        self.assertEqual(A.rectangular_parallelepiped_surface_area(1, 2, 3), 22)
        self.assertAlmostEqual(A.cylinder_surface_area(3, 10), 245.0442, places=3)
        self.assertAlmostEqual(A.cone_surface_area(3, 5), 24 * math.pi)
        self.assertAlmostEqual(A.frustum_surface_area(3, 2, 5), math.pi * 25 + math.pi * 13)
        self.assertAlmostEqual(A.sphere_surface_area(3), 113.0973, places=3)

    def test_validation(self):
        with self.assertRaises(ValueError):
            A.circle_area(-1)
        with self.assertRaises(ValueError):
            A.annulus_area(1, 2)


if __name__ == "__main__":
    unittest.main()
