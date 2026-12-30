"""Generated clips -> film frames. stages: clean (default python) | up (torch venv, Real-ESRGAN general x4 -> 1080 wide) | time (RIFE, exact source time per film frame)
usage: footage.py <stage> <work_dir> [clip...]"""
import sys, pathlib, numpy as np
W, H = 1080, 1920; stage, S = sys.argv[1], pathlib.Path(sys.argv[2]); clips = sys.argv[3:] or ['net', 'maze', 'museum']; OUT = pathlib.Path('media/hf3/seq')
def pch(K, t): # monotone cubic through (film s, source frame)
    x, y = map(np.array, zip(*K)); h = np.diff(x); d = np.diff(y) / h; m = np.r_[d[0], [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(d[:-1], d[1:])], d[-1]]; i = int(np.clip(np.searchsorted(x, t) - 1, 0, len(h) - 1)); u = np.clip((t - x[i]) / h[i], 0, 1); return float((2 * u**3 - 3 * u**2 + 1) * y[i] + (u**3 - 2 * u**2 + u) * h[i] * m[i] + (-2 * u**3 + 3 * u**2) * y[i + 1] + (u**3 - u**2) * h[i] * m[i + 1])
# clip -> list of (first film frame, last, keys)
MAP = {'net': [(0, 66, [(0, 0), (2.2, 4)]), (435, 507, [(14.5, 4), (15.5, 15), (16.9, 40)]), (507, 561, [(16.9, 82), (18.7, 96)])],
       'maze': [(0, 301, [(0, 0), (2.4, 6), (5.6, 42), (8.6, 84), (10, 96)])], 'museum': [(345, 526, [(11.5, 0), (13, 14), (16, 76), (17.5, 96)])]}
if stage == 'clean':
    import cv2
    for c in clips:
        o = S / f'{c}_c'; o.mkdir(exist_ok=True)
        for p in sorted((S / c).glob('*.png')):
            im = cv2.imread(str(p)); f = int(p.stem) - 1
            if c == 'net' and f <= 42: # sleeve badge the model invented
                k = np.array([(0, 304, 441), (5, 308, 444), (12, 314, 449), (17, 319, 453), (23, 328, 462), (28, 335, 474), (31, 338, 484), (40, 350, 515), (42, 351, 521)]); cx, cy = np.interp(f, k[:, 0], k[:, 1]), np.interp(f, k[:, 0], k[:, 2]); h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); O = (h[..., 0] < 14) & (h[..., 1] > 150) & (h[..., 2] > 90); yy, xx = np.indices(O.shape); r = np.hypot(xx - cx, yy - cy); ring = (r > 9) & (r < 14); R_ = 11 if f < 18 else 13
                if O[ring].mean() > .38:
                    m = cv2.dilate(((r < R_) & ~O).astype(np.uint8), np.ones((3, 3), np.uint8)) * (r < R_ + 1); w = (O & (m == 0)).astype(np.float32); D = cv2.GaussianBlur(w, (0, 0), 4) + 1e-4; F = np.dstack([cv2.GaussianBlur(im[..., i].astype(np.float32) * w, (0, 0), 4) / D for i in range(3)])
                    O2 = cv2.morphologyEx(O.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); top = np.zeros_like(O2); th0 = np.interp(f, [0, 5, 12, 20, 23, 28, 31, 40], [14, 14, 16, 26, 29, 36, 42, 58])
                    for dt in ((0,) if f < 18 else (-7, 0, 7)):
                        th = np.radians(th0 + dt); n = 11 if f < 18 else 15; ker = np.zeros((33, 33), np.uint8); d_ = np.array([np.cos(th), np.sin(th)]) * n; cv2.line(ker, tuple(int(v) for v in np.round(16 - d_)), tuple(int(v) for v in np.round(16 + d_)), 1, 1); top |= cv2.morphologyEx(O2, cv2.MORPH_CLOSE, ker)
                    if f >= 18: # later frames: everything that is not cloth on the arm side of the sleeve edge A-B
                        E = np.array([(17, 316, 449.5, 329, 457), (23, 322.5, 455, 338, 466), (28, 333, 467.5, 342, 480), (31, 337, 475.5, 347, 490.5), (40, 349, 507, 359, 523), (42, 350, 513, 360, 529)]); ax, ay, bx, by = (np.interp(f, E[:, 0], E[:, q]) for q in (1, 2, 3, 4)); L = np.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L; al = (xx - ax) * ux + (yy - ay) * uy; dn = -(xx - ax) * uy + (yy - ay) * ux; reg = (al > -3) & (al < L + 3) & (dn > -.6) & (dn < 12); m = cv2.dilate((reg & ~O).astype(np.uint8), np.ones((3, 3), np.uint8)) * reg.astype(np.uint8); w = (O & (m == 0) & (dn > -1)).astype(np.float32); D = cv2.GaussianBlur(w, (0, 0), 3.5) + 1e-4; F = np.dstack([cv2.GaussianBlur(im[..., i].astype(np.float32) * w, (0, 0), 3.5) / D for i in range(3)]); top = np.ones_like(m)
                    a = cv2.GaussianBlur((m * top).astype(np.float32), (0, 0), .7)[..., None]; im = (im * (1 - a) + F * a).astype(np.uint8)
            cv2.imwrite(str(o / p.name), im)
