"""Outlines of Arabic words from Lama Sans, with the dots split from the letters.
Output: src/dot/words.json  {word: {adv, base:[[cmds]...], dots:[[x,y,r]...]}} in em units, y up."""
import json, sys, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
F = 'assets/fonts/LamaSans-SemiBold.ttf'; T = TTFont(F); GS = T.getGlyphSet(); O = T.getGlyphOrder(); U = T['head'].unitsPerEm
face = hb.Face(hb.Blob.from_file_path(F)); font = hb.Font(face)
def contours(name, dx, dy):
    p = DecomposingRecordingPen(GS); GS[name].draw(p); out, cur = [], None; q = lambda P: [round((P[0] + dx) / U, 5), round((P[1] + dy) / U, 5)]
    for op, a in p.value:
        if op == 'moveTo': cur = [['M', *q(a[0])]]; last = a[0]
        elif op == 'lineTo': cur.append(['L', *q(a[0])]); last = a[0]
        elif op == 'curveTo': cur.append(['C', *q(a[0]), *q(a[1]), *q(a[2])])
        elif op == 'qCurveTo':
            pts = list(a)
            if pts[-1] is None: pts = pts[:-1]; m = ((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2); cur = [['M', *q(m)]]; pts.append(m)
            for i in range(len(pts) - 1): c = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2); cur.append(['Q', *q(c), *q(e)])
        elif op in ('closePath', 'endPath'): out.append(cur)
    return out
def pts(c):
    P = []
    for s in c:
        v = s[1:]
        if s[0] in 'ML': P.append((v[0], v[1]))
        else:
            a = P[-1]; ctl = [a] + [(v[i], v[i + 1]) for i in range(0, len(v), 2)]
            for k in range(1, 9):
                t = k / 8; L = ctl
                while len(L) > 1: L = [((1 - t) * L[i][0] + t * L[i + 1][0], (1 - t) * L[i][1] + t * L[i + 1][1]) for i in range(len(L) - 1)]
                P.append(L[0])
    return P
def area(P): return sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))) / 2
def word(w):
    b = hb.Buffer(); b.add_str(w); b.guess_segment_properties(); b.direction = 'rtl'; b.script = 'Arab'; hb.shape(font, b)
    x = 0; base, dots, names = [], [], []
    for i, p in zip(b.glyph_infos, b.glyph_positions):
        n = O[i.codepoint]; names.append(n)
        for c in contours(n, x + p.x_offset, p.y_offset):
            P = pts(c); xs = [a for a, _ in P]; ys = [a for _, a in P]; bw, bh = max(xs) - min(xs), max(ys) - min(ys); A = abs(area(P))
            if bw < .2 and abs(bw - bh) < .025 and abs(A / (bw * bh) - .785) < .05 and bw > .06: dots.append([round((max(xs) + min(xs)) / 2, 5), round((max(ys) + min(ys)) / 2, 5), round((bw + bh) / 4, 5)])
            else: base.append(c)
        x += p.x_advance
    return dict(adv=round(x / U, 4), base=base, dots=dots, names=names)
if __name__ == '__main__':
    W = sys.argv[1:] or ['بيت', 'بنت', 'نبت', 'نت', 'شغل', 'ضحكة', 'قريب', 'خبر', 'فيلم', 'تعليم', 'صديق', 'بنتي', 'قصة', 'أغنية', 'شاشة', 'كتاب', 'جيران', 'عيلة', 'أخبار', 'حفلة', 'لعبة', 'نشرة', 'رفيق', 'ضيف', 'فن', 'مباراة', 'حب', 'صوت', 'بث', 'فرح']
    R = {w: word(w) for w in W}; json.dump(R, open('src/dot/words.json', 'w'), ensure_ascii=False)
    for w, r in R.items(): print(w, r['adv'], 'contours', len(r['base']), 'dots', r['dots'] if len(sys.argv) > 1 or w in ('بيت', 'بنت', 'نبت', 'نت') else len(r['dots']), r['names'] if w in ('بيت', 'بنت', 'نبت', 'نت') else '')
