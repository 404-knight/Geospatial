import geopandas
countries = geopandas.read_file("countries.geojson")
countries.head()
countries.plot()
type(countries)
countries.geometry
countries.geometry.area
