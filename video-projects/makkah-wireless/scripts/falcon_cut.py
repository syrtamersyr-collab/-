"""Real falcon photos -> clean RGBA cut-outs. BiRefNet matte + guided-filter edge + background colour removed from the fringe."""
import cv2, numpy as np, onnxruntime as ort, sys, os
S = sys.argv[1]; D = 'media/falcon/'; so = ort.SessionOptions(); so.intra_op_num_threads = 3; so.enable_cpu_mem_arena = False; so.enable_mem_pattern = False; R = ort.InferenceSession(S + '/bn/biref.onnx', so, providers=['CPUExecutionProvider'])
def matte(bgr):
    x = cv2.resize(bgr, (1024, 1024), interpolation=cv2.INTER_AREA)[..., ::-1].astype('f4') / 255; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).transpose(2, 0, 1)[None].astype('f4')
    y = R.run(None, {R.get_inputs()[0].name: x})[-1][0, 0]; y = 1 / (1 + np.exp(-y)); return cv2.resize(y, bgr.shape[1::-1], interpolation=cv2.INTER_CUBIC).clip(0, 1).astype('f4')
def guided(I, p, r, e):
    b = lambda z: cv2.boxFilter(z, -1, (r, r)); mI, mp = b(I), b(p); a = (b(I * p) - mI * mp) / (b(I * I) - mI * mI + e); c = mp - a * mI; return b(a) * I + b(c)
def cut(name, src, box=None, W=1800, r=13):
    im = cv2.imread(src); 
    if box: x0, y0, x1, y1 = box; im = im[y0:y1, x0:x1]
    s = W / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); f = im.astype('f4') / 255
    a = matte(im); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); a = guided(g, a, r, 1e-4).clip(0, 1); a = np.clip((a - .12) / .76, 0, 1)
    w = (a < .02).astype('f4'); w = cv2.erode(w, np.ones((7, 7))); k = (0, 0); B = cv2.GaussianBlur(f * w[..., None], k, 25) / (cv2.GaussianBlur(w, k, 25)[..., None] + 1e-4)
    F = np.where(a[..., None] > .05, (f - (1 - a[..., None]) * B) / np.maximum(a[..., None], .05), f).clip(0, 1); o = np.dstack([F, a]); ys, xs = np.where(a > .05); m = 12
    o = o[max(ys.min() - m, 0):ys.max() + m, max(xs.min() - m, 0):xs.max() + m]; cv2.imwrite(D + name + '.png', (o * 255).round().astype('u1')); print(name, o.shape)
P = D + 'stock/'
J = dict(glide=(P + '421704651.jpeg',), dive=(P + '628719782.jpeg',), stoop=(P + '438687195.jpeg', (1100, 0, 3100, 1750)), land=(P + '327679474.jpeg', (200, 300, 5700, 3600), 2200))
for n in sys.argv[2:]: cut(n, *J[n])
