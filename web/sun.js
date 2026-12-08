// Sun position (NOAA solar calculator algorithm, ~0.01 deg) + Las Vegas local time helpers.
// Azimuth in degrees clockwise from true north, altitude in degrees incl. refraction.
const D2R = Math.PI / 180, R2D = 180 / Math.PI;

function sunPos(utcMs, lat, lon) {
  const jd = utcMs / 86400000 + 2440587.5;
  const T = (jd - 2451545) / 36525;
  const L0 = ((280.46646 + T * (36000.76983 + T * 0.0003032)) % 360 + 360) % 360;
  const M = 357.52911 + T * (35999.05029 - 0.0001537 * T);
  const e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T);
  const Mr = M * D2R;
  const C = Math.sin(Mr) * (1.914602 - T * (0.004817 + 0.000014 * T)) +
    Math.sin(2 * Mr) * (0.019993 - 0.000101 * T) + Math.sin(3 * Mr) * 0.000289;
  const omega = (125.04 - 1934.136 * T) * D2R;
  const lambda = (L0 + C - 0.00569 - 0.00478 * Math.sin(omega)) * D2R;
  const eps0 = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60;
  const eps = (eps0 + 0.00256 * Math.cos(omega)) * D2R;
  const decl = Math.asin(Math.sin(eps) * Math.sin(lambda));
  const y = Math.tan(eps / 2) ** 2, L0r = L0 * D2R;
  const eot = 4 * R2D * (y * Math.sin(2 * L0r) - 2 * e * Math.sin(Mr) +
    4 * e * y * Math.sin(Mr) * Math.cos(2 * L0r) - 0.5 * y * y * Math.sin(4 * L0r) -
    1.25 * e * e * Math.sin(2 * Mr));
  const dayMin = ((utcMs % 86400000) + 86400000) % 86400000 / 60000;
  const tst = dayMin + eot + 4 * lon;
  const ha = (tst / 4 - 180) * D2R, la = lat * D2R;
  const cz = Math.sin(la) * Math.sin(decl) + Math.cos(la) * Math.cos(decl) * Math.cos(ha);
  let alt = 90 - Math.acos(Math.max(-1, Math.min(1, cz))) * R2D;
  const az = (Math.atan2(Math.sin(ha), Math.cos(ha) * Math.sin(la) - Math.tan(decl) * Math.cos(la)) * R2D + 180 + 360) % 360;
  if (alt > -1) alt += 1.02 / Math.tan((alt + 10.3 / (alt + 5.11)) * D2R) / 60; // refraction
  return { az, alt };
}

// Clear-sky irradiance, W/m2: Ineichen-Perez as in pvlib (clearsky.ineichen, Kasten-Young air mass from apparent
// elevation, pressure from altitude, Spencer extraterrestrial radiation, solar constant 1366.1).
// tl12: monthly Linke turbidity (Jan..Dec), interpolated between mid-month days as pvlib does for non-leap years.
const TL_MID = [-15.5, 15.5, 45, 74.5, 105, 135.5, 166, 196.5, 227.5, 258, 288.5, 319, 349.5, 380.5];
function clearSky(utcMs, alt, elev, tl12) {
  if (alt <= 0) return { dni: 0, dhi: 0, ghi: 0 };
  const doy = Math.floor((utcMs - Date.UTC(new Date(utcMs).getUTCFullYear(), 0, 1)) / 86400000) + 1;
  let j = 0; while (doy > TL_MID[j + 1]) j++;
  const v = k => tl12[(k + 11) % 12];
  const tl = v(j) + (v(j + 1) - v(j)) * (doy - TL_MID[j]) / (TL_MID[j + 1] - TL_MID[j]);
  const B = 2 * Math.PI / 365 * (doy - 1);
  const E0 = 1366.1 * (1.00011 + 0.034221 * Math.cos(B) + 0.00128 * Math.sin(B) + 0.000719 * Math.cos(2 * B) + 0.000077 * Math.sin(2 * B));
  const cz = Math.sin(alt * D2R);
  const am = 1 / (cz + 0.50572 * (6.07995 + alt) ** -1.6364) * 100 * ((44331.514 - elev) / 11880.516) ** (1 / 0.1902632) / 101325;
  const fh1 = Math.exp(-elev / 8000), fh2 = Math.exp(-elev / 1250), cg1 = 5.09e-5 * elev + 0.868, cg2 = 3.92e-5 * elev + 0.0387;
  const ghi = cg1 * E0 * cz * Math.exp(-cg2 * am * (fh1 + fh2 * (tl - 1)));
  const bnci = E0 * Math.max(0, (0.664 + 0.163 / fh1) * Math.exp(-0.09 * am * (tl - 1)));
  const bnci2 = ghi * Math.min(Math.max((1 - (0.1 - 0.2 * Math.exp(-tl)) / (0.1 + 0.882 / fh1)) / cz, 0), 1e20);
  const dni = Math.min(bnci, bnci2);
  return { dni, dhi: ghi - dni * cz, ghi };
}

// US Pacific time: DST from 2nd Sunday of March 02:00 to 1st Sunday of November 02:00.
function nthSunday(y, m, n) { const d = new Date(Date.UTC(y, m, 1)).getUTCDay(); return 1 + ((7 - d) % 7) + 7 * (n - 1); }
function pacificOffsetH(y, m, d, minutes) { // m 0-based; returns UTC offset hours (-8 or -7)
  const start = Date.UTC(y, 2, nthSunday(y, 2, 2), 2), end = Date.UTC(y, 10, nthSunday(y, 10, 1), 1);
  const t = Date.UTC(y, m, d) + minutes * 60000;
  return t >= start && t < end ? -7 : -8;
}
function localToUtcMs(y, m, d, minutes) { return Date.UTC(y, m, d) + (minutes - pacificOffsetH(y, m, d, minutes) * 60) * 60000; }

if (typeof module !== 'undefined') module.exports = { sunPos, clearSky, localToUtcMs, pacificOffsetH };
