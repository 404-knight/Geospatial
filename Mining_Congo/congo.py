# Import GeoPandas and Matplotlib
import geopandas
import matplotlib.pyplot as plt
import pyogrio

pyogrio.set_gdal_config_options({"SHAPE_RESTORE_SHX": "YES"})

# Read the mining site data
mining_sites = geopandas.read_file("../Data/Mines/ipis_cod_mines.geojson")
national_parks = geopandas.read_file("../Data/cod_conservation.shp")

# Print the first rows and the CRS information
print(mining_sites.head())
print(national_parks.head())
print(mining_sites.crs)
print(national_parks.crs)

# Make a quick visualisation
mining_sites.plot()
plt.show()

national_parks.plot()
plt.show()

# Plot the natural parks and mining site data
ax = national_parks.plot()
mining_sites.plot(ax=ax, color='red')
plt.show()

# Convert both datasets to UTM projection
mining_sites_utm = mining_sites.to_crs(epsg=32735)
national_parks_utm = national_parks.to_crs(epsg=32735)

# Plot the converted data again
ax = national_parks_utm.plot()
mining_sites_utm.plot(ax=ax, color='red')
plt.show()

# Plot of the parks and mining sites
ax = national_parks.plot(color='green')
mining_sites.plot(ax=ax, markersize=5)
plt.show()

print(type(goma))

# Create a buffer of 50km around Goma
goma_buffer = goma.buffer(50000)

# The buffer is a polygon
print(type(goma_buffer))

# Check how many sites are located within the buffer
mask = mining_sites.within(goma_buffer)
print(mask.sum())

# Calculate the area of national park within the buffer
intersections = national_parks.intersection(goma_buffer)
print(intersections.area.sum() / (1000**2))
