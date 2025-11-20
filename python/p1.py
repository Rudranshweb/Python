import math

angle = 60
radius = 42

arc_length = (angle / 360) * 2 * math.pi * radius
side = arc_length / 4
area = side * side

print("Area of the square is:", area)