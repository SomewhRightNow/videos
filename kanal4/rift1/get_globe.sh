#!/bin/bash
# globe data for globe.py bake(): NOAA NCEI relief + NASA Blue Marble (public domain) -> /dev/shm/rift/dem
D=/dev/shm/rift/dem; N="https://gis.ngdc.noaa.gov/arcgis/rest/services/DEM_mosaics/DEM_global_mosaic/ImageServer/exportImage?bboxSR=4326&imageSR=4326&format=tiff&pixelType=F32&interpolation=RSP_BilinearInterpolation&f=image"
G="https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&LAYERS=BlueMarble_NextGeneration&SRS=EPSG:4326&FORMAT=image/jpeg&STYLES="
g(){ [ -s "$D/$1" ] || curl -sS --retry 3 -m 170 -o "$D/$1" "$2"; }
g big1.tif "$N&bbox=-85,-15,35,45&size=4096,2048" & g big2.tif "$N&bbox=-85,-75,35,-15&size=4096,2048" & g glb.tif "$N&bbox=-180,-90,180,90&size=3600,1800" &
g big_bm.jpg "$G&BBOX=-85,-75,35,45&WIDTH=4096&HEIGHT=4096" & g glb_bm.jpg "$G&BBOX=-180,-90,180,90&WIDTH=7200&HEIGHT=3600" & g ri.tif "$N&bbox=-77,37,-65,46&size=2400,1800" & g ri_bm.jpg "$G&BBOX=-77,37,-65,46&WIDTH=2400&HEIGHT=1800" &
wait; ls -la $D
