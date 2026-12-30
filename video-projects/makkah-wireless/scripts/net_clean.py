"""Remove shirt lettering, badges and ad-board marks from the football key image (media/hf3/net_key.png -> net_clean.png)."""
import cv2, numpy as np
im = cv2.imread('media/hf3/net_key.png'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); M = np.zeros(g.shape, np.uint8)
def dark(x0, x1, y0, y1, th, d):
    r = np.zeros_like(M); r[y0:y1, x0:x1] = (g[y0:y1, x0:x1] < th) * 255; M[:] |= cv2.dilate(r, np.ones((d, d), np.uint8))
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
def field(ok, sig=11): # smooth colour of the shirt around a mark, from clean shirt pixels only
    w = ok.astype(np.float32); W = cv2.GaussianBlur(w, (0, 0), sig) + 1e-4; return np.dstack([cv2.GaussianBlur(im[..., c].astype(np.float32) * w, (0, 0), sig) / W for c in range(3)])
def fill(ok, sig=11, soft=1.0): # keep the net threads, which are brighter and greyer than cloth
    global out; m = M.copy(); M[:] = 0; bad = cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0; F = field(ok & ~bad, sig) + np.random.default_rng(3).normal(0, 2.2, g.shape)[..., None]; k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), soft)[..., None]; out = (out * (1 - k) + np.clip(F, 0, 255) * k).astype(np.uint8)
out = im.copy(); O = (hsv[..., 0] < 13) & (hsv[..., 1] > 185) & (hsv[..., 2] > 120); thread = cv2.dilate(((hsv[..., 1] < 150) & (hsv[..., 2] > 105)).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
dark(738, 822, 1368, 1450, 95, 7); M[thread & (np.indices(g.shape)[1] < 860)] = 0; fill(O, 12)
dark(744, 760, 1426, 1446, 120, 5); dark(783, 797, 1376, 1426, 100, 5); fill(O, 9)
r = np.zeros_like(M); q = np.array([(808, 1353), (824, 1349), (846, 1366), (856, 1372), (853, 1384), (826, 1378), (806, 1366)]); cv2.fillPoly(r, [q], 255); M[(r > 0) & ~thread] = 255; fill(O, 9)
cv2.fillPoly(M, [np.array([(932, 1386), (952, 1390), (975, 1400), (977, 1412), (955, 1412), (930, 1401)])], 255); fill(O, 9)
Wt = (hsv[..., 1] < 45) & (g > 175); dark(404, 466, 1446, 1476, 198, 5); dark(404, 430, 1426, 1441, 200, 5); dark(446, 466, 1428, 1449, 205, 5); fill(Wt, 7)
# ad boards: smear horizontally so no mark survives, keep net threads, legs, player and posts on top
y0, y1 = 1594, 1640; band = out[y0:y1].copy(); sm = cv2.GaussianBlur(cv2.blur(band, (91, 3)), (0, 0), 2)
h = hsv[y0:y1]; fg = ((h[..., 0] < 14) & (h[..., 1] > 170) & (h[..., 2] > 110)).astype(np.uint8); L = g[y0:y1].astype(int); th = (L - cv2.blur(g, (31, 1))[y0:y1].astype(int) > 14).astype(np.uint8)
th[:, 200:760] = 1; keep = cv2.dilate(cv2.morphologyEx(th, cv2.MORPH_OPEN, np.ones((23, 1), np.uint8)), np.ones((3, 3), np.uint8)); keep[:, 940:1100] = 1; keep[:, 200:760] = 1; keep[:, 1320:1385] = 1
for a, b in ((110, 180), (20, 90), (890, 940), (1150, 1225), (1395, 1536)): keep[:, a:b] = keep[:, a:b] * 0 + (cv2.morphologyEx(th[:, a:b], cv2.MORPH_OPEN, np.ones((17, 1), np.uint8)))
k = cv2.GaussianBlur((1 - keep).astype(np.float32), (0, 0), 1.2)[..., None]; e = np.clip(np.minimum(np.arange(y1 - y0), np.arange(y1 - y0)[::-1]) / 6, 0, 1)[:, None, None]
out[y0:y1] = (band * (1 - k * e) + sm * k * e).astype(np.uint8); cv2.imwrite('media/hf3/net_clean.png', out)
def thread_(a, b, w=5): # put back net threads lost under the marks
    global out; m = np.zeros(g.shape, np.uint8); cv2.line(m, a, b, 255, w, cv2.LINE_AA); k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .8)[..., None] * .92; c = np.array([150, 160, 168.]) + np.random.default_rng(5).normal(0, 9, g.shape)[..., None]; out = (out * (1 - k) + np.clip(c, 0, 255) * k).astype(np.uint8)
thread_((787, 1362), (788, 1432)); thread_((961, 1358), (964, 1418)); cv2.imwrite('media/hf3/net_clean.png', out)
