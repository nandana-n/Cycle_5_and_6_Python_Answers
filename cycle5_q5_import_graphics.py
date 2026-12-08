# Selective import
from graphics.rectangle import rectangle_area, rectangle_perimeter

# Import a module with an alias
import graphics.circle as circle

# Import all public names from these modules
from graphics.three_d_graphics.cuboid import *
from graphics.three_d_graphics.sphere import *

l = float(input("Rectangle length: "))
b = float(input("Rectangle breadth: "))
print("Rectangle area:", rectangle_area(l, b))
print("Rectangle perimeter:", rectangle_perimeter(l, b))

r = float(input("Circle radius: "))
print("Circle area:", circle.circle_area(r))
print("Circle perimeter:", circle.circle_perimeter(r))

l = float(input("Cuboid length: "))
b = float(input("Cuboid breadth: "))
h = float(input("Cuboid height: "))
print("Cuboid surface area:", cuboid_surface_area(l, b, h))
print("Cuboid total edge length:", cuboid_total_edge_length(l, b, h))

r = float(input("Sphere radius: "))
print("Sphere surface area:", sphere_surface_area(r))
print("Sphere great-circle circumference:", sphere_great_circle_circumference(r))
