"""3D letter shapes for the «نقطة» reel: one shared skeleton for بنت / نبت / بيت, the steps that fold it into نت,
window and leaf positions, and the overlay lines with their dots split off. Output: src/dot/shapes.json (em units, y up)."""
import json, random, sys; sys.path.insert(0, 'scripts'); from dot_glyphs import word
from shapely.geometry import Polygon, box; from shapely.ops import unary_union; from shapely import affinity
def flat(c, n=14):
    P = []
    for s in c:
        v = s[1:]
        if s[0] in 'ML': P.append((v[0], v[1])); continue
        ctl = [P[-1]] + [(v[i], v[i + 1]) for i in range(0, len(v), 2)]
        for k in range(1, n + 1):
            t = k / n; L = ctl
            while len(L) > 1: L = [((1 - t) * L[i][0] + t * L[i + 1][0], (1 - t) * L[i][1] + t * L[i + 1][1]) for i in range(len(L) - 1)]
            P.append(L[0])
    return P
ring = lambda p: [[round(x, 5), round(y, 5)] for x, y in list(p.simplify(.0003).exterior.coords)[:-1]]
W = word('بيت'); fin, med, ini = [Polygon(flat(c)).buffer(0) for c in W['base']]; full = unary_union([fin, med, ini])
steps = []; N = 60
for i in range(N + 1):
    k = i / N; k = k ** 3 * (k * (k * 6 - 15) + 10); sx = 1 - .68 * k; sy = 1 - .74 * k; m = affinity.scale(med, sx, sy, origin=(.856, 0)); end = .856 + .505 * sx
    u = unary_union([fin, m, affinity.translate(ini, (1 - k) * 0 + (end - 1.361) * (1 - k) + (-.397) * k, 0)]); assert u.geom_type == 'Polygon', i; steps.append(ring(u))
w, h = .036, .052; cols = [(.0935, [.225, .315]), (.745, [.215, .305, .395]), (1.105, [.215, .305]), (1.5, [.215, .305, .395])]
wins = [[x, y] for x, ys in cols for y in ys] + [[round(.24 + .087 * i, 4), .052] for i in range(14) if not (.64 < .24 + .087 * i < .80 or 1.04 < .24 + .087 * i < 1.13)]
assert all(full.buffer(-.012).contains(box(x - w / 2, y - h / 2, x + w / 2, y + h / 2)) for x, y in wins), [q for q in wins if not full.buffer(-.012).contains(box(q[0] - w / 2, q[1] - h / 2, q[0] + w / 2, q[1] + h / 2))]
random.seed(4); L = full.exterior; leaves = []; n = 620
for i in range(n):
    d = (i + random.random()) / n * L.length; a = L.interpolate(d); b = L.interpolate((d + .004) % L.length); tx, ty = b.x - a.x, b.y - a.y; q = (tx * tx + ty * ty) ** .5 or 1; nx, ny = ty / q, -tx / q
    if full.contains(L.interpolate(d).buffer(.0001).centroid.__class__(a.x + nx * .01, a.y + ny * .01)): nx, ny = -nx, -ny
    if ny < -.25 and random.random() < .8: continue
    leaves.append([round(a.x, 4), round(a.y, 4), round(nx, 3), round(ny, 3)])
lines = {s: word(s) for s in ['فيك تقراها؟', 'النقطة', 'بتغيّر كل شي', 'وهي.. شو ناقصها؟', 'نقطتها عند مكة']}
for s, v in lines.items(): v.pop('names'); print(s, v['adv'], 'dots', len(v['dots']))
json.dump(dict(full=ring(full), steps=steps, wins=wins, leaves=leaves, lines=lines), open('src/dot/shapes.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ring', len(ring(full)), 'wins', len(wins), 'leaves', len(leaves), 'end bounds', Polygon(steps[-1]).bounds)
from PIL import Image, ImageDraw
im = Image.new('RGB', (1800, 1500), 'white'); d = ImageDraw.Draw(im); P = lambda x, y, oy: (60 + x * 1000, oy - y * 1000)
for (poly, oy) in ((ring(full), 620), (steps[30], 1000), (steps[-1], 1400)): d.polygon([P(x, y, oy) for x, y in poly], fill='#17305c')
for x, y in wins: a = P(x - w / 2, y + h / 2, 620); b = P(x + w / 2, y - h / 2, 620); d.rectangle([a, b], fill='#ffcf6b')
for x, y, nx, ny in leaves[::3]: a = P(x, y, 620); d.line([a, (a[0] + nx * 25, a[1] - ny * 25)], fill='#3a3')
im.save(sys.argv[1])
