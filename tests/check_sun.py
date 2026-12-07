"""Check the browser sun-position code (web/sun.js) against pvlib. Expect < 0.05 deg differences.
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
