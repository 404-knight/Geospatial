import pandas as pd
import contextily
import geopandas 
import matplotlib.pyplot as plt
# Read the restaurants csv file into a DataFrame
df = pd.read_csv("../Data/Paris/paris_restaurants.csv")

# Convert it to a GeoDataFrame
restaurants = geopandas.GeoDataFrame(df, geometry=geopandas.points_from_xy(df.x, df.y))

# Inspect the first rows of the restaurants GeoDataFrame
print(restaurants.head())

# Make a plot of the restaurants
ax = restaurants.plot(markersize=1)
import contextily
contextily.add_basemap(ax)
plt.show()
