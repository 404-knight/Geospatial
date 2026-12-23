import contextily
import geopandas
import matplotlib.pyplot as plt
import pandas as pd
from shapely.geometry import Point

df = pd.read_csv('../Data/Paris/paris_restaurants.csv')
# Convert it to a GeoDataFrame
restaurants = geopandas.GeoDataFrame(df, geometry=geopandas.points_from_xy(df.x, df.y))
# The distance from each restaurant to the Eiffel Tower
x_coordinate = 255422.6
y_coordinate = 6250868.9
eiffel_tower = Point(x_coordinate, y_coordinate)

dist_eiffel = restaurants.distance(eiffel_tower)
print(type(restaurants))

# The distance to the closest restaurant
print(dist_eiffel.min())

# Filter the restaurants for closer than 1 km
restaurants_eiffel = restaurants[dist_eiffel < 1000]

# Make a plot of the close-by restaurants
ax = restaurants_eiffel.plot()
geopandas.GeoSeries([eiffel_tower]).plot(ax=ax, color='red')
contextily.add_basemap(ax)
ax.set_axis_off()
plt.show()
