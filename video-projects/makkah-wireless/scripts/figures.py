"""Sculpted people from signed distance fields (smooth-blended limbs) -> media/figures/<name>.bin
bin = uint32 nv, uint32 ni, float32 pos[nv*3], float32 nor[nv*3], uint8 part[nv] (padded to 4), uint32 idx[ni].  Metres, y up, the person faces +z.
parts: 0 skin, 1 top, 2 legs, 3 shoes, 4 hair/scarf, 5 prop"""
import numpy as np, sys, pathlib
from skimage.measure import marching_cubes
from concurrent.futures import ProcessPoolExecutor
V = lambda *a: np.array(a, float); un = lambda v: v / (np.linalg.norm(v) + 1e-9)
def cone(P, a, b, r1, r2): # round cone, tapered capsule
    ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab + 1e-9), 0, 1); return np.linalg.norm(P - a - t[..., None] * ab, axis=-1) - (r1 + (r2 - r1) * t)
def ell(P, c, r, R=None):
    q = P - c; q = q @ R if R is not None else q; k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1); return k0 * (k0 - 1) / (k1 + 1e-9)
def box(P, c, h, R, r=.01): q = np.abs((P - c) @ R) - (h - r); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def frame(z, up=V(0, 1, 0)): z = un(z); x = un(np.cross(up, z)); return np.stack([x, np.cross(z, x), z], 1)
def ik(a, b, l1, l2, hint):
    d = b - a; L = min(np.linalg.norm(d), (l1 + l2) * .999); u = un(d); k = (l1 * l1 - l2 * l2 + L * L) / (2 * L); h = np.sqrt(max(l1 * l1 - k * k, 0)); n = hint - (hint @ u) * u; return a + u * k + un(n) * h, a + u * L
