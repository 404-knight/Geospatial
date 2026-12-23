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
