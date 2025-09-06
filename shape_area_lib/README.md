# shape-area-lib

A Python library to calculate areas of geometric shapes.

## Features

- `Circle` with radius validation
- `Triangle` with side validation and right-angle check
- `Rectangle` with dimension validation
- `calculate_area` function supporting all shapes

## Installation

```bash
git clone https://github.com/NikaL25/shape-area-lib.git
cd shape-area-lib
pip install -e .[dev]


##  https://github.com/NikaL25/shape-area-lib.git

from shape_area import Circle, Triangle, Rectangle, calculate_area

circle = Circle(5)
print(circle.area())

triangle = Triangle(3, 4, 5)
print(triangle.area())
print(triangle.is_right_angled())

rectangle = Rectangle(3, 4)
print(rectangle.area())

shapes = [circle, triangle, rectangle]
areas = [calculate_area(s) for s in shapes]
print(areas)


## Running Tests

Run tests with:
pytest tests
