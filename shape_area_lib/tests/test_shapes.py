import pytest
import math
from shape_area import Circle, Triangle, Rectangle, calculate_area


def test_circle_area():
    circle = Circle(5)
    assert math.isclose(circle.area(), math.pi * 25, rel_tol=1e-9)
    
def test_circle_invalid_radius():
    with pytest.raises(ValueError):
        Circle(-1)



def test_triangle_area():
    triangle = Triangle(3, 4, 5)
    assert math.isclose(triangle.area(), 6.0, rel_tol=1e-9)
    
def test_triangle_invalid_sides():
    with pytest.raises(ValueError):
        Triangle(1, 2, 3)  # 1+2=3, not >3
    
def test_triangle_negative_sides():
    with pytest.raises(ValueError):
        Triangle(3, -4, 5)
    
def test_is_right_angled():
    triangle = Triangle(3, 4, 5)
    assert triangle.is_right_angled()
    
def test_not_right_angled():
    triangle = Triangle(2, 3, 4)
    assert not triangle.is_right_angled()
    
def test_is_right_angled_with_float():
    triangle = Triangle(1, 1, math.sqrt(2))
    assert triangle.is_right_angled()


def test_calculate_area_polymorphism():
    shapes = [Circle(1), Triangle(3, 4, 5)]
    areas = [calculate_area(s) for s in shapes]
    assert math.isclose(areas[0], math.pi, rel_tol=1e-9)
    assert math.isclose(areas[1], 6.0, rel_tol=1e-9)

    


def test_rectangle_area():
    rect = Rectangle(3, 4)
    assert rect.area() == 12