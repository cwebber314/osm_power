# Other ideas 

These ideas didn't quite work the first iem

## osmnx

Setup python:
```sh
pip install osmnx
```

To download the dataset use:
```sh
python download_osmnx.py
```

This takes ~20 minutes and the resulting geojson file is 4GB. 

## pyrosm

I couldn't install pyrosm on windows without the C++ build tools. 

If you don't want to compile pyrosm you can use the osgeo4w installer to 
install a complete GIS stack which optionally includes the osmium-tool.

Setup python:
```sh
pip install geopandas
pip install pyrosm
```

## osmium-tool

To filter out just the power layer:
```
osmium tags-filter texas-251117.osm.pbf w/power n/power r/power -o texas-power.osm.pbf
```

Then open the `.osm.pbf` file in qgis and explore the data. QGIS let's you export 
the data to KML.

Note that just the line layer is 90MB. KML probably isn't the best format. 

## Convert GeoJSON to X

The 4 GB geojson is painful for the texas data. Let's convert it to something sane.
GeoPackage is probably the best choice.

It takes geopandas 5-10 minutes to read in the 4GB json file.

I couldn't get the geopandas -> X conversion working.

## MS Visual C++ build tools

To install the MS Visual C++ build tools:
- Visual Studio Community
- Choose feature "MSVC Build tools x63/x86 latest"

It's 5 GB which seems excessive. 
