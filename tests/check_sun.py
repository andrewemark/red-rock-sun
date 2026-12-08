"""Check the browser sun code (web/sun.js) against pvlib: position < 0.05 deg, clear-sky irradiance < 1% of 1000 W/m2.
   python tests/check_sun.py"""
import subprocess, pandas as pd, pvlib
LAT, LON = 36.1242, -115.495
cases = [(2027, 1, 15, 9.5), (2027, 6, 21, 6.25), (2027, 6, 21, 18.5), (2027, 9, 22, 12), (2027, 11, 1, 7), (2027, 3, 14, 16)]
js = "const {sunPos,localToUtcMs}=require('./web/sun.js');" + "".join(
    f"{{const p=sunPos(localToUtcMs({y},{m-1},{d},{h*60}),{LAT},{LON});console.log(p.az,p.alt)}}" for y, m, d, h in cases)
out = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout.split("\n")
worst = 0
for (y, m, d, h), line in zip(cases, out):
    t = pd.Timestamp(y, m, d, int(h), int(round(h % 1 * 60)), tz="America/Los_Angeles")
    r = pvlib.solarposition.get_solarposition(pd.DatetimeIndex([t]), LAT, LON, altitude=1300).iloc[0]
    az, alt = map(float, line.split())
    worst = max(worst, abs(az - r.azimuth), abs(alt - r.apparent_elevation))
    print(t, f"pvlib {r.azimuth:8.3f} {r.apparent_elevation:7.3f}   js {az:8.3f} {alt:7.3f}")
print("max abs diff (deg):", round(worst, 3)); assert worst < 0.05

# clear-sky irradiance (Ineichen with monthly Linke turbidity), at the wall base elevation
ELEV = 1300
TL = pvlib.clearsky.lookup_linke_turbidity(pd.date_range("2027-01-01", periods=12, freq="MS"), LAT, LON, interp_turbidity=False).round(3).tolist()
cases2 = cases + [(2027, 12, 21, 8), (2027, 7, 4, 6), (2027, 4, 2, 17.5), (2027, 1, 2, 12)]
js = "const {sunPos,clearSky,localToUtcMs}=require('./web/sun.js');" + "".join(
    f"{{const u=localToUtcMs({y},{m-1},{d},{h*60}),p=sunPos(u,{LAT},{LON}),c=clearSky(u,p.alt,{ELEV},{TL});console.log(c.dni,c.dhi,c.ghi)}}"
    for y, m, d, h in cases2)
out = subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout.split("\n")
loc = pvlib.location.Location(LAT, LON, "America/Los_Angeles", altitude=ELEV)
worst = 0
for (y, m, d, h), line in zip(cases2, out):
    t = pd.DatetimeIndex([pd.Timestamp(y, m, d, int(h), int(round(h % 1 * 60)), tz="America/Los_Angeles")])
    r = loc.get_clearsky(t).iloc[0]; j = list(map(float, line.split()))
    worst = max(worst, *(abs(a - b) for a, b in zip(j, (r.dni, r.dhi, r.ghi))))
    print(t[0], f"pvlib dni {r.dni:6.1f} dhi {r.dhi:5.1f} ghi {r.ghi:6.1f}   js {j[0]:6.1f} {j[1]:5.1f} {j[2]:6.1f}")
print("max abs diff (W/m2):", round(worst, 2)); assert worst < 10
