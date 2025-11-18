# Texas Power data from OSM

## Setup QGIS and osgeo4w

Install QGIS from the OSGeo4W installer. Make sure you choose to install osmium-tool.

## Get the OSM data

Download the texas OSM data to your local machine. From [here](https://download.geofabrik.de/north-america/us/texas.html)

## Filter the power layer

Filter out just the power layer. Open the OSGeo4W shell and run the command:
```
osmium tags-filter texas-251117.osm.pbf w/power n/power r/power -o texas-power.osm.pbf
```

## Explore in QGIS

Load the smaller `texas-power.osm.pbf` in QGIS. Probalby just show the lines layer.
There are a lot of points.

If you want to export to another file format use QGIS.

If you did everything right, it should look something like this ![qgis_texas_power.png](qgis_texas_power.png)