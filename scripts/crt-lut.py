# tablica koloru (LUT 32×32×32, pasek 1024×32: 32 kafelki po niebieskim, w kafelku x = czerwony, y = zielony) dla filtra kineskopu (src/engine/crt.js).
# Liczona od zera (bez cudzych tablic): sygnał wideo (barwy podstawowe sRGB/Rec.709, biel D65) wyświetlany przez luminofory kineskopu Trinitron
# z bielą D93 (lekko niebieska, jak w telewizorach Sony), obraz przeliczony z powrotem do sRGB ekranu. W świetle liniowym (gamma 2,4), kolory spoza
# zakresu przycięte. Uruchomienie: python3 scripts/crt-lut.py  →  public/krzyk/crt-lut.png
import numpy as np
from PIL import Image
from pathlib import Path

def rgb2xyz(prim, white):
    xy = np.array(prim); XYZ = np.stack([xy[:, 0] / xy[:, 1], np.ones(3), (1 - xy[:, 0] - xy[:, 1]) / xy[:, 1]])   # kolumny = barwy podstawowe
    wx, wy = white; W = np.array([wx / wy, 1, (1 - wx - wy) / wy])
    return XYZ * np.linalg.solve(XYZ, W)

SRGB = rgb2xyz([(.64, .33), (.30, .60), (.15, .06)], (.3127, .3290))
TRIN = rgb2xyz([(.621, .340), (.281, .606), (.152, .067)], (.2831, .2971))   # luminofory Trinitron, biel D93
M = np.linalg.inv(SRGB) @ TRIN

N = 32
v = np.arange(N) / (N - 1)
r, g, b = np.meshgrid(v, v, v, indexing='xy')          # r po x, g po y, b po kafelkach
lin = np.stack([r, g, b], -1) ** 2.4
out = np.clip(lin @ M.T, 0, None)
out = out / max(1.0, (np.ones(3) @ M.T).max())         # biel nie wychodzi poza zakres (zachowany odcień D93)
out = np.clip(out, 0, 1) ** (1 / 2.4)
img = np.zeros((N, N * N, 3), np.uint8)
for k in range(N):                                     # kafelek k = niebieski k
    img[:, k * N:(k + 1) * N] = np.round(out[:, :, k] * 255)
Image.fromarray(img).save(Path(__file__).resolve().parent.parent / 'public/krzyk/crt-lut.png', optimize=True)
print('zapisano public/krzyk/crt-lut.png', M.round(3).tolist())
