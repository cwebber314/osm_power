"""
Your best option is probably to download the texas data set first from:

    https://download.geofabrik.de/north-america/us/texas.html


"""

from pyrosm import OSM, get_data

# Option: Download manually and point to local copy
# The full data is 600 MB
fp = 'texas-251117.osm.pbf'

# Option: download data directly. 
# fp = get_data("texas")

# Initialize and read power infrastructure
osm = OSM(fp)
power = osm.get_data_by_custom_criteria(
    custom_filter={'power': True},
    filter_type='keep'
)

# Save to file
power.to_file("texas_power_pyrosm.geojson", driver="GeoJSON")
