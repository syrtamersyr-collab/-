"""4K perched falcon -> RGBA webp frames (1500 px crop), night-graded. usage: falcon_perch.py <S> from to step(threads)"""
import cv2, numpy as np, onnxruntime as ort, sys, os
S, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); so = ort.SessionOptions(); so.intra_op_num_threads = 4; so.enable_cpu_mem_arena = False; so.enable_mem_pattern = False; R = ort.InferenceSession(S + '/bn/lite.onnx', so, providers=['CPUExecutionProvider']); N = R.get_inputs()[0].name
X, Y, D = 1880, 360, 1800
def guided(I, p, r, e):
    b = lambda z: cv2.boxFilter(z, -1, (r, r)); mI, mp = b(I), b(p); a = (b(I * p) - mI * mp) / (b(I * I) - mI * mI + e); c = mp - a * mI; return b(a) * I + b(c)
def net(f):
    x = cv2.resize(f, (1024, 1024), interpolation=cv2.INTER_AREA)[..., ::-1].astype('f4') / 255; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype('f4'); return (1 / (1 + np.exp(-R.run(None, {N: x})[-1][0, 0]))).astype('f4')
def flow(a, b): g = lambda z: cv2.cvtColor(cv2.resize(z, (512, 512), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY); return cv2.resize(cv2.calcOpticalFlowFarneback(g(a), g(b), None, .5, 4, 21, 3, 7, 1.5, 0), (1024, 1024)) * 2
gx, gy = np.meshgrid(np.arange(1024, dtype='f4'), np.arange(1024, dtype='f4'))
# the network runs on every 4th frame; the frames between take both neighbours' mattes along the optical flow, then snap to the real edge
c = cv2.VideoCapture('media/falcon/stock/312063898.mov'); c.set(cv2.CAP_PROP_POS_FRAMES, a); import time; t = time.time(); L = None
def out(k, f, m):
    f = cv2.resize(f, (1500, 1500), interpolation=cv2.INTER_AREA).astype('f4') / 255; m = cv2.resize(m, (1500, 1500), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    A = guided(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), m, 11, 1e-4).clip(0, 1); A = np.clip((A - .1) / .8, 0, 1); w = cv2.erode((A < .02).astype('f4'), np.ones((7, 7))); B = cv2.GaussianBlur(f * w[..., None], (0, 0), 20) / (cv2.GaussianBlur(w, (0, 0), 20)[..., None] + 1e-4)
    F = np.where(A[..., None] > .05, (f - (1 - A[..., None]) * B) / np.maximum(A[..., None], .05), f).clip(0, 1)
    cv2.imwrite(f'media/falcon/perch/f_{k:04d}.webp', (np.dstack([F, A]) * 255).round().astype('u1'), [cv2.IMWRITE_WEBP_QUALITY, 93])
buf = []; STEP = int(sys.argv[4]) if len(sys.argv) > 4 else 4 # 1 = network on every frame, for the fast head turns
for k in range(a, b):
    ok, f = c.read()
    if not ok: break
    f = f[Y:Y + D, X:X + D].copy(); buf.append((k, f))
    if (k - a) % STEP == 0 or k == b - 1:
        m = net(f); out(k, f, m)
        if L:
            k0, f0, m0 = L
            for q, h in buf[:-1]:
                u = (q - k0) / (k - k0); w = [cv2.remap(mm, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_LINEAR) for mm, fl in ((m0, flow(h, f0)), (m, flow(h, f)))]; out(q, h, w[0] * (1 - u) + w[1] * u)
        L = (k, f, m); buf = []; print(k, round(time.time() - t, 1), flush=True)