if stage == 'up':
    import torch, cv2, time; from spandrel import ModelLoader
    m = ModelLoader().load_from_file(str(S.parent / 'esr/gv3.pth')).eval(); torch.set_num_threads(4)
    for c in clips:
        need = set(); [need.update((int(np.floor(pch(K, i / 30))), min(96, int(np.floor(pch(K, i / 30))) + 1))) for a, b, K in MAP[c] for i in range(a, b)]; o = S / f'{c}_u'; o.mkdir(exist_ok=True); t0 = time.time()
        for f in sorted(need):
            q = o / f'{f:03d}.png'
            if q.exists(): continue
            i = cv2.imread(str(S / f'{c}_c/{f + 1:03d}.png')); x = torch.from_numpy(i[..., ::-1].copy()).float().div(255).permute(2, 0, 1)[None]
            with torch.inference_mode(): y = m(x)[0].clamp(0, 1).permute(1, 2, 0).mul(255).byte().numpy()[..., ::-1]
            h2 = H; w2 = round(i.shape[1] * H / i.shape[0]); big = cv2.resize(y, (w2, h2), interpolation=cv2.INTER_AREA); cv2.imwrite(str(q), big[:, (w2 - W) // 2:(w2 - W) // 2 + W])
            if c == 'net' and f >= 82: cv2.imwrite(str(o / f'full_{f:03d}.png'), y)
        print(c, len(need), 'frames', round(time.time() - t0), 's', flush=True)
if stage == 'time':
    import cv2, onnxruntime as ort, time; so = ort.SessionOptions(); so.intra_op_num_threads = 4; R = ort.InferenceSession(str(S.parent / 'rife/r49.onnx'), so, providers=['CPUExecutionProvider']); N = [i.name for i in R.get_inputs()]
    def mid(a, b, u):
        f = lambda z: np.pad(z[..., ::-1].astype(np.float32) / 255, ((0, -z.shape[0] % 64), (0, -z.shape[1] % 64), (0, 0)), 'edge').transpose(2, 0, 1)[None]
        y = R.run(None, dict(zip(N, (f(a), f(b), np.array([u], np.float32).reshape([1] * len(R.get_inputs()[2].shape))))))[0][0].transpose(1, 2, 0)[:a.shape[0], :a.shape[1], ::-1]; return (np.clip(y, 0, 1) * 255).astype(np.uint8)
    for c in clips:
        o = OUT / c; o.mkdir(parents=True, exist_ok=True); t0 = time.time(); n = 0
        for a, b, K in MAP[c]:
            for i in range(a, b):
                q = o / f'f_{i:04d}.jpg'
                if q.exists(): continue
                s = min(96, pch(K, i / 30)); k = int(np.floor(s)); u = s - k; g = lambda j: cv2.imread(str(S / f'{c}_u/{j:03d}.png')); x = g(k) if u < .02 else g(k + 1) if u > .98 else mid(g(k), g(k + 1), u); cv2.imwrite(str(q), x, [1, 95]); n += 1
        print(c, n, 'film frames', round(time.time() - t0), 's', flush=True)
if stage == 'shirt': # after time: take the invented sponsor and crest marks off the scorer's shirt (net 507-560)
    import cv2
    for i in range(507, 561):
        p = f'media/hf3/seq/net/f_{i:04d}.jpg'; im = cv2.imread(p); x0, x1, y0, y1 = 298, 350, 975, 1018; r = im[y0 - 20:y1 + 20, x0 - 20:x1 + 20]; L = cv2.cvtColor(r, cv2.COLOR_BGR2GRAY); base = cv2.morphologyEx(L, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); m = ((base.astype(int) - L) > 7).astype(np.uint8); k = np.zeros_like(m); k[20:-20, 20:-20] = 1; m = cv2.dilate(m * k, np.ones((5, 5), np.uint8)); f = cv2.inpaint(r, m, 5, cv2.INPAINT_TELEA); s = cv2.GaussianBlur(f, (0, 0), 3); a = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.5)[..., None]; g = np.random.default_rng(i).normal(0, 1.2, r.shape[:2])[..., None]; im[y0 - 20:y1 + 20, x0 - 20:x1 + 20] = np.clip(r * (1 - a) + (s + g) * a, 0, 255).astype(np.uint8); cv2.imwrite(p, im, [cv2.IMWRITE_JPEG_QUALITY, 96])
