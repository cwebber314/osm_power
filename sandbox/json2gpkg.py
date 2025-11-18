"""geoJSON to GeoPackage (sqlite)

because json is really verbose and really big (4 GB for texas power)
"""
import geopandas as gpd

# Read your GeoJSON
gdf = gpd.read_file("texas_power_osmnx.geojson")
gdf.to_file("texas_power.gpkg", driver="GPKG")