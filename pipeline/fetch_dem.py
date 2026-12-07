"""Download only the needed windows of USGS 3DEP elevation and resample to a local UTM 11N grid.

  python pipeline/fetch_dem.py LAT LON [LOCAL_HALF_M] [LOCAL_OUT] [FAR_OUT]

  LOCAL_OUT : 1 m bare-earth lidar DEM, a square of 2*LOCAL_HALF_M metres around LAT/LON (default 1300 m)
  FAR_OUT   : 1/3 arc-second (~10 m) DEM resampled to 30 m, 46 km square (distant skyline)

Tiles are found with the USGS TNM Access API and read over HTTP as cloud-optimized GeoTIFFs (GDAL /vsicurl/),
so only the needed bytes are downloaded. Newest lidar project wins where several overlap.
Needs network access to tnmaccess.nationalmap.gov and prd-tnm.s3.amazonaws.com.
Behind a TLS-intercepting proxy, set CURL_CA_BUNDLE to its CA bundle.
"""
import sys, re, json, urllib.request, urllib.parse, numpy as np, rasterio
from rasterio.warp import reproject, Resampling
from rasterio.transform import from_origin
from pyproj import Transformer

LAT, LON = float(sys.argv[1]), float(sys.argv[2])
LOCAL_HALF = int(sys.argv[3]) if len(sys.argv) > 3 else 1300
LOCAL_OUT = sys.argv[4] if len(sys.argv) > 4 else "data/local.tif"
FAR_OUT = sys.argv[5] if len(sys.argv) > 5 else "data/far.tif"
FAR_HALF, FAR_RES, CRS = 23000, 30, "EPSG:26911"     # UTM 11N covers Red Rock; change CRS for other regions
x0, y0 = (round(v) for v in Transformer.from_crs("EPSG:4326", CRS, always_xy=True).transform(LON, LAT))

def tnm(dataset, half):
    to_ll = Transformer.from_crs(CRS, "EPSG:4326", always_xy=True)
    (w, s), (e, n) = to_ll.transform(x0 - half, y0 - half), to_ll.transform(x0 + half, y0 + half)
    q = urllib.parse.urlencode({"datasets": dataset, "bbox": f"{w},{s},{e},{n}", "max": 200, "outputFormat": "JSON"})
    items = json.load(urllib.request.urlopen(f"https://tnmaccess.nationalmap.gov/api/v1/products?{q}", timeout=60))["items"]
    def survey_year(i):   # project tags end in a letter + 2-digit year (NV_Southern_D23, ..._2016_A16)
        m = re.findall(r"_[A-Z](\d{2})(?=[._])", i["downloadURL"].split("/")[-1])
        return (int(m[-1]) if m else 0, i.get("publicationDate", ""))
    items.sort(key=survey_year, reverse=True)   # newest survey first
    return ["/vsicurl/" + i["downloadURL"] for i in items if i["downloadURL"].endswith(".tif")]

def build(srcs, half, res, out):
    n = int(2 * half / res); tr = from_origin(x0 - half, y0 + half, res, res)
    dst = np.full((n, n), np.nan, np.float32)
    for s in srcs:
        if np.isfinite(dst).all(): break
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif"):
            with rasterio.open(s) as src:
                tmp = np.full((n, n), np.nan, np.float32)
                reproject(rasterio.band(src, 1), tmp, dst_transform=tr, dst_crs=CRS, dst_nodata=np.nan, resampling=Resampling.bilinear)
        dst = np.where(np.isnan(dst), tmp, dst)
        print(s.split("/")[-1], "filled", round(float(np.isfinite(dst).mean()), 4), flush=True)
    with rasterio.open(out, "w", driver="GTiff", width=n, height=n, count=1, dtype="float32", crs=CRS,
                       transform=tr, nodata=np.nan, compress="deflate", tiled=True) as d:
        d.write(dst, 1)

build(tnm("Digital Elevation Model (DEM) 1 meter", LOCAL_HALF), LOCAL_HALF, 1, LOCAL_OUT)
build(tnm("National Elevation Dataset (NED) 1/3 arc-second", FAR_HALF), FAR_HALF, FAR_RES, FAR_OUT)
print("anchor utm", x0, y0)
