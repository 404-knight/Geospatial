# Import the Point geometry
from shapely.geometry import Point

# Construct a point object for the Eiffel Tower
x_coordinate = 255422.6
y_coordinate = 6250868.9
eiffel_tower = Point(x_coordinate, y_coordinate)

# Print the result
print(eiffel_tower)