class Fig:
    def __init__(s): s.p = [] # (fn, k, part)
    def add(s, fn, k=.03, part=0): s.p.append((fn, k, part))
    def person(s, pel, chest, head, look, hands, feet, ek=(V(0, -1, -.4),) * 2, kk=(V(0, 0, 1),) * 2, right=None, toes=None, palm=None, female=False, sleeve=True, thick=1.0, hair='short', shorts=False):
        up = un(chest - pel); R = un(right if right is not None else V(1, 0, 0)); R = un(R - (R @ up) * up); F = np.cross(R, up); a = s.add; w = thick
        nk = chest + up * .19
        s.hem = (pel - up * .035, up); a(lambda P: ell(P, (pel + chest) / 2 + F * .01, V(.15, .2, .125) * w, np.stack([R, up, F], 1)), .05, 1) # belly filler; the hem is a clean plane
        for sg in (-1, 1): a(lambda P, sg=sg: cone(P, pel + R * .062 * sg + up * .02, chest + R * .085 * sg, .115 * w, .118 * w), .06, 1)
        a(lambda P: ell(P, pel + up * .0 - F * .03, V(.165, .12, .125) * w, np.stack([R, up, F], 1)), .06, 2)
        a(lambda P: ell(P, chest + up * .03 + F * .015, V(.175, .16, .115) * w, np.stack([R, up, F], 1)), .05, 1)
        a(lambda P: cone(P, chest + up * .115 - R * .15, chest + up * .115 + R * .15, .062, .062), .06, 1); a(lambda P: cone(P, nk - up * .05, head - up * .04, .056, .05), .035, 0)
        H = frame(look, up if abs(un(look) @ up) < .95 else F); hx, hy, hz = H.T; s.H = (head, H)
        a(lambda P: ell(P, head + hy * .02 - hz * .008, V(.077, .095, .092), H), .02, 0); a(lambda P: ell(P, head - hy * .045 + hz * .022, V(.058, .068, .062), H), .035, 0); a(lambda P: cone(P, head + hy * .012 + hz * .078, head - hy * .022 + hz * .098, .009, .0135), .014, 0); a(lambda P: ell(P, head - hy * .052 + hz * .078, V(.024, .009, .012), H), .01, 0)
        for sg in (-1, 1): a(lambda P, sg=sg: ell(P, head + hx * .079 * sg - hy * .008 - hz * .012, V(.012, .028, .019), H), .008, 0); a(lambda P, sg=sg: ell(P, head + hx * .03 * sg + hy * .028 + hz * .076, V(.026, .008, .014), H), .012, 0)
        if hair == 'short': a(lambda P: np.maximum(ell(P, head + hy * .042 - hz * .02, V(.087, .088, .1), H), -((P - head) @ hy - .018 - .55 * np.maximum(0, (P - head) @ hz + .02))), .008, 4)
        if hair == 'scarf': a(lambda P: np.maximum(ell(P, head + hy * .012 - hz * .02, V(.102, .125, .118), H), ((P - head) @ hz - .055)), .015, 4); a(lambda P: ell(P, nk + up * .0 + F * .01, V(.12, .1, .11), np.stack([R, up, F], 1)), .06, 4)
        s.hand = []
        for i, sg in enumerate((-1, 1)):
            sh = chest + up * .105 + R * .185 * sg; el, h = ik(sh, hands[i], .29, .265, ek[i]); a(lambda P, sh=sh, el=el: cone(P, sh, el, .056 * w, .044 * w), .045, 1); a(lambda P, el=el, h=h: cone(P, el, h, .043, .029), .012, 1 if sleeve else 0); d = un(h - el); g = palm[i] if palm and palm[i] is not None else d; tip = h + un(g) * .1; a(lambda P, h=h, tip=tip: cone(P, h, h + (tip - h) * .55, .03, .034), .02, 0)
            sd = un(np.cross(g, el - sh)) if np.linalg.norm(np.cross(g, el - sh)) > .01 else R
            for f in range(4): o = sd * (f - 1.5) * .0165; a(lambda P, o=o, h=h, tip=tip, f=f: cone(P, h + (tip - h) * .5 + o, tip + (tip - h) * (.34 - .09 * abs(f - 1.4)) + o * 1.05, .0105, .0085), .006, 0)
            a(lambda P, h=h, sd=sd, g=g: cone(P, h + un(g) * .02 + sd * .02, h + un(g) * .075 + sd * .056, .014, .01), .012, 0); s.hand.append((h, un(g), sd, tip))
        for i, sg in enumerate((-1, 1)):
            hp = pel - up * .045 + R * .088 * sg; kn, an = ik(hp, feet[i], .43, .42, kk[i])
            if not female: a(lambda P, hp=hp, kn=kn: cone(P, hp, kn, .092 * w, .062 * w), .05, 2); a(lambda P, kn=kn, an=an: cone(P, kn, an, .057 * w, .05 if not shorts else .036), .012 if shorts else .03, 0 if shorts else 2)
            else: a(lambda P, kn=kn, an=an: cone(P, kn, an, .05, .036), .03, 2)
            t = un(toes[i]) if toes else V(0, 0, 1); a(lambda P, an=an, t=t: cone(P, an - un(np.cross(np.cross(t, V(0, 1, 0)), t)) * .035 - t * .035, an + t * .155 - un(np.cross(np.cross(t, V(0, 1, 0)), t)) * .05, .043, .034), .016, 3)
        if female: ft = (np.array(feet[0]) + np.array(feet[1])) / 2; a(lambda P: cone(P, pel, ft + V(0, .08, 0), .15, .23), .06, 2)
        return s
    def phone(s, i, face, up=V(0, 1, 0)): h, g, sd, tip = s.hand[i]; c = h + g * .085 + un(face) * .022; Rm = frame(face, up); s.ph = (c, Rm); s.add(lambda P: box(P, c, V(.038, .078, .006), Rm, .005), .001, 5); return s
    def mesh(s, res=.011, lo=None, hi=None, pad=.16):
        lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / res).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * res for i in range(3)]; F = np.empty(n, np.float32)
        def field(P, lab=False):
            d = None; best = None
            for fn, k, part in s.p:
                v = fn(P)
                if lab: best = (v.copy(), np.full(v.shape, part, np.uint8)) if best is None else (np.minimum(best[0], v), np.where(v < best[0], part, best[1]))
                d = v if d is None else smin(d, v, k)
            return (d, best[1]) if lab else d
        for x in range(0, n[0], 8): g = np.stack(np.meshgrid(ax[0][x:x + 8], ax[1], ax[2], indexing='ij'), -1); F[x:x + 8] = field(g)
        v, f, _, _ = marching_cubes(F, 0, spacing=(res,) * 3); v = v + lo; e = res * .5; N = np.stack([field(v + V(*np.eye(3)[i]) * e) - field(v - V(*np.eye(3)[i]) * e) for i in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
        # winding outwards
        fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); fl = (fn * N[f[:, 0]]).sum(1) < 0; f[fl] = f[fl][:, ::-1]; p = field(v, True)[1]; q = v - s.hem[0]; hh = q @ s.hem[1]; near = np.linalg.norm(q, axis=1) < .26; p[near & (p == 2) & (hh > 0)] = 1; p[near & (p == 1) & (hh <= 0)] = 2
        return v.astype('<f4'), N.astype('<f4'), p, f.astype('<u4')
O = lambda x, y, z: V(x, y, z)
def raise_(): # phone as high as it goes, on tiptoe
    return Fig().person(O(0, .99, 0), O(.03, 1.33, .03), O(.05, 1.645, .06), O(.35, .85, .6), [O(-.30, .98, .10), O(.33, 2.02, .16)], [O(-.1, .10, -.05), O(.12, .16, .06)], ek=(O(-1, 0, -.6), O(1, -.2, -.3)), toes=[O(-.2, -.25, 1), O(.15, -.7, 1)], palm=[None, O(.15, 1, .1)]).phone(1, O(-.3, -.25, .9)), (-.5, 0, -.35), (.7, 2.4, .5)
def chair(): # stands on a chair, stretching sideways
    f = Fig().person(O(0, 1.44, 0), O(.10, 1.77, .04), O(.17, 2.07, .09), O(.7, .55, .5), [O(-.45, 1.72, .05), O(.70, 2.18, .20)], [O(-.10, .55, .02), O(.10, .56, .05)], ek=(O(0, -1, -.4), O(0, -1, 0)), toes=[O(-.1, 0, 1), O(.3, 0, 1)], palm=[O(-1, .2, .2), O(.9, .5, .1)]).phone(1, O(-.55, -.1, .8))
    for x in (-.19, .19):
        for z in (-.17, .19): f.add(lambda P, x=x, z=z: cone(P, O(x, .0, z), O(x, .46, z), .018, .02), .004, 5)
        f.add(lambda P, x=x: cone(P, O(x, .46, -.17), O(x * .95, .95, -.24), .019, .017), .004, 5)
    f.add(lambda P: box(P, O(0, .475, .01), V(.215, .02, .21), np.eye(3)), .004, 5)
    for y in (.72, .88): f.add(lambda P, y=y: box(P, O(0, y, -.17 - (y - .46) * .14), V(.19, .035, .011), np.eye(3)), .004, 5)
    return f, (-.65, -.02, -.4), (.95, 2.4, .5)
def thinker(): # after Rodin, with a phone
    f = Fig().person(O(0, .60, -.10), O(0, .89, .13), O(.02, 1.11, .32), O(-.12, -.75, .75), [O(-.05, .70, .47), O(.055, .995, .375)], [O(-.15, .09, .30), O(.15, .10, .22)], ek=(O(-1, -.3, .2), O(.5, -1, .4)), kk=(O(-.2, .5, 1), O(.2, .5, 1)), palm=[O(.45, .1, .9), O(-.25, .75, .15)]).phone(0, O(.05, .8, -.45), O(0, .4, 1))
    f.add(lambda P: ell(P, O(0, .22, -.14), V(.34, .27, .30)) + .012 * np.sin(P[..., 0] * 21) * np.sin(P[..., 1] * 17 + 1) * np.sin(P[..., 2] * 19), .012, 5); return f, (-.45, 0, -.5), (.45, 1.35, .75)
def window(): # leans out, phone at arm's length, one leg in the air for balance
    return Fig().person(O(-.10, .93, 0), O(.17, 1.13, .02), O(.42, 1.30, .05), O(1, .25, .25), [O(-.18, 1.34, .16), O(.86, 1.42, .06)], [O(-.10, .08, .02), O(-.86, .74, -.04)], ek=(O(-1, .4, -.4), O(0, -1, .2)), kk=(O(.4, 0, 1), O(0, -1, .5)), right=O(.35, -.45, -.85), toes=[O(.5, 0, .9), O(-1, .3, 0)], palm=[O(-.5, .8, .2), O(1, .35, 0)]).phone(1, O(-.75, 0, .66)), (-1.15, 0, -.45), (1.2, 1.7, .5)
def relax(): # legs crossed, sunk in an armchair, phone in a loose hand
    f = Fig().person(O(0, .50, -.06), O(0, .80, -.20), O(-.01, 1.10, -.17), O(.22, -.25, .95), [O(-.40, .62, .06), O(.22, .86, .24)], [O(-.12, .08, .52), O(.05, .48, .66)], ek=(O(-1, -.2, 0), O(1, -.8, 0)), kk=(O(-.1, 1, .5), O(.1, 1, .4)), toes=[O(-.1, 0, 1), O(-.35, -.3, 1)], palm=[O(.05, -.25, 1), O(-.3, .55, .5)]).phone(1, O(-.2, .35, -.8))
    for x in (-.45, .45): f.add(lambda P, x=x: box(P, O(x, .33, .0), V(.10, .29, .38), np.eye(3), .085), .02, 5)
    f.add(lambda P: box(P, O(0, .24, .02), V(.42, .20, .37), np.eye(3), .06), .02, 5); f.add(lambda P: box(P, O(0, .62, -.42), V(.47, .56, .11), frame(O(0, .12, 1)), .10), .03, 5)
    for x in (-.42, .42):
        for z in (-.3, .3): f.add(lambda P, x=x, z=z: cone(P, O(x, 0, z), O(x, .08, z), .025, .035), .005, 5)
    return f, (-.62, 0, -.62), (.62, 1.3, .9)
def striker(): # the leg has just swung through the ball
    return Fig().person(O(0, .95, 0), O(-.02, 1.27, -.10), O(-.01, 1.58, -.08), O(.05, -.1, 1), [O(-.62, 1.42, .05), O(.46, 1.12, -.42)], [O(-.13, .08, -.12), O(.02, .72, .72)], ek=(O(0, -1, -.3), O(.4, -.6, -1)), kk=(O(-.1, 0, 1), O(.2, .3, 1)), toes=[O(-.15, 0, 1), O(0, .15, 1)], sleeve=False, shorts=True), (-.85, 0, -.7), (.7, 1.85, 1.05)
def keeper(): # full-stretch dive to +x
    return Fig().person(O(0, 1.0, 0), O(.30, 1.17, .02), O(.60, 1.30, .05), O(.75, .45, .45), [O(.88, 1.62, .02), O(.90, 1.45, .14)], [O(-.72, .66, -.10), O(-.62, .94, .08)], ek=(O(0, .2, -1), O(0, -1, .4)), kk=(O(.3, -.2, 1), O(.2, .5, 1)), right=O(-.42, .78, -.45), toes=[O(-1, -.4, .2), O(-1, -.2, .4)], palm=[O(.85, .6, 0), O(.9, .5, 0)], shorts=True), (-1.05, .3, -.45), (1.2, 1.95, .55)
def cheer(): return Fig().person(O(0, .97, 0), O(0, 1.31, .0), O(0, 1.62, .03), O(0, .25, 1), [O(-.36, 1.93, .08), O(.38, 1.90, .06)], [O(-.12, .08, 0), O(.12, .08, .02)], ek=(O(-1, 0, 0), O(1, 0, 0)), palm=[O(-.1, 1, 0), O(.1, 1, 0)]), (-.65, 0, -.3), (.65, 2.2, .35)
def ohno(): return Fig().person(O(0, .97, 0), O(0, 1.30, -.04), O(0, 1.60, -.06), O(0, .15, 1), [O(-.12, 1.71, -.05), O(.12, 1.71, -.05)], [O(-.12, .08, 0), O(.12, .08, .02)], ek=(O(-1, .2, .2), O(1, .2, .2)), palm=[O(.8, .25, -.1), O(-.8, .25, -.1)]), (-.6, 0, -.35), (.6, 1.95, .35)
def ref(): return Fig().person(O(0, .97, 0), O(0, 1.31, -.02), O(0, 1.61, .0), O(0, .1, 1), [O(-.42, 1.98, .10), O(.42, 1.98, .10)], [O(-.12, .08, 0), O(.12, .08, .02)], ek=(O(-1, -.3, .2), O(1, -.3, .2)), palm=[O(0, 1, .1), O(0, 1, .1)]), (-.65, 0, -.3), (.65, 2.2, .4)
def mum(): return Fig().person(O(0, .92, 0), O(0, 1.23, .02), O(0, 1.52, .04), O(0, .1, 1), [O(-.09, 1.40, .17), O(.09, 1.40, .17)], [O(-.09, .08, 0), O(.09, .08, .02)], ek=(O(-1, -.6, .3), O(1, -.6, .3)), palm=[O(.4, .9, -.1), O(-.4, .9, -.1)], female=True, hair='scarf'), (-.5, 0, -.35), (.5, 1.8, .4)
ALL = dict(raise_=.0095, chair=.0055, thinker=.0055, window=.0055, relax=.0065, striker=.0095, keeper=.0095, cheer=.0065, ohno=.0075, ref=.013, mum=.0085)
def make(n):
    f, lo, hi = globals()[n](); v, N, p, i = f.mesh(ALL[n], lo, hi); d = pathlib.Path('media/figures'); d.mkdir(parents=True, exist_ok=True); p = np.pad(p, (0, -len(p) % 4))
    with open(d / f'{n.strip("_")}.bin', 'wb') as o: o.write(np.array([len(v), i.size], '<u4').tobytes() + v.tobytes() + N.tobytes() + p.astype('u1').tobytes() + i.tobytes())
    return n, len(v), len(i), [round(float(q), 3) for q in (*f.ph[0], *f.ph[1][:, 2])] if hasattr(f, 'ph') else ''
if __name__ == '__main__':
    with ProcessPoolExecutor(2) as ex:
        for r in ex.map(make, sys.argv[1:] or ALL): print(*r, flush=True)
