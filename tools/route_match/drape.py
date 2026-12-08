"""Drape NAIP imagery (from fetch_naip.py) onto a persp.py render, using the render's saved hit map.
usage: python tools/route_match/drape.py <render.png> <wall_id>     ->  <render>_draped.png"""
import sys, json, numpy as np
from PIL import Image
png, wid = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = json.load(open(f"data/naip/{wid}.json"))["bbox"]
M = np.asarray(Image.open(f"data/naip/{wid}.jpg").convert("RGB")).astype(np.float32) / 255; H, W = M.shape[:2]
hit = np.load(png.replace(".png", "_hit.npy")); base = np.asarray(Image.open(png).convert("RGB")).astype(np.float32) / 255
ok = hit[..., 0] > 0; X, Y = hit[..., 0][ok], hit[..., 1][ok]
px = (X - x0) / (x1 - x0) * W; py = (y1 - Y) / (y1 - y0) * H
inb = (px >= 0) & (py >= 0) & (px < W) & (py < H)
col = base[ok].copy(); shade = base[ok].mean(1, keepdims=True)
col[inb] = np.clip(M[py[inb].astype(int), px[inb].astype(int)] * (0.5 + 0.8 * shade[inb]), 0, 1)
out = base.copy(); out[ok] = col
src = np.asarray(Image.open(png).convert("RGB")); tick = (src[..., 0] > 240) & (src[..., 1] > 240) & (src[..., 2] < 40)
o = (out * 255).astype(np.uint8); o[tick] = [255, 255, 0]
Image.fromarray(o).save(png.replace(".png", "_draped.png")); print("saved", png.replace(".png", "_draped.png"))
