"""Download with the overpass API

This isn't great because it's a pretty large dataset. You'll get the warning:

    UserWarning: This area is 383 times your configured Overpass max query area size. It will automatically be divided up into multiple sub-queries accordingly. This may take a long time. 
    multi_poly_proj = utils_geo._consolidate_subdivide_geometry(poly_proj)

"""
import osmnx as ox

# Download power infrastructure for Texas
tags = {'power': True}
gdf = ox.features_from_place('Texas, USA', tags)

# Or use a bounding box
# north, south, east, west coordinates for Texas
# bbox = (36.5, 25.8, -93.5, -106.6)
# gdf = ox.features_from_bbox(bbox=bbox, tags=tags)

# Save to file
gdf.to_file("texas_power_osmnx.geojson", driver="GeoJSON")