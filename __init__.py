from .area_calculator import (
    square_area,
    rectangle_area,
    parallelogram_area,
    triangle_area,
    right_triangle_area,
    equilateral_triangle_area,
    trapezoid_area,
    rhombus_area,
    square_as_rhombus_area,
    circle_area,
    annulus_area,
    sector_area,
    segment_area,
    ellipse_area,
    polygon_shoelace_area,
    cube_surface_area,
    rectangular_parallelepiped_surface_area,
    cylinder_surface_area,
    cone_surface_area,
    frustum_surface_area,
    sphere_surface_area
)
from .builder_for_flask_jsonify import bake
from .dictionarily import Dictionarily
from .easy_sql import EasySQL
from .memory import Memory
from .stackily import Stackily
from .test import test_method
from . import excellent_reader
from . import sort

__all__ = [
    "square_area",
    "rectangle_area",
    "parallelogram_area",
    "triangle_area",
    "right_triangle_area",
    "equilateral_triangle_area",
    "trapezoid_area",
    "rhombus_area",
    "square_as_rhombus_area",
    "circle_area",
    "annulus_area",
    "sector_area",
    "segment_area",
    "ellipse_area",
    "polygon_shoelace_area",
    "cube_surface_area",
    "rectangular_parallelepiped_surface_area",
    "cylinder_surface_area",
    "cone_surface_area",
    "frustum_surface_area",
    "sphere_surface_area",
    "bake",
    "Dictionarily",
    "EasySQL",
    "Memory",
    "Stackily",
    "test_method",
    "excellent_reader",
    "sort",
]

# To run unit tests, use the following command:
# python -m unittest test_all.py

# To run unit tests without print statements, use the following command:
# python -m unittest -b test_all.py

# changes:
# - update package building