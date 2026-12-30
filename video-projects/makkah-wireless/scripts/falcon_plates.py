"""Background plates from the client's two Homs photos (real pixels first, a little Real-ESRGAN for the edges), night grade, taller sky; and the moon."""
import cv2, numpy as np
D = 'media/falcon/'; rs = np.random.RandomState(4); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def base(src, up, k, w):
    o = cv2.imread(src).astype('f4') / 255; u = cv2.imread(up).astype('f4') / 255; H, W = int(o.shape[0] * k), int(o.shape[1] * k); a = cv2.resize(o, (W, H), interpolation=cv2.INTER_CUBIC); a = a + .35 * (a - G(a, 1.6)); b = cv2.resize(u, (W, H), interpolation=cv2.INTER_AREA); return a, b, w
def stars(h, w, n, top): # faint, only in the high sky
    s = np.zeros((h, w), 'f4')
    for _ in range(n): y = int(rs.rand() ** 1.3 * top); x = rs.randint(2, w - 2); s[y, x] = rs.rand() ** 3
    return np.clip(G(s, 1.1) * 7, 0, 1)[..., None] * np.array([1, .93, .86], 'f4')
def save(n, a): cv2.imwrite(D + n, (np.clip(a, 0, 1) * 255).round().astype('u1'), [1, 95])
# ---- clock square: 1080 -> 2430 px, plus 1500 px of sky above
K = 2.25; a, b, _ = base('media/homs/clock.jpg', D + 'clock_x4.jpg', K, 0); H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype('f4') / K
w = np.full((H, W), .42, 'f4'); w[(xx > 455) & (xx < 596) & (yy > 350) & (yy < 480)] = .12; w[(xx < 200) & (yy > 300)] = .2; w = G(w, 9)[..., None]; p = a * (1 - w) + b * w; m = G((((xx > 318) & (xx < 366) & (yy > 325) & (yy < 606)) * 1.).astype('f4'), 14)[..., None]; q = G(p, 22); p = p + m * ((p - q) * .9 + (p - p.mean(2, keepdims=True)) * .35 * (p > q)) # local clarity on the real telecom tower
sky = G(p, 40); T = 1500; up = np.zeros((T, W, 3), 'f4'); r = sky[60:61] * .55 + sky[60:61].mean(1, keepdims=True) * .45; t = np.linspace(1, 0, T)[:, None, None]; up[:] = r * (1 - ss(0, 1, t) * .72)
f = ss(0, 260, np.arange(H, dtype='f4'))[:, None, None]; p = r * (1 - f) + p * f; full = np.vstack([up, p]); full += stars(T + H, W, 900, T + 500) * .6; full += rs.randn(*full.shape[:2], 1).astype('f4') * .006
full = np.clip(full, 0, 1); lum = 0; g = full ** 1.25; g *= np.array([1.02, .93, .92], 'f4'); road = ss(T + 830 * K, T + 1080 * K, np.arange(T + H, dtype='f4'))[:, None, None]; g *= 1 - .75 * road
save('clock_plate.jpg', g); print('clock', g.shape)
P = np.array([(465, 384), (480, 366), (519, 357), (558, 363), (587, 384), (587, 461), (571, 470), (571, 706), (584, 724), (584, 808), (477, 808), (477, 724), (486, 706), (486, 470), (465, 461)], 'f4') * K; m = np.zeros((T + H, W), 'u1'); cv2.fillPoly(m, [(P + [0, T]).round().astype('i4')], 255, cv2.LINE_AA); m = G(m.astype('f4'), 1.2)
x0, x1, y0, y1 = int(440 * K), int(612 * K), int(T + 330 * K), int(T + 830 * K); cv2.imwrite(D + 'clock_front.png', np.dstack([np.clip(g, 0, 1) * 255, m])[y0:y1, x0:x1].round().astype('u1')); print('front', x0, y0, x1 - x0, y1 - y0)
# ---- Khalid ibn al-Walid mosque: 1056x672 -> x2.6, sky lifted to navy, more sky above and dark ground below
K = 2.6; a, b, _ = base('media/homs/khalid.webp', D + 'khalid_x4.jpg', K, 0); p = a * .55 + b * .45; p = p[:int(670 * K), 8:]; w0 = 8; H, W = p.shape[:2]; T = 1100; B = 500; top = np.zeros((T, W, 3), 'f4'); bot = np.repeat(G(p, 30)[-1:] * .35, B, 0) * np.linspace(1, 0, B)[:, None, None]
e = ss(0, 120, np.arange(H, dtype='f4'))[::-1][:, None, None]; p = np.vstack([top, p, bot]); q = np.linspace(0, 1, len(p))[:, None, None]; nav = np.array([.20, .085, .035], 'f4') * (.35 + 1.0 * ss(0, .62, q)) * (1 - ss(.80, .95, q)); d = (1 - ss(.015, .11, G(p.max(2), 1.6))[..., None]) * (1 - ss(T + 400 * K, T + 520 * K, np.arange(len(p), dtype='f4')))[:, None, None]; yy, xx = np.mgrid[0:len(p), 0:W].astype('f4'); xx = xx / K + 8 / K; yy = (yy - T) / K
for cx, cy, rx, ry in ((702, 354, 88, 61), (597, 288, 119, 80), (505, 388, 112, 76), (312, 412, 68, 62)): d *= 1 - (np.clip((1 - np.hypot((xx - cx) / rx, (yy - cy) / ry)) * 45, 0, 1) * (yy < cy))[..., None] # the domes stay solid
p = p + nav * d * (1 - .5 * p); p += stars(len(p), W, 500, T + 300) * .5 * d; p += rs.randn(len(p), W, 1).astype('f4') * .006; p = np.clip(p, 0, 1) ** 1.08
save('khalid_plate.jpg', p); print('khalid', p.shape, 'photo top', T)
# ---- moon: real photo, centred square, lifted so the logo sits on a pale disc
import glob; i = cv2.imread(glob.glob(D + 'stock/688256546*')[0]).astype('f4') / 255; l = i.min(2); ys, xs = np.where(G(l, 2) < .9); cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; R = (xs.max() - xs.min() + ys.max() - ys.min()) / 4; print('moon', cx, cy, R, i.shape)
M = np.float32([[1000 / R, 0, 1024 - cx * 1000 / R], [0, 1000 / R, 1024 - cy * 1000 / R]]); i = cv2.warpAffine(i, M, (2048, 2048), flags=cv2.INTER_CUBIC); yy, xx = np.mgrid[0:2048, 0:2048]; q = np.hypot(xx - 1024, yy - 1024); A = np.clip((985 - q) / 3 + .5, 0, 1); l = np.clip(i.mean(2), 0, 1)
l = (.62 + .42 * ss(.12, .78, l)) * (1 - .22 * np.clip(q / 985, 0, 1) ** 6); cv2.imwrite(D + 'moon.png', np.clip(np.dstack([l * 235, l * 247, l * 253, A * 255]), 0, 255).round().astype('u1'))
