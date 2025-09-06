from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        """Calculate the area of the shape."""
        pass

class Circle(Shape):
    def __init__(self, radius):
        if radius <= 0:
            raise ValueError("Radius must be positive.")
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    

class Triangle(Shape):
    def __init__(self, side_a, side_b, side_c):
        if side_a <= 0 or side_b <= 0 or side_c <= 0:
            raise ValueError("Sides must be positive.")
        if not self._is_valid_triangle(side_a, side_b, side_c):
            raise ValueError("Invalid triangle sides.")
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
    
    @staticmethod
    def _is_valid_triangle(a, b, c):
        return a + b > c and a + c > b and b + c > a
    
    def area(self):
        # Heron's formula
        s = (self.side_a + self.side_b + self.side_c) / 2
        return math.sqrt(s * (s - self.side_a) * (s - self.side_b) * (s - self.side_c))
    
    def is_right_angled(self, epsilon=1e-6):
        sides = sorted([self.side_a, self.side_b, self.side_c])
        return abs(sides[2]**2 - (sides[0]**2 + sides[1]**2)) < epsilon
    
def calculate_area(shape: Shape) -> float:
    return shape.area()


class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive.")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height