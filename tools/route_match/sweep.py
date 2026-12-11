"""The lidar's occluding edges from one place, read once (2026-12-11), for farfit.py. pick.march fills a table of the
distance to the rock in every compass direction and at every height in a camera's frame; the edges are the jumps in it.
Import after pick (it uses pick's terrain and photo)."""
import numpy as np, pick as K
from numba import njit, prange
W, H = K.PW, K.PH

@njit(parallel=True)
def sweep(z, x0, y0, C, az0, daz, tanel, s0, T):
    """T[i, r]: distance from C to the rock seen in the compass direction az0 + i * daz at height tanel[r]; nan = sky."""
    for i in prange(T.shape[0]):
        az = az0 + i * daz; K.march(z, x0, y0, C, np.sin(az), np.cos(az), s0, tanel[0], tanel[-1], tanel, T[i])

@njit
def pano_edges(T, C, az0, daz, tanel, jump, P):
    """World points on the nearer side of each jump in distance between neighbours in the table: more than `jump` metres
    (and that share of 500 m of distance), the nearer side beyond 150 m, the far side not sky (farfit's rule). Returns how
    many; fills P as far as it reaches (call once with an empty P to count)."""
    na, ne = T.shape; n = 0
    for i in range(na):
        for r in range(ne):
            t0 = T[i, r]; a0 = t0 if t0 == t0 else 9e4
            for k in range(2):
                i1 = i + 1 if k == 0 else i; r1 = r if k == 0 else r + 1
                if i1 >= na or r1 >= ne: continue
                t1 = T[i1, r1]; a1 = t1 if t1 == t1 else 9e4; near = min(a0, a1); far = max(a0, a1)
                if far - near > max(jump, jump / 500 * near) and near > 150 and far < 8e4:
                    if n < len(P):
                        ii = i if a0 < a1 else i1; rq = r if a0 < a1 else r1; s = near / np.sqrt(1 + tanel[rq] ** 2); az = az0 + ii * daz
                        P[n, 0] = C[0] + np.sin(az) * s; P[n, 1] = C[1] + np.cos(az) * s; P[n, 2] = C[2] + s * tanel[rq]
                    n += 1
    return n

@njit
def edge_mean(P, C, f, rt, up, fl, cx, cy, asp, D):
    """Mean of D (a picture of distances to the photo's nearest edge; nan = not counted) at the points P as the camera
    sees them; 25 if fewer than 200 are in the frame. farfit's edge score in one call."""
    H, W = D.shape; s = 0.0; n = 0
    for k in range(len(P)):
        vx = P[k, 0] - C[0]; vy = P[k, 1] - C[1]; vz = P[k, 2] - C[2]; zc = vx * f[0] + vy * f[1] + vz * f[2]
        if zc <= 1: continue
        x = (fl * (vx * rt[0] + vy * rt[1] + vz * rt[2]) / zc + cx + 0.5 * asp) * H; y = (0.5 + cy - fl * (vx * up[0] + vy * up[1] + vz * up[2]) / zc) * H
        if x > 1 and y > 1 and x < W - 2 and y < H - 2:
            d = D[int(y), int(x)]
            if d == d: s += d; n += 1
    return s / n if n > 200 else 25.0

def edges(p, jump, most=5000):
    """The occluding edges in camera p's frame as world points (n, 3), at most `most`, evenly thinned. The table has one
    cell per two photo pixels, as farfit's half-size picture had."""
    a0, a1, e0, e1 = K.frame_span(p); res = np.radians(p[5]) / (H // 2); daz = res / np.cos(np.clip(np.radians(p[3]), -1.2, 1.2)); C = K.basis(p)[0]
    tanel = np.tan(np.arange(max(e0 - 2 * res, -1.4), min(e1 + 2 * res, 1.4), res)); T = np.full((int((a1 - a0) / daz) + 5, len(tanel)), np.nan, np.float32); az0 = a0 - 2 * daz
    sweep(K.z, K.X0, K.Y0, C, az0, daz, tanel, max(5.0, K.NEAR * np.cos(np.radians(p[3]))), T)
    n = pano_edges(T, C, az0, daz, tanel, jump, np.zeros((0, 3))); P = np.zeros((n, 3)); pano_edges(T, C, az0, daz, tanel, jump, P)
    uv, zc = K.project(p, P); P = P[(zc > 1) & (uv[:, 0] > 1) & (uv[:, 1] > 1) & (uv[:, 0] < W - 2) & (uv[:, 1] < H - 2)]; return P[::max(1, len(P) // most)]
