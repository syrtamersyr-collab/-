"""Client's two Homs photos -> x4 Real-ESRGAN (tiled) -> media/falcon/{clock,khalid}_x4.jpg"""
import sys, torch, cv2, numpy as np; from spandrel import ModelLoader
S = sys.argv[1]; m = ModelLoader().load_from_file(S + '/esr/gv3.pth').eval(); torch.set_num_threads(2)
for n, f in (('khalid', 'khalid.webp'), ('clock', 'clock.jpg')):
    i = cv2.imread('media/homs/' + f); h, w = i.shape[:2]; o = np.zeros((h * 4, w * 4, 3), 'u1'); T, P = 270, 16; j = cv2.copyMakeBorder(i, P, P, P, P, cv2.BORDER_REFLECT)
    for y in range(0, h, T):
        for x in range(0, w, T):
            hh, ww = min(T, h - y), min(T, w - x); q = torch.from_numpy(j[y:y + hh + 2 * P, x:x + ww + 2 * P, ::-1].copy()).float().div(255).permute(2, 0, 1)[None]
            with torch.inference_mode(): r = m(q)[0].clamp(0, 1).permute(1, 2, 0).mul(255).round().byte().numpy()[..., ::-1]
            o[y * 4:(y + hh) * 4, x * 4:(x + ww) * 4] = r[P * 4:(P + hh) * 4, P * 4:(P + ww) * 4]
    cv2.imwrite(f'media/falcon/{n}_x4.jpg', o, [1, 94]); print(n, o.shape, flush=True)
