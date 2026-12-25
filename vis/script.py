#Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import contextily 
# Read the restaurants csv file
restaurants = pd.read_csv("Data/Paris/paris_restaurants.csv")

# A figure of all restaurants with background
fig, ax = plt.subplots()
ax.plot(restaurants['x'], restaurants['y'], 'o',markersize=1)
contextily.add_basemap(ax)
plt.show()
