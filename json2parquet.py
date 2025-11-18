import geopandas as gpd

# Read your GeoJSON
gdf = gpd.read_file("texas_power_osmnx.geojson")

# Save as GeoParquet (will be much smaller)
gdf.to_parquet("texas_power.parquet")

# Read it back (very fast)
# gdf = gpd.read_parquet("texas_power.parquet")