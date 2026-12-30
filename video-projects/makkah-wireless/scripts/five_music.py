# Scores for the five reels. usage: five_music.py <reel> [frames_dir out.mp4]
import sys; from five_audio import *
def ch(root_, q='maj', oct_=4): b = m(f'{root_}{oct_}'); return [b + i for i in {'maj': (0, 4, 7), 'min': (0, 3, 7), 'maj7': (0, 4, 7, 11), 'min7': (0, 3, 7, 10), 'dom': (0, 4, 7, 10), 'sus': (0, 5, 7), 'add9': (0, 4, 7, 14), 'min9': (0, 3, 7, 14)}[q]]
def stack(t, d, notes, v): return [(t, d, p, v) for p in notes]
def groove(t0, t1, beat, kick=(0, 2), snare=(1, 3), hat=.5, kv=100, sv=80, hv=45):
    o = []; n = 0; t = t0
    while t < t1 - 1e-6:
        b = n % 4
        if b in kick: o.append((t, .1, 36, kv))
        if b in snare: o.append((t, .1, 38, sv))
        k = 0
        while hat and k * hat < 1 - 1e-6: o.append((t + k * hat * beat, .05, 42, hv + (10 if k == 0 else 0))); k += 1
        n += 1; t += beat
    return o
def domino():
    END, T0, T1 = 43, 2.0, 12.5; L = [0, 8, 15, 22, 29, 36]; hit = lambda s: T0 + (T1 - T0) * (s / END) ** (1 / 1.18); rise = lambda s: 17.75 + (END - s) / 43 * 2.7
    tiles = []
    for i, s0 in enumerate(L):
        tiles.append((s0, 1)); e = L[i + 1] - .55 if i < 5 else END + .01; s = s0 + .95
        while s < e: tiles.append((s, 0)); s += .5
    tiles = [q for q in tiles if hit(q[0]) < 12.0]; C = [('A', 'min'), ('F', 'maj'), ('D', 'min'), ('A', 'min'), ('F', 'maj'), ('E', 'dom')]; pat = [0, 1, 2, 3, 4, 5, 4, 3, 2, 1]; run, low, bigs, tk, fx = [], [], [], Bus(), Bus(); k = 0; ci = -1
    for s, big in tiles:
        t = hit(s)
        if big: ci += 1; k = 0; bigs.append(t); r, q = C[ci]; low += stack(t, 3, [m(f'{r}2'), m(f'{r}3')], 92)
        r, q = C[ci]; c = ch(r, q, 4)[:3]; c = c + [x + 12 for x in c]; run.append((t, .5, c[pat[k % 10]], 62 + 40 * (t - 2) / 10)); k += 1; fx.add(tile(1.9 if big else 1), t, -7 if big else -15, pan=.25 * np.sin(s))
        if big: fx.add(thud(.35, 60, 700), t, -9)
    b = bigs + [12.0]; strs = []
    for i in range(6): r, q = C[i]; strs += stack(b[i], b[i + 1] - b[i] + .05, [x - 12 for x in ch(r, q, 4)[:3]] + [m(f'{r}2')], 44 + 11 * i)
    up = []; scale = [0, 2, 4, 7, 9]; ups = [s for s, g in tiles][::-1]
    for i, s in enumerate(ups):
        if i % 3 == 0: j = i // 3; up.append((rise(s), .6, m('C4') + 12 * (j // 5) // 1 + scale[j % 5] if j < 20 else m('C7'), 62 + j * 2))
    big_up = [(rise(s), 1.4, p, 88) for s, p in zip(L[::-1], ['C5', 'E5', 'G5', 'C6', 'E6', 'G6'])]
    H = [(21, 'C', 'maj'), (23, 'F', 'maj'), (25, 'G', 'maj'), (27, 'C', 'maj')]; endS, endB, arp = [], [], []
    for i, (t, r, q) in enumerate(H):
        d = 2 if i < 3 else 1.6; endS += stack(t, d, ch(r, q, 4) + [m(f'{r}3')], 92); endB += [(t + .5 * j, .4, m(f'{r}2'), 104) for j in range(4 if i < 3 else 1)]
        if i < 3: c = ch(r, q, 5); arp += [(t + .25 * j, .3, [c[0], c[1], c[2], c[1]][j % 4] + (12 if j >= 4 else 0), 72) for j in range(8)]
    mel = [(21, .5, 'E5'), (21.5, .5, 'G5'), (22, 1, 'C6'), (23, .5, 'A5'), (23.5, .5, 'C6'), (24, 1, 'F6'), (25, .5, 'D6'), (25.5, .5, 'B5'), (26, 1, 'G5'), (27, 1.4, 'C6')]
    A = plays({'mar': dict(prog=12, notes=run), 'mar2': dict(prog=12, notes=up + arp + [(27, 1, 'C5', 90), (27, 1, 'E5', 90)]), 'glk': dict(prog=9, notes=big_up + [(27, 1.4, 'C7', 70)]), 'ost': dict(prog=45, notes=[(.25 * i, .2, ['A3', 'A3', 'C4', 'A3', 'E4', 'A3', 'D#4', 'E4'][i], 74 + 5 * i) for i in range(8)]), 'pno': dict(prog=0, notes=low + [(13.05, 1.6, 'A4', 60), (13.05, 1.6, 'E4', 50), (13.45, 2.4, 'C5', 66), (13.45, 2.4, 'A3', 56), (14.6, 1.4, 'F4', 52), (14.6, 1.4, 'C5', 58), (15.3, 1.2, 'G4', 54), (15.3, 1.2, 'B4', 60)] + [(t, .5, p, 84) for t, d, p in mel]), 'str': dict(prog=48, notes=strs + stack(13.0, 3.2, ['A3', 'E4'], 34) + stack(16.2, 1.6, ['G3', 'D4', 'G4'], 48) + stack(17.75, 3.2, ['G3', 'D4', 'F4', 'B4'], 78) + endS + [(t, d, p, 96) for t, d, p in mel]), 'bas': dict(prog=43, notes=[(a, bb - a, m(f'{C[i][0]}1'), 80) for i, (a, bb) in enumerate(zip(b, b[1:]))] + endB), 'dr': dict(prog=0, notes=groove(21, 27, .5, kv=112, sv=88, hv=52) + [(27, 1.5, 49, 100), (27, .2, 36, 115), (21, 1.5, 49, 92)], drums=True), 'tim': dict(prog=47, notes=[(17.9 + i * .1, .1, 'G2', 34 + 2.6 * i) for i in range(31)] + [(21, 1, 'C2', 112), (27, 1.4, 'C2', 118)])})
    mu = Bus(); mu.add(reverb(A['mar'], 1.6, .22), db=6); mu.add(reverb(A['ost'], 1.6, .2), db=8); mu.add(reverb(A['mar2'], 1.8, .24), db=5); mu.add(reverb(A['glk'], 2.4, .3), db=-3); mu.add(reverb(A['pno'], 2.4, .25), db=3); mu.add(reverb(A['str'], 2.6, .3), db=1); mu.add(A['bas'], db=3); mu.add(reverb(A['dr'], .9, .10), db=4); mu.add(reverb(A['tim'], 2, .25), db=1); M = gate(mu.b, [(0, 1), (11.96, 1), (12.02, .0), (12.95, .0), (13.02, 1), (28, 1), (31, 1)])
    for t in (.72, .95, 1.1, 1.38, 1.62, 1.8): fx.add(filt(np.sign(np.sin(2 * np.pi * 100 * T(.07))) * .4, 300, 4000), t, -13)
    fx.add(sub(70, 40, 1.2), 0, -8); fx.add(sub(66, 40, .5), 1.0, -9); fx.add(thud(.4, 60, 800), 0, -10); fx.add(riser(1.9, 110, 420), 10.1, -9); fx.add(whoosh(.55, 200, 3000, .9), 11.5, -5); fx.add(reverb(np.repeat(thud(1.1, 35, 1400)[:, None], 2, 1), 3, .3), 12.0, -3); fx.add(sub(80, 32, 1.8, 5), 12.0, -4); fx.add(beam(.85), 16.25, -6); fx.add(ping(1046), 17.05, -7); fx.add(ping(1568, .8), 17.33, -11); fx.add(riser(2.6, 200, 800), 18.3, -13); fx.add(revcym(1.2), 19.8, -8)
    for i in range(20): fx.add(tile(1.25), 21.25 + i * .083, -9, pan=-.4 + .8 * (i % 10) / 10)
    return M * 2.6, fx.b
def circle():
    fx = Bus(); mu = Bus(); B = .5; bars = [(2.5, 'E', 'min7'), (4.5, 'E', 'min7'), (6.5, 'C', 'maj7'), (8.5, 'A', 'min7'), (10.5, 'B', 'min7')]; bass, keysN, piz = [], [], []
    for n, (t, r, q) in enumerate(bars):
        L = 2 if n < 4 else 2.5; b = m(f'{r}2') - (12 if r in 'AB' else 0); pt = [(0, 0), (.75, 0), (1, 12), (1.5, 0), (2, 7), (2.75, 7), (3, 12), (3.5, 10), (4, 0), (4.5, 12)]; bass += [(t + a * B, .19, b + p, 104) for a, p in pt if a * B < L - 1e-6]
        keysN += [(t + a * B, .16, p, v) for a, v in ((.5, 66), (1.5, 74), (2.5, 66), (3.25, 60), (3.5, 76), (4.5, 80)) if a * B < L - 1e-6 for p in ch(r, q, 4)]
        if n >= 1: c = ch(r, q, 5); st = .25 if n < 3 else .125; k = 0; tt = 0
        while n >= 1 and tt < L - 1e-6: piz.append((t + tt, .12, c[[0, 2, 1, 3, 2, 0, 3, 1][k % 8]] + (12 if n >= 4 and k % 4 == 3 else 0), 58 + 5 * n)); k += 1; tt += st
    dr = groove(2.5, 4.5, B, hat=0, sv=0) + groove(4.5, 8.5, B, hat=.5) + groove(8.5, 10.5, B, kick=(0, 1, 2, 3), hat=.25) + groove(10.5, 13, B, kick=(0, 1, 2, 3), snare=(1, 3), hat=.25, hv=56) + [(11.5 + .0625 * i, .05, 38, 28 + 3.4 * i) for i in range(24)]
    G = [(13.55, 1.65, 'G', 'maj7'), (15.2, 1.4, 'E', 'min7'), (16.6, 1.5, 'C', 'maj7'), (18.1, 1.5, 'D', 'maj'), (19.6, 1.4, 'D', 'sus')]; pad, arp, bs2 = [], [], []
    for t, d, r, q in G:
        pad += stack(t, d + .1, [x - 12 if x > 66 else x for x in ch(r, q, 4)], 70); bs2.append((t, d, m(f'{r}2'), 84)); c = ch(r, q, 5); k = 0
        while k * .25 < d - .01: arp.append((t + k * .25, .6, c[[0, 1, 2, 1][k % 4] % len(c)] + (12 if k % 8 > 3 else 0), 52 + 4 * (t - 13))); k += 1
    E = [(22.5, 'G', 'maj7'), (24.5, 'C', 'maj7'), (26.5, 'G', 'maj')]; eb, ek = [], []
    for t, r, q in E:
        L = 2 if t < 26 else .5; b = m(f'{r}2'); eb += [(t + a * B, .2, b + p, 104) for a, p in [(0, 0), (.75, 0), (1, 12), (1.5, 0), (2, 7), (2.75, 7), (3, 12), (3.5, 7)] if a * B < L]; ek += [(t + a * B, .16, p, 78) for a in (.5, 1.5, 2.5, 3.5) if a * B < L for p in ch(r, q, 4)]
    eb.append((27, .8, 'G2', 110)); fin = stack(27, 1, ['G4', 'B4', 'D5', 'G5'], 96); bell = [(22.5, .5, 'D6', 96), (22.625, 1.5, 'G6', 100)] + [(23 + .25 * i, .8, p, 78) for i, p in enumerate(['B5', 'D6'])] + [(27, 1, 'G6', 90)]
    A = plays({'bass': dict(prog=38, notes=bass + eb), 'rh': dict(prog=4, notes=keysN + ek + fin), 'piz': dict(prog=45, notes=piz), 'dr': dict(prog=0, notes=dr + groove(22.5, 26.95, B, hat=.5) + [(22.5, 1, 49, 86), (27, .2, 36, 112), (27, 1, 49, 80)], drums=True), 'pad': dict(prog=89, notes=pad + stack(21, 1.5, ['D4', 'F#4', 'A4', 'C5'], 60) + [(22.5, 5, p, 46) for p in ('G3', 'D4', 'B4')]), 'arp': dict(prog=11, notes=arp + bell), 'bs2': dict(prog=33, notes=bs2 + [(21, 1.4, 'D2', 80)]), 'cel': dict(prog=9, notes=bell)})
    for k, r, w, db in (('bass', 0, 0, 3), ('rh', 1.0, .14, 2), ('piz', 1.2, .18, 5), ('dr', .7, .07, 5), ('pad', 3, .35, 4), ('arp', 2.4, .3, 3), ('bs2', 0, 0, 3), ('cel', 2.4, .3, -2)): mu.add(reverb(A[k], r, w) if r else A[k], db=db)
    M = gate(duck(mu.b, [2.5 + .5 * i for i in range(21)], .25, .12), [(0, 1), (12.99, 1), (13.0, 0), (13.5, 0), (13.53, 1), (31, 1)])
    # loader: soft rotating blips, then per-object sounds locked to the picture
    for i in range(10): fx.add(ping([660, 740, 830, 740][i % 4], .16), .08 + i * .235, -13 + .3 * i, pan=np.sin(i * .9) * .6)
    fx.add(sub(60, 48, 2.4, 1), 0, -11); fx.add(revcym(.9), 1.6, -9)
    for i in range(8): fx.add(ping([3100, 3480][i % 2], .22), 2.5 + i * .25, -12, pan=.5 * np.sin(i * 1.6))
    for i in range(16): fx.add(click(2600 if i % 2 else 2000, .02), 4.5 + i * .125, -10)
    for i in range(8): fx.add(whoosh(.24, 180, 1200, .5), 6.5 + i * .25, -13, pan=(-1) ** i * .5)
    for i in range(10): fx.add(thud(.18, 60, 420), 8.5 + i * .2, -15)
    fx.add(filt(noise(1.0), 60, 340) * np.linspace(.4, 1, SR), 10.5, -4); fx.add(filt(noise(.75), 2500, 9000) * .25, 11.5, -8)
    for c in (2.5, 4.5, 6.5, 8.5, 10.5, 11.5, 12.25, 12.625, 12.75, 12.875): fx.add(whoosh(.22, 700, 6000, .7), c - .15, -11)
    fx.add(riser(2.4, 160, 1300), 10.6, -8); fx.add(thud(.8, 40, 1600), 13.0, -7); fx.add(reverb(np.repeat(ping(784, 1.6)[:, None], 2, 1), 3, .4), 13.02, -10); fx.add(beam(.8), 16.6, -7); fx.add(ping(1175), 17.35, -8); fx.add(ping(1568, .9), 17.6, -10); fx.add(riser(1.4, 300, 1500), 21.05, -15); fx.add(whoosh(.5, 400, 5000, .7), 20.75, -8)
    for i in range(20): fx.add(click(1500 + 60 * i, .012), 21.05 + 1.35 * (1 - (1 - i / 20) ** .5), -15)
    return M * 2.2, fx.b
def blip(f0=420, f1=950, d=.09): t = T(d * 2.5); f = f0 + (f1 - f0) * np.minimum(1, t / d); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .003, d * .7) * .6
def tick():
    fx = Bus(); mu = Bus(); b = .6; box, lh, vib, cel = [], [], [], []
    for n, (r, q) in enumerate([('A', 'min'), ('F', 'maj'), ('C', 'maj'), ('G', 'maj')]):
        t = n * 2.4; c = ch(r, q, 4); lh += [(t + k * b, .9, [c[0], c[2], c[1] + 12, c[2]][k], 46) for k in range(4)] + [(t, 2.4, m(f'{r}2') , 40)]
    for t, p in [(0, 'E5'), (1.2, 'C5'), (1.8, 'B4'), (2.4, 'A4'), (3.6, 'C5'), (4.2, 'F5'), (4.8, 'E5'), (6.0, 'G5'), (6.6, 'E5'), (7.2, 'D5'), (8.4, 'B4')]: box.append((t, 1.4, p, 74))
    vib += [(5.75 + .3 * i, .5, p, 40) for i, p in enumerate(['G5', 'E6', 'C6', 'G5', 'E6'])]; cel += [(7.35 + .15 * i, .5, p, 44) for i, p in enumerate(['D6', 'G6', 'B6', 'D7', 'B6', 'G6', 'D6', 'G6', 'B6', 'D7'])]
    rise = stack(9.6, 1.3, ['F4', 'A4', 'C5'], 56) + stack(10.95, 2.4, ['C4', 'G4', 'C5', 'E5'], 84) + stack(12.5, .9, ['D4', 'G4', 'B4'], 70); piz = [(10.95 + .15 * i, .3, p, 74) for i, p in enumerate(['C5', 'E5', 'G5', 'C6', 'E6', 'G6'])]
    oom = [(13.4 + .25 * i, .16, ['C2', 'G2'][i % 2] if i < 4 else ['G1', 'D2'][i % 2], 92) for i in range(8)]; bass, uke, mel, clap = [], [], [], groove(16.35, 26.3, .5, kick=(0, 2), snare=(1, 3), hat=.5, kv=100, sv=70, hv=40)
    for t, d, r in [(16.35, 2, 'C'), (18.35, 2, 'F'), (20.35, 2, 'G'), (22.35, 2, 'C'), (24.35, 1, 'F'), (25.35, 1, 'G')]:
        c = ch(r, 'maj', 4); R_ = m(f'{r}2'); k = 0
        while k * .5 < d - .01: bass.append((t + k * .5, .35, R_ + (7 if k % 2 else 0) - (12 if r == 'G' else 0), 92)); uke += [(t + k * .5 + .25 + .012 * j, .2, p, 78) for j, p in enumerate(c + [c[0] + 12])]; uke += [(t + k * .5, .12, p, 50) for p in c]; k += 1
    for t, ns in [(16.35, 'E5 G5 . G5 A5 G5 E5 .'), (18.35, 'F5 A5 . A5 C6 A5 F5 .'), (20.35, 'D5 G5 . B5 D6 B5 G5 .'), (22.35, 'E5 G5 C6 . G5 E5 C5 .'), (24.35, 'A5 . C6 .'), (25.35, 'B5 . D6 .')]: mel += [(t + .25 * i, .32, p, 86) for i, p in enumerate(ns.split()) if p != '.']
    E = stack(26.35, 1.4, ['C4', 'E4', 'G4', 'C5'], 92)
    A = plays({'box': dict(prog=10, notes=box), 'lh': dict(prog=11, notes=lh), 'vib': dict(prog=11, notes=vib), 'cel': dict(prog=8, notes=cel + [(19.0 + .07 * i, .6, p, 70) for i, p in enumerate(['C6', 'E6', 'G6', 'C7'])]), 'str': dict(prog=48, notes=rise + stack(26.35, 1.4, ['C4', 'G4', 'E5'], 70)), 'piz': dict(prog=45, notes=piz + E), 'tuba': dict(prog=58, notes=oom), 'bas': dict(prog=32, notes=bass + [(26.35, 1.3, 'C2', 100)]), 'uke': dict(prog=24, notes=uke + E), 'whi': dict(prog=78, notes=[(t, d, p, 76) for t, d, p, v in mel] + [(26.35, 1.1, 'C6', 80)]), 'glk': dict(prog=9, notes=[(t, .5, m(p) + 0, 62) for t, d, p, v in mel] + [(26.35, 1.3, 'C7', 66)]), 'dr': dict(prog=0, notes=clap + [(t, .1, 39, 70) for t in np.arange(16.85, 26.3, 1.0)] + [(16.35, 1, 49, 70), (26.35, 1, 49, 64), (26.35, .1, 36, 104)], drums=True)})
    for k, r, w, db in (('box', 2.4, .3, 7), ('lh', 2, .25, 2), ('vib', 2.5, .4, 1), ('cel', 2.5, .4, 3), ('str', 2.4, .3, 3), ('piz', 1.4, .2, 6), ('tuba', .8, .1, 4), ('bas', 0, 0, 5), ('uke', 1, .12, 6), ('whi', 1.6, .2, 1), ('glk', 2, .25, -1), ('dr', .7, .08, 3)): mu.add(reverb(A[k], r, w) if r else A[k], db=db)
    for t in (.02, 1.15, 2.95, 7.25, 11.15): fx.add(blip(), t, -8)
    s_ = T(.9); fx.add(np.sin(2 * np.pi * np.cumsum(520 - 230 * s_ / .9) / SR) * np.sin(np.pi * s_ / .9) * .25, 1.55, -7) # little sigh
    n = T(1.7); cr = np.sin(2 * np.pi * 4300 * n) * (np.sin(2 * np.pi * 21 * n) > .1) * (np.sin(2 * np.pi * 1.9 * n) > 0) * np.sin(np.pi * n / 1.7) * .16; fx.add(filt(cr, 2500, 8000), 4.2, -6)
    k = int(1.75 * SR); rn = filt(noise(1.75), 1800, 11000) * .16 * np.sin(np.pi * np.linspace(0, 1, k)) ** .5; fx.add(np.stack([rn, np.roll(rn, 900)], 1), 5.7, -2); fx.add(thud(1.1, 30, 260), 5.95, -17)
    k = int(2.1 * SR); wn = filt(noise(2.1), 300, 900) * np.sin(np.pi * np.linspace(0, 1, k)) * (1 + .5 * np.sin(np.linspace(0, 17, k))) * .5; fx.add(wn, 7.35, -10)
    fx.add(whoosh(.35, 300, 4000, .9), 10.64, -9); fx.add(thud(.5, 50, 900), 10.95, -7); fx.add(ping(622, .7), 10.96, -14); fx.add(beam(.75), 11.75, -9); fx.add(ping(1318), 12.5, -9); fx.add(ping(1976, .8), 12.72, -13)
    e = T(2.9); eng = filt(np.sign(np.sin(2 * np.pi * np.cumsum(np.interp(e, [0, .9, 1.0, 1.9, 2.9], [74, 46, 38, 40, 96])) / SR)) + .5 * noise(2.9)[:len(e)], 45, 420) * np.interp(e, [0, .7, 1.1, 1.9, 2.3, 2.9], [.2, .9, .35, .35, .8, 0]) * .5; fx.add(eng, 13.4, -10); sq = T(.35); fx.add(np.sin(2 * np.pi * np.cumsum(1500 + 300 * sq / .35) / SR) * np.sin(np.pi * sq / .35) * .10, 14.1, -8); fx.add(filt(noise(.45), 3500, 12000) * np.exp(-T(.45) * 7) * .6, 14.5, -11); fx.add(blip(500, 760, .12), 14.75, -9); fx.add(whoosh(.8, 200, 3000, .6), 15.5, -9)
    for i in range(4): fx.add(blip(260 + 30 * i, 620 + 60 * i, .13), 16.36 + .5 * i, -11)
    fx.add(blip(300, 1400, .2), 18.85, -7); fx.add(ping(1568, .9), 19.0, -9); fx.add(blip(), 19.05, -9); fx.add(whoosh(.4, 500, 6000, .7), 20.75, -10)
    for i, t in enumerate((21.15, 22.0, 22.7, 23.1, 23.6, 23.95)): fx.add(blip(430 + 45 * i, 980 + 60 * i), t, -6)
    fx.add(click(2100, .02), 21.6, -8); fx.add(click(2500, .02), 21.72, -8)
    return gate(mu.b, [(0, 1), (9.6, 1), (31, 1)]) * 2.0, fx.b
def scratch(d): # pencil on paper
    n = int(d * SR); t = np.arange(n) / SR; return filt(noise(d)[:n], 1800, 7000) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 4.3 * t + np.sin(9 * t)))) * np.minimum(1, np.minimum(t / .03, (d - t) / .05)) * .3
def crinkle(d=.35):
    n = int(d * SR); o = np.zeros(n + SR // 10)
    for _ in range(int(60 * d)): i = int(rs.rand() ** 1.3 * n); g = filt(noise(.02), 1200, 9000) * np.exp(-T(.02) * 260) * (.3 + rs.rand()); o[i:i + len(g)] += g
    return o[:n] + filt(noise(d)[:n], 1500, 6000) * np.sin(np.pi * np.linspace(0, 1, n)) * .18
def letter():
    fx = Bus(); mu = Bus(); q = .51; bar = 1.53; CH = [('D', 'maj'), ('B', 'min'), ('G', 'maj'), ('A', 'maj'), ('D', 'maj'), ('A', 'maj'), ('B', 'min'), ('G', 'maj'), ('E', 'min'), ('A', 'maj'), ('D', 'maj'), ('B', 'min'), ('G', 'maj'), ('D', 'maj'), ('B', 'min'), ('G', 'maj'), ('A', 'maj'), ('D', 'maj')]
    MEL = ['F#5 . A5', 'D5 . F#5', 'B4 D5 G5', 'F#5 E5 .', 'F#5 . A5', 'E5 . A5', 'D5 F#5 B5', 'A5 G5 D5', 'G5 . B5', 'A5 C#6 E6', 'F#6 . E6', 'D6 . B5', 'G5 B5 D6', 'A5 . .', 'F#5 . D5', 'B4 D5 G5', 'F#5 E5 C#5', 'D5 . A5']; vel = [84, 76, 78, 80, 78, 78, 78, 78, 82, 92, 100, 96, 90, 58, 56, 62, 66, 72]; lh, rh, st, hi, bs = [], [], [], [], []
    for n, (r, k) in enumerate(CH):
        t = n * bar; c = ch(r, k, 3 if r in 'DEG' else 2); R_ = c[0] - 12; full = 4 <= n <= 12 or n >= 14; pt = [R_ + 12, c[2], c[0] + 12, c[1] + 12, c[0] + 12, c[2]] if full else [R_ + 12, None, c[2], None, c[1] + 12, None]
        lh += [(t + .255 * j + .004 * (j % 3), 1.0 if j else 1.4, p, vel[n] * (.72 if j else .85)) for j, p in enumerate(pt) if p]
        ns = MEL[n].split(); j = 0
        while j < 3:
            L = 1
            while j + L < 3 and ns[j + L] == '.': L += 1
            if ns[j] != '.': rh.append((t + j * q + .008, L * q + .25, ns[j], vel[n] + 12)); (hi.append((t + j * q, L * q + .04, m(ns[j]) , vel[n])) if n in (9, 10, 11, 12) else None)
            j += L
        if n >= 7: v = {7: 36, 8: 52, 9: 74, 10: 92, 11: 88, 12: 78, 13: 40, 14: 38, 15: 46, 16: 52, 17: 58}[n]; st += stack(t, bar + .08, ch(r, k, 4 if r not in 'AB' else 3) + [m(f'{r}3')], v); bs.append((t, bar, m(f'{r}2'), v))
    e = 18 * bar; lh += [(e, 1, 'D2', 76), (e + .05, 1, 'A3', 66)]; rh += [(e + .1, 1, 'F#4', 66), (e + .15, 1, 'D5', 78), (e + .2, 1, 'D6', 70)]; st += stack(e, .5, ['D3', 'A3', 'F#4'], 50)
    A = plays({'lh': dict(prog=0, notes=lh), 'rh': dict(prog=0, notes=rh), 'st': dict(prog=49, notes=st), 'hi': dict(prog=48, notes=hi), 'ce': dict(prog=42, notes=bs), 'hp': dict(prog=46, notes=[(15.3 - .6 + .05 * i, 1.2, p, 44 + 3 * i) for i, p in enumerate(['A3', 'C#4', 'E4', 'A4', 'C#5', 'E5', 'A5', 'C#6', 'E6', 'A6', 'C#7', 'E7'])] + [(17.0 + .16 * i, 1.4, p, 46) for i, p in enumerate(['D6', 'F#6', 'B6', 'D7', 'B6', 'F#6', 'D7'])]), 'ho': dict(prog=60, notes=stack(13.77, 1.5, ['A3', 'E4'], 72) + stack(15.3, 3.0, ['D4', 'A4'], 66)), 'gl': dict(prog=8, notes=[(17.0 + .32 * i, 1.4, p, 50) for i, p in enumerate(['F#7', 'D7', 'A6', 'B6', 'F#7'])])})
    for k, r, w, db in (('lh', 2.8, .28, 6), ('rh', 2.8, .3, 8), ('st', 3.2, .35, 2), ('hi', 3.2, .35, 3), ('ce', 2.4, .3, 3), ('hp', 3, .35, 3), ('ho', 3, .35, 0), ('gl', 3, .4, 0)): mu.add(reverb(A[k], r, w), db=db)
    fx.add(scratch(.95), 0, -7); fx.add(scratch(.5), 1.2, -8); fx.add(tile(.8), 2.45, -20)
    for t, d in ((2.8, .4), (3.2, .4), (3.65, .4), (4.0, .4)): fx.add(crinkle(d), t, -5); fx.add(tile(1.5), t + d, -23)
    fx.add(whoosh(1.5, 180, 3200, .8), 4.7, -9); k = int(9.6 * SR); w = filt(noise(9.6), 160, 700) * np.interp(np.arange(k) / SR, [0, .4, 4, 7.4, 9.2, 9.6], [0, .5, .35, .7, 1, 0]) * (1 + .4 * np.sin(np.arange(k) / SR * 2.1)); fx.add(np.stack([w, np.roll(w, 1300)], 1), 5.9, -21)
    for t in (7.0, 8.6): fx.add(whoosh(.5, 300, 2500, .5), t, -17)
    fx.add(whoosh(.6, 300, 4000, .5), 10.0, -13); fx.add(beam(.95), 10.98, -9); fx.add(ping(1175, 1.4), 11.9, -10); fx.add(ping(1760, 1.2), 12.18, -14)
    for i in range(26): fx.add(crinkle(.09), 13.2 + 2.0 * (i / 26) ** .7, -17, pan=np.sin(i * 2.3) * .8)
    fx.add(whoosh(1.1, 200, 6000, .8), 14.45, -7); k = int(3.9 * SR); w2 = filt(noise(3.9), 200, 900) * np.sin(np.pi * np.linspace(0, 1, k)); fx.add(np.stack([w2, np.roll(w2, 1700)], 1), 15.4, -24)
    fx.add(whoosh(.9, 250, 2600, .4), 19.5, -13); fx.add(crinkle(.55), 20.62, -5); fx.add(thud(.12, 90, 500), 20.6, -20); fx.add(scratch(1.1), 21.25, -7); fx.add(whoosh(.7, 400, 4200, .5), 22.45, -10); fx.add(crinkle(.3), 22.5, -9); fx.add(thud(.16, 90, 900), 23.13, -14)
    return mu.b * 2.0, fx.b
def clunk(f=180, d=.5): t = T(d * 2); return sum(np.sin(2 * np.pi * f * r * t + r) * np.exp(-t * (5 + 4 * k) / d) / (1 + k * .6) for k, r in enumerate([1, 1.52, 2.31, 3.17, 4.6, 6.2])) * .35 + thud(d * .6, 50, 1500)[:len(t)].sum() * 0 + np.pad(filt(noise(.03), 900, 6000) * np.exp(-T(.03) * 160), (0, len(t) - int(.03 * SR))) * .5
def vault():
    fx = Bus(); mu = Bus(); B = .55; E8 = B / 2; bass, vib, dr, st, ho, chx, tr, pno, tim = ([] for _ in range(9))
    def riff(t, rt, v): return [(t + a * E8, .24, m(rt) + p, v) for a, p in [(0, 0), (2, 3), (3, 5), (4, 6), (5, 7), (7, -2)]]
    for t in (.6, 2.8): bass += riff(t, 'E2', 96); vib += [(t + a * E8, .3, p, 56) for a in (2, 6) for p in ('G4', 'B4', 'F#5')]; dr += [(t + b * B, .1, 37, 80) for b in (1, 3)] + [(t + k * E8, .05, 42, 34 + 14 * (k % 2)) for k in range(8)]
    bass += [(0, .5, 'E2', 90)]; tr += stack(5.0, 2.2, ['B3', 'D#4', 'F#4', 'A4'], 78); st += stack(4.55, 2.65, ['E3', 'B3'], 60); chx += stack(5.0, 2.2, ['B3', 'F#4', 'A4'], 74); tim += [(5.6 + .1 * i, .1, 'B2', 34 + 5 * i) for i in range(16)] + [(7.2, 1, 'E2', 112)]
    for t, n, b in [(7.2, ['E3', 'B3', 'E4', 'G4'], 'E2'), (8.3, ['C3', 'G3', 'E4', 'G4'], 'C2'), (9.4, ['A3', 'E4', 'A4', 'C5'], 'A1'), (10.5, ['B3', 'F#4', 'A4', 'D#5'], 'B1')]: st += stack(t, 1.12, n, 82); ho += stack(t, 1.1, n[1:3], 72); bass += [(t + k * E8, .22, b, 84 - 10 * (k % 2)) for k in range(4)]; dr += [(t, .1, 36, 92), (t + B, .1, 37, 78)]; pno += [(t + k * E8 / 2, .3, m(n[(k * 2) % 4]) + 12, 52) for k in range(8)]
    low = [(11.85, 1.95, 'E2', 58)]; solo = [(12.1, .55, 'B3', 70), (12.65, .55, 'E4', 76), (13.2, .6, 'F#4', 84)]
    for t, d, n, b, v in [(13.8, 2.2, ['E3', 'B3', 'E4', 'G#4', 'B4'], 'E2', 102), (16.0, 2.2, ['C#4', 'E4', 'G#4', 'C#5'], 'C#2', 84), (18.2, 2.2, ['A3', 'E4', 'A4', 'C#5'], 'A1', 92), (20.4, .62, ['B3', 'F#4', 'B4', 'D#5'], 'B1', 98)]: st += stack(t, d + .05, n, v); ho += stack(t, d, n[1:4], v - 12); chx += stack(t, d, n[1:4], v - 16); bass += [(t, d, b, v)]; pno += [(t + k * E8, .5, m(n[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]]) + 12, v - 34) for k in range(int(round(d / E8)))]
    tim += [(13.8, 1.4, 'E2', 116), (18.2, 1, 'A2', 96), (24.3, 1.2, 'E2', 116), (26.5, 1.4, 'E2', 118)] + [(20.4 + .07 * i, .1, 'B2', 60 + 5 * i) for i in range(8)]; mel = [(13.8, 1.1, 'G#5'), (14.9, .55, 'B5'), (15.45, .55, 'E6'), (16.0, 1.1, 'E6'), (17.1, .55, 'D#6'), (17.65, .55, 'C#6'), (18.2, 1.1, 'C#6'), (19.3, .55, 'B5'), (19.85, .55, 'A5'), (20.4, .55, 'B5')]
    for t in (21.0, 22.1, 23.2): bass += [(t + k * E8, .2, 'B1', 88 - 12 * (k % 2)) for k in range(4)]; tr += stack(t, 1.12, ['B3', 'F#4', 'A4'], 54 + 14 * int((t - 21) / 1.1)); dr += [(t + k * E8, .05, 42, 48) for k in range(4)]
    for t, n, b in [(24.3, ['E3', 'B3', 'E4', 'G#4'], 'E2'), (25.4, ['A3', 'E4', 'A4', 'C#5'], 'A1'), (25.95, ['B3', 'F#4', 'B4', 'D#5'], 'B1'), (26.5, ['E3', 'B3', 'E4', 'G#4', 'B4', 'E5'], 'E1')]: d = {24.3: 1.1, 25.4: .55, 25.95: .55, 26.5: 1.5}[t]; st += stack(t, d, n, 100); ho += stack(t, d, n[1:4], 92); chx += stack(t, d, n[1:4], 80); bass += [(t, d, b, 104)]
    dr += [(24.3, 1, 49, 84), (26.5, 1, 49, 96), (13.8, 1, 49, 88)] + [(24.3 + k * B, .1, [36, 38][k % 2], 92) for k in range(4)]; mel += [(24.3, .82, 'B5'), (25.12, .28, 'G#5'), (25.4, .55, 'C#6'), (25.95, .55, 'D#6'), (26.5, 1.4, 'E6')]
    A = plays({'bas': dict(prog=32, notes=bass + low), 'vib': dict(prog=11, notes=vib), 'dr': dict(prog=0, notes=dr, drums=True), 'str': dict(prog=48, notes=st), 'mel': dict(prog=48, notes=[(t, d + .03, p, 100) for t, d, p in mel]), 'hrn': dict(prog=60, notes=ho), 'chx': dict(prog=52, notes=chx), 'trm': dict(prog=44, notes=tr), 'pno': dict(prog=0, notes=pno), 'tim': dict(prog=47, notes=tim), 'cel': dict(prog=42, notes=solo)})
    for k, r, w, db in (('bas', .8, .08, 6), ('vib', 2, .25, 3), ('dr', 1, .12, 5), ('str', 3, .32, 2), ('mel', 3, .32, 1), ('hrn', 3, .35, 1), ('chx', 3.4, .4, 1), ('trm', 2.6, .3, 3), ('pno', 2.4, .28, 3), ('tim', 2.6, .3, 2), ('cel', 3, .35, 5)): mu.add(reverb(A[k], r, w), db=db)
    # dial clicks follow the picture: one click each 4 marks
    def sm(a, b, t): x = np.clip((t - a) / (b - a), 0, 1); return x ** 3 * (x * (x * 6 - 15) + 10)
    tt = np.arange(0, 3.7, 1 / 480); an = np.where(tt < 2, -2.35 * sm(.25, 2, tt), np.where(tt < 2.9, -2.35 + 3.25 * sm(2.05, 2.9, tt), .9 - 1.45 * sm(2.98, 3.6, tt))) / 2.2 * 25; last = np.floor(an[0]); lt = -1
    for t, a in zip(tt, np.floor(an)):
        if a != last and t - lt > .028: fx.add(click(1900 + 500 * rs.rand(), .010, .4), t, -12); lt = t
        last = a
    for t in (2.0, 2.9, 3.6): fx.add(clunk(420, .16), t, -13)
    for i in range(8): fx.add(clunk(150 + 8 * i, .4), 3.78 + .07 * i, -13, pan=(-1) ** i * .4)
    fx.add(clunk(74, 1.4), 4.55, -8); c = T(1.6); fx.add(filt(np.sign(np.sin(2 * np.pi * np.cumsum(62 + 14 * np.sin(c * 5)) / SR)) * noise(1.6)[:len(c)], 90, 900) * np.sin(np.pi * c / 1.6) * .35, 4.6, -12); fx.add(riser(1.5, 150, 700), 5.7, -13); fx.add(revcym(1.4), 5.8, -11); fx.add(crash(2.2), 7.2, -14)
    for t in (7.25, 9.45): fx.add(ping(2093, 1.2), t, -15); fx.add(ping(2637, 1.0), t + .12, -18)
    fx.add(whoosh(.35, 300, 3000, .8), 9.1, -13); fx.add(clunk(110, .5), 11.8, -9); fx.add(sub(60, 45, 1.6, 2), 11.8, -12); fx.add(sub(80, 36, 1.5, 6), 13.8, -7); fx.add(whoosh(.5, 300, 4000, .8), 15.55, -12); fx.add(beam(.85), 16.9, -9); fx.add(ping(1319, 1.3), 17.75, -10); fx.add(ping(1976, 1), 18.0, -14); fx.add(whoosh(.45, 300, 4000, .8), 20.6, -11)
    for i in range(20): t = 21.55 + .1375 * i; fx.add(clunk(300 + 9 * i, .13), t, -9, pan=-.4 + .8 * (i % 10) / 10)
    for i in range(48): fx.add(click(2300, .008, .3), 21.0 + i * .065, -19)
    fx.add(clunk(90, 1.0), 24.28, -7); fx.add(sub(80, 34, 1.4, 6), 24.3, -8); fx.add(sub(80, 34, 1.4, 6), 26.5, -8)
    return gate(mu.b, [(0, 1), (11.55, 1), (11.62, 0), (11.8, 0), (11.84, 1), (31, 1)]) * 1.9, fx.b
def boing(p, d=.32): # rubber ball: a plucked membrane with a falling bend
    t = T(d * 1.6); f = 440 * 2 ** ((m(p) - 69) / 12) * (1 + .5 * np.exp(-t * 38)); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + .28 * np.sin(2 * ph) * np.exp(-t * 14)) * env(len(t), .0015, d / 3) * .7 + np.pad(filt(noise(.03), 500, 3500) * np.exp(-T(.03) * 170), (0, len(t) - int(.03 * SR))) * .5
def flap(f=1500): t = T(.06); return (filt(noise(.06), f * .7, f * 3) * np.exp(-t * 130) + .5 * np.sin(2 * np.pi * f * t) * np.exp(-t * 150)) * .9
def dot(): # 120 BPM, C major -> A minor at night -> C major; every dot that lands is a note
    fx = Bus(); mu = Bus(); q = .5; e = .25; pz, mar, cla, hrp, st, vln, bas, dr, glo, pad, hn, chx, pno, tim, cel = ([] for _ in range(15))
    def oom(t, root_, tri, v=62): return [(t, .2, root_, v + 16)] + [(t + k * e, .16, p, v - 6 * (k % 2)) for k in (1, 2, 3) for p in tri]
    # question: a held breath and a curious pizzicato
    for t, r_, tri in [(0, 'C3', ['E4', 'G4']), (1, 'C3', ['E4', 'A4']), (2, 'G2', ['D4', 'G4'])]: pz += oom(t, r_, tri, 60)
    for t, p in [(0, 'G5'), (.5, 'E5'), (.75, 'F5'), (1, 'F#5'), (1.5, 'G5')]: glo += [(t, .4, p, 70)]
    st += stack(0, 2.5, ['G3', 'D4'], 40); dr += [(2 + k * .125, .05, 38, 30 + 9 * k) for k in range(4)]
    # girl: light clarinet over pizzicato
    for t, r_, tri in [(3, 'G2', ['F4', 'B4']), (4, 'C3', ['E4', 'G4']), (5, 'A2', ['E4', 'A4'])]: pz += oom(t, r_, tri, 70)
    cla += [(3.5, .24, 'C6', 86), (4.0, .24, 'E6', 92), (4.25, .24, 'D6', 84), (4.5, .24, 'C6', 86), (4.75, .24, 'G5', 82), (5.0, .24, 'A5', 88), (5.25, .24, 'C6', 86), (5.5, .45, 'D6', 92)]
    dr += [(t, .05, 37, 58) for t in (4.5, 5.5)] + [(3.5 + k * e, .05, 70, 42 + 10 * (k % 2 == 0)) for k in range(18)]
    # plant: harp runs, strings bloom
    for k, p in enumerate(['C4', 'E4', 'G4', 'A4', 'C5', 'E5', 'G5', 'A5', 'C6', 'E6', 'G6', 'A6', 'C7']): hrp += [(5.95 + k * .07, 1.4, p, 62 + 3 * k)]
    for t, r_, n in [(6, 'F2', ['F3', 'C4', 'A4', 'C5']), (7, 'G2', ['G3', 'D4', 'B4', 'D5'])]: st += stack(t, 1.02, n, 82); bas += [(t, .45, r_, 84), (t + .5, .45, r_, 72)]; hrp += [(t + k * e / 2, .5, m(n[[0, 1, 2, 3, 2, 3, 1, 2][k]]) + 12, 54) for k in range(8)]; pz += oom(t, r_, n[2:], 66)
    vln += [(6.0, .75, 'A5', 88), (6.75, .25, 'C6', 86), (7.0, .5, 'B5', 90), (7.5, .5, 'G5', 88)]; dr += [(6 + k * q, .1, [36, 38][k % 2], 70) for k in range(4)]
    # home: warm, full
    for t, r_, n in [(8, 'G2', ['G3', 'B3', 'D4', 'F4']), (8.5, 'C2', ['E3', 'G3', 'C4', 'E4']), (10, 'A1', ['E3', 'A3', 'C4', 'E4']), (11, 'F1', ['F3', 'A3', 'C4', 'F4']), (11.75, 'G1', ['G3', 'B3', 'D4', 'G4'])]:
        d = {8: .5, 8.5: 1.5, 10: 1.0, 11: .75, 11.75: .75}[t]; st += stack(t, d + .04, n, 84); hn += stack(t, d, n[1:3], 74); bas += [(t + k * q, .45, r_, 88 - 8 * (k % 2)) for k in range(max(1, int(d / q)))]; pno += [(t + k * e, .5, m(n[[0, 2, 1, 3][k % 4]]) + 12, 58) for k in range(int(d / e))]
    vln += [(8.5, .5, 'E5', 88), (9.0, .5, 'G5', 90), (9.5, .5, 'C6', 94), (10.0, .75, 'B5', 92), (10.75, .25, 'A5', 86), (11.0, .75, 'A5', 92), (11.75, .7, 'D6', 96)]; dr += [(8.5 + k * q, .1, [36, 38][k % 2], 76) for k in range(8)] + [(8.5 + k * e, .05, 42, 34 + 10 * (k % 2)) for k in range(15)]
    # night: something is missing
    pad += stack(12.6, 3.35, ['A2', 'E3', 'B3'], 58); cel += [(13.0, 1.0, 'A3', 72), (14.0, 1.0, 'C4', 70), (15.0, .9, 'B3', 74)]
    for t in (14, 14.5, 15, 15.5): glo += [(t, .4, 'E6' if t < 15 else 'F6', 56 + 14 * (t - 14))]
    dr += [(15 + k * .0625, .05, 38, 16 + 5 * k) for k in range(9)]
    # the dot lands: full C major
    for t, d, n, b, v in [(16, 2, ['G3', 'C4', 'E4', 'G4', 'C5'], 'C2', 108), (18, 1.5, ['F3', 'C4', 'F4', 'A4'], 'F1', 94), (19.5, .5, ['G3', 'D4', 'G4', 'B4'], 'G1', 98), (20, 1, ['A3', 'E4', 'A4', 'C5'], 'A1', 98), (21, 1, ['G3', 'D4', 'F4', 'B4'], 'G1', 104)]: st += stack(t, d + .04, n, v - 4); hn += stack(t, d, n[1:4], v - 10); chx += stack(t, d, n[1:4], v - 18); bas += [(t + k * e, .22, b, v - 12 * (k % 2)) for k in range(int(d / e))]; pno += [(t + k * e, .4, m(n[[0, 1, 2, 3, 2, 1, 3, 2][k % 8] % len(n)]) + 12, v - 34) for k in range(int(d / e))]
    vln += [(16, .75, 'E6', 104), (16.75, .25, 'D6', 96), (17, .5, 'C6', 98), (17.5, .5, 'G5', 96), (18, .75, 'A5', 98), (18.75, .25, 'C6', 98), (19, .5, 'F6', 102), (19.5, .5, 'D6', 100), (20, .5, 'E6', 102), (20.5, .5, 'C6', 100), (21, .5, 'D6', 104), (21.5, .45, 'G6', 108)]
    tim += [(16, 1.2, 'C2', 118), (18, 1, 'F2', 92), (20, 1, 'A2', 92)] + [(21 + .0833 * i, .1, 'G2', 56 + 5 * i) for i in range(12)]
    dr += [(16, 1, 49, 100), (18, 1, 49, 60), (20, 1, 49, 74)] + [(16 + k * q, .1, [36, 38][k % 2], 98) for k in range(12)] + [(16 + k * e, .05, 42, 44 + 12 * (k % 2)) for k in range(22)]
    # board: tight, mechanical, then resolve
    for t, d, n, b in [(22, 1, ['C4', 'E4', 'G4'], 'C2'), (23, 1, ['A3', 'C4', 'E4'], 'A1'), (24, .5, ['F3', 'A3', 'C4'], 'F1'), (24.5, 1.5, ['G3', 'D4', 'G4', 'B4'], 'G1'), (26, 1.7, ['G3', 'C4', 'E4', 'G4', 'C5'], 'C2')]: st += stack(t, d, n, 86 if t < 26 else 104); hn += stack(t, d, n[:3], 76 if t < 26 else 98); bas += [(t + k * e, .2, b, 92 - 10 * (k % 2)) for k in range(int(d / e))] if t < 26 else [(26, 1.7, b, 108)]; pz += [(t + k * e, .16, m(n[k % 3]) + 12, 70) for k in range(int(min(d, 1.5) / e))]; chx += stack(t, d, n[:3], 60 if t < 26 else 88)
    vln += [(22, .5, 'G5', 94), (22.5, .5, 'C6', 94), (23, .75, 'E6', 98), (23.75, .25, 'D6', 92), (24, .5, 'C6', 94), (24.5, .5, 'B5', 94), (25, .5, 'D6', 96), (25.5, .5, 'G6', 100), (26, 1.6, 'E6', 106)]; dr += [(22, 1, 49, 92), (26, 1.5, 49, 96)] + [(22 + k * q, .1, [36, 38][k % 2], 88) for k in range(8)] + [(22 + k * e, .05, 42, 48) for k in range(16)] + [(26, .1, 36, 104)]; tim += [(22, 1, 'C2', 104), (26, 1.5, 'C2', 116)]; hrp += [(26 + k * .05, 1.3, p, 66) for k, p in enumerate(['C5', 'E5', 'G5', 'C6', 'E6', 'G6', 'C7'])]
    # each landing dot is a marimba note
    L = [(2.5, 'G4', -.35), (2.75, 'A4', -.2), (3.0, 'C5', .45), (3.5, 'E5', .2), (6.0, 'A5', .4), (6.0, 'F4', .2), (8.5, 'E5', .35), (8.5, 'C5', .15), (8.75, 'G5', .25)]
    for t, p, a in L: mar += [(t, .5, p, 112), (t, .5, m(p) + 12, 74)]; fx.add(boing(m(p) - 12), t, -8, pan=a); fx.add(boing(m(p) - 5, .2), t + (.34 if t < 4 or t == 8.75 else .34), -17, pan=a)
    A = plays({'pz': dict(prog=45, notes=pz), 'mar': dict(prog=12, notes=mar), 'cla': dict(prog=71, notes=cla), 'hrp': dict(prog=46, notes=hrp), 'st': dict(prog=48, notes=st), 'vln': dict(prog=48, notes=[(t, d + .03, p, v) for t, d, p, v in vln]), 'bas': dict(prog=33, notes=bas), 'dr': dict(prog=0, notes=dr, drums=True), 'glo': dict(prog=9, notes=glo), 'pad': dict(prog=89, notes=pad), 'hn': dict(prog=60, notes=hn), 'chx': dict(prog=52, notes=chx), 'pno': dict(prog=0, notes=pno), 'tim': dict(prog=47, notes=tim), 'cel': dict(prog=42, notes=cel)})
    for k, r, w, db in (('pz', 1.4, .2, 5), ('mar', 1.4, .2, 5), ('cla', 1.8, .22, 1), ('hrp', 2.6, .3, 3), ('st', 2.8, .3, 1), ('vln', 2.8, .3, 1), ('bas', .8, .06, 4), ('dr', 1, .12, 3), ('glo', 2.2, .3, 1), ('pad', 3, .35, 1), ('hn', 2.8, .32, 0), ('chx', 3.2, .4, 0), ('pno', 2, .25, 2), ('tim', 2.4, .28, 1), ('cel', 2.8, .35, 4)): mu.add(reverb(A[k], r, w), db=db)
    for t, a in ((2.05, -.3), (2.3, -.2), (2.55, .4), (3.05, .2)): fx.add(whoosh(.45, 500, 3500, .9), t, -22, pan=a)
    fx.add(whoosh(.35, 500, 5000, .6), 3.85, -15); fx.add(ping(2093, .8), 4.0, -18); [fx.add(click(1500, .012, .6), t, -13, pan=-.3) for t in (4.52, 5.02)]
    for t in (5.5, 8.0, 12.5, 12.62, 12.75): fx.add(boing('C5', .16), t, -14, pan=.3); fx.add(whoosh(.5, 300, 2500, .5), t, -17)
    for i in range(60): t = 5.98 + 1.1 * rs.rand() ** 1.3; fx.add(filt(noise(.05), 1800, 8000) * np.exp(-T(.05) * 60), t, -21, pan=rs.rand() * 1.4 - .7)
    fx.add(filt(noise(.4), 1500, 7000) * np.sin(np.pi * T(.4)[:int(.4 * SR)] / .4) * .6, 8.0, -15)
    for i in range(21): fx.add(click(1150 + 60 * (i % 5), .014, .7), 9.1 + ((i * 7) % 21) / 21 * 1.1, -15, pan=rs.rand() - .5)
    fx.add(sub(70, 40, 1.0, 5), 13.5, -13); fx.add(clunk(210, .25), 13.5, -14)
    for t in (14, 14.5, 15, 15.5): fx.add(ping(1760, .5), t, -19)
    fx.add(whoosh(.6, 250, 5000, .92), 15.42, -8); fx.add(revcym(1.4), 14.6, -12); fx.add(sub(95, 34, 1.7, 6), 16, -4); fx.add(clunk(118, .7), 16, -6); fx.add(crash(2.4), 16, -15)
    fx.add(beam(1.1), 18.5, -9); fx.add(ping(1568, 1.4), 19.6, -9); fx.add(ping(2093, 1.2), 19.75, -13)
    for i in range(46): t = 19.75 + 1.7 * rs.rand() ** 1.2; fx.add(ping([1047, 1319, 1568, 2093, 2637][rs.randint(5)], .3), t, -25, pan=rs.rand() * 1.6 - .8)
    fx.add(boing('G4', .3), 21.05, -9); fx.add(whoosh(.9, 200, 5000, .95), 21.08, -8); fx.add(sub(80, 34, 1.3, 6), 22, -7)
    for i in range(150): t = 22.1 + .95 * rs.rand(); fx.add(flap(1300 + 900 * rs.rand()), t, -17, pan=rs.rand() * 1.4 - .7)
    fx.add(whoosh(.5, 250, 3000, .85), 22.5, -13); fx.add(clunk(150, .5), 23, -7)
    for j in (0, .25):
        for i in range(34): fx.add(flap(1700 + 500 * (i % 3)), 23.45 + j + i / 34 * .9, -13, pan=-.6 + 1.2 * i / 34)
    fx.add(clunk(190, .4), 24.5, -8); fx.add(sub(80, 34, 1.4, 6), 26, -8); fx.add(ping(2093, 1.4), 26, -15)
    for t, a in ((0, -4), (1, -9), (2, -9)): fx.add(sub(88, 44, .7, 8), t, a - 4)
    mar_ = play(12, [(0, .5, 'C4', 104), (0, .5, 'G4', 96), (1, .5, 'C4', 84), (1.5, .4, 'G4', 80)]); mu.add(reverb(mar_, 1.4, .2), db=4)
    return gate(mu.b, [(0, 1.45), (2.2, 1.35), (2.5, 1), (12.45, 1), (12.7, .8), (15.9, .9), (15.97, 0), (15.995, 0), (16, 1), (31, 1)]) * 1.9, fx.b
def rustle(d=.9, hi=7000): n = int(d * SR); t = np.arange(n) / n; w = np.interp(t, np.linspace(0, 1, 24), .3 + .7 * rs.rand(24)); return filt(noise(d)[:n], 500, hi) * np.sin(np.pi * t) ** .8 * w * 1.1
def book(): # a waltz in D, 3/4 at 120: one page per phrase
    fx = Bus(); mu = Bus(); b = .5; box, qan, gtr, flu, st, vln, bas, hn, chx, tim, dr, clr = ([] for _ in range(12))
    bars = [('D3', ['F#3', 'A3', 'D4']), ('B2', ['F#3', 'B3', 'D4']), ('G2', ['G3', 'B3', 'D4']), ('A2', ['G3', 'C#4', 'E4']), ('D3', ['F#3', 'A3', 'D4']), ('F#2', ['F#3', 'A3', 'C#4']), ('G2', ['G3', 'B3', 'D4']), ('A2', ['A3', 'C#4', 'E4']), ('B2', ['F#3', 'B3', 'D4']), ('E2', ['G3', 'B3', 'E4']), ('A2', ['G3', 'C#4', 'E4']), ('A2', ['A3', 'C#4', 'G4']), ('D3', ['F#3', 'A3', 'D4', 'F#4']), ('G2', ['G3', 'B3', 'D4', 'G4']), ('A2', ['A3', 'C#4', 'E4', 'A4']), ('D3', ['F#3', 'A3', 'D4', 'A4']), ('G2', ['G3', 'B3', 'E4', 'G4']), ('D3', ['F#3', 'A3', 'D4', 'A4'])]
    for i, (r_, n) in enumerate(bars):
        t = i * 1.5; big = i in (12, 13, 14, 15, 16, 17); v = 60 if i < 1 else 74 if not big else 86
        if i < 17: gtr += [(t, 1.3, r_, v + 14)] + [(t + k * b, .4, p, v - 8) for k in (1, 2) for p in n[-3:]]; bas += [(t, 1.2, m(r_) - (12 if m(r_) > 45 else 0), v + 14)]
        if i: st += stack(t, 1.54 if i < 17 else 2.2, n, 52 + 3 * min(i, 9) if not big else 92)
        if big: hn += stack(t, 1.5 if i < 17 else 2.2, n[1:3], 84); chx += stack(t, 1.5 if i < 17 else 2.2, n[1:], 72); dr += [(t, .1, 36, 78)] + [(t + k * b, .1, 42, 40) for k in (1, 2)]
        elif i > 0: dr += [(t + k * b, .05, 70, 40) for k in (0, 1, 2)]
    # music box asks the question, qanun answers for each place
    box += [(t, .7, p, 88) for t, p in [(0, 'A5'), (.5, 'F#5'), (1, 'A5'), (1.5, 'D6'), (2, 'C#6'), (2.5, 'B5'), (3, 'B5'), (3.5, 'G5'), (4, 'B5'), (4.5, 'E6'), (5, 'D6'), (5.5, 'C#6')]]
    q = [(6, .5, 'D5'), (6.5, .25, 'E5'), (6.75, .25, 'F#5'), (7, .5, 'A5'), (7.5, 1, 'C#6'), (8.5, .5, 'A5'), (9, .75, 'B5'), (9.75, .25, 'A5'), (10, .5, 'G5'), (10.5, 1, 'A5'), (11.5, .5, 'E5'), (12, .75, 'F#5'), (12.75, .25, 'G5'), (13, .5, 'F#5'), (13.5, .75, 'E5'), (14.25, .25, 'F#5'), (14.5, .5, 'G5'), (15, 1, 'A5'), (16, .5, 'C#6'), (16.5, .5, 'E6'), (17, .5, 'C#6'), (17.5, .5, 'E6')]
    qan += [(t, d + .2, p, 94) for t, d, p in q if t < 6 or t >= 12] + [(t + .12, .2, p, 52) for t, d, p in q if t >= 12 and d >= .5]; flu += [(t, d, p, 90) for t, d, p in q if t < 12]
    vln += [(18, 1, 'F#6', 104), (19, .5, 'E6', 98), (19.5, 1, 'D6', 102), (20.5, .5, 'G6', 104), (21, 1, 'E6', 102), (22, .5, 'C#6', 98), (22.5, 1, 'A6', 108), (23.5, .5, 'F#6', 100), (24, .75, 'G6', 104), (24.75, .25, 'F#6', 98), (25, .5, 'E6', 100), (25.5, 2.1, 'D6', 108)]; box += [(25.5 + k * .125, .9, p, 78) for k, p in enumerate(['D5', 'F#5', 'A5', 'D6', 'F#6', 'A6', 'D7'])]
    tim += [(18, 1.2, 'D2', 108), (22.5, 1.2, 'D2', 112), (25.5, 1.6, 'D2', 114)] + [(17.4 + .075 * i, .1, 'A2', 40 + 7 * i) for i in range(8)] + [(21.9 + .075 * i, .1, 'A2', 44 + 7 * i) for i in range(8)]; dr += [(18, 1, 49, 82), (22.5, 1, 49, 92), (25.5, 1.4, 49, 84)]
    A = plays({'box': dict(prog=10, notes=box), 'qan': dict(prog=15, notes=qan), 'gtr': dict(prog=24, notes=gtr), 'flu': dict(prog=73, notes=flu), 'st': dict(prog=48, notes=st), 'vln': dict(prog=48, notes=[(t, d + .03, p, v) for t, d, p, v in vln]), 'bas': dict(prog=32, notes=bas), 'hn': dict(prog=60, notes=hn), 'chx': dict(prog=52, notes=chx), 'tim': dict(prog=47, notes=tim), 'dr': dict(prog=0, notes=dr, drums=True)})
    for k, r, w, db in (('box', 2.4, .3, 5), ('qan', 1.8, .22, 4), ('gtr', 1.6, .18, 5), ('flu', 2.4, .28, 1), ('st', 3, .32, 2), ('vln', 3, .32, 1), ('bas', 1, .08, 4), ('hn', 3, .34, 0), ('chx', 3.4, .4, 0), ('tim', 2.6, .3, 1), ('dr', 1.2, .15, 0)): mu.add(reverb(A[k], r, w), db=db)
    for a, e in [(1.0, 2.25), (6.5, 7.5), (11, 12), (15.5, 16.5), (21.5, 22.5)]:
        fx.add(rustle(e - a, 6000), a, -9); fx.add(whoosh(e - a, 200, 2500, .7), a, -14); fx.add(thud(.35, 60, 700), e - .02, -10); fx.add(filt(noise(.08), 1200, 6000) * np.exp(-T(.08) * 60), e, -12)
        for i in range(9): fx.add(filt(noise(.04), 1500, 7000) * np.exp(-T(.04) * 90), a + (e - a) * (.35 + .6 * rs.rand()), -15, pan=rs.rand() - .5)
    for i in range(26): fx.add(click(2100 + 300 * (i % 2), .01, .4), 2.1 + 1.8 * (i / 26) ** 1.5, -17)
    fx.add(ping(1175, 1.4), 4.0, -15); fx.add(ping(1175, 1.4), 4.5, -17)
    for t in (7.85, 7.92, 12.35, 12.42, 12.49): fx.add(click(1500, .012, .5), t, -13)
    fx.add(whoosh(.5, 300, 3500, .8), 17.4, -12); fx.add(clunk(230, .3), 18.0, -9); fx.add(beam(1.0), 19.5, -9); fx.add(ping(1175, 1.3), 20.5, -10); fx.add(ping(1760, 1.1), 20.62, -13)
    for t in (20.55, 20.6, 20.75, 20.9, 21.0): fx.add(click(1300, .014, .6), t, -13)
    fx.add(sub(80, 36, 1.3, 6), 22.5, -9); fx.add(sub(80, 36, 1.4, 6), 25.5, -10)
    return gate(mu.b, [(0, 1.35), (2, 1.2), (4, 1), (31, 1)]) * 1.9, fx.b
def crowd(d, pts, lo=250, hi=2600): # many voices: slow band-passed noise with its own breathing
    n = int(d * SR); t = np.arange(n) / SR; x = np.stack([filt(noise(d), lo * q, hi * q) * (.7 + .3 * np.interp(t, np.linspace(0, d, int(d * 5) + 2), rs.rand(int(d * 5) + 2))) for q in (.8, 1.1)], 1); return x * np.interp(t, [a for a, _ in pts], [b for _, b in pts])[:, None]
def heart(): return np.concatenate([sub(74, 42, .22, 14), np.zeros(int(.02 * SR))])
def net(): # 120 BPM: the match stops dead at 2.2, comes back for the goal at 16.4 and ends as a stadium anthem in D
    fx = Bus(); mu = Bus(); lo, pno, ost, tai, br, hn, st, bas, dr, chx, tpt = ([] for _ in range(11))
    lo += stack(0, 2.15, ['D2', 'A2', 'D3'], 84); st += stack(0, 2.15, ['D4', 'F4', 'A4', 'E5'], 74); tai += [(t, .2, 'D2', v) for t, v in ((0, 118), (.75, 86), (1, 104), (1.5, 88), (1.75, 98), (2, 112))]
    pno += [(t, 1.4, p, v) for t, p, v in ((3, 'D4', 66), (3.5, 'F4', 60), (4, 'A4', 66), (4.5, 'G4', 58), (5, 'F4', 64), (5.5, 'E4', 58))] + [(3, 1.8, 'D3', 60), (5, 1.4, 'A#2', 62)]; st += stack(4, 2.1, ['D3', 'F3', 'A3'], 46)
    P = [(6, 'D3', ['D4', 'F4', 'A4']), (7, 'A#2', ['D4', 'F4', 'A#4']), (8, 'F2', ['C4', 'F4', 'A4']), (9, 'C3', ['C4', 'E4', 'G4']), (10, 'D3', ['D4', 'F4', 'A4']), (11, 'A#2', ['D4', 'F4', 'A#4'])]
    for i, (t, r_, n) in enumerate(P): ost += [(t + .125 * k, .1, n[[0, 1, 2, 1, 0, 2, 1, 2][k]], 66 + 5 * i + (12 if k % 4 == 0 else 0)) for k in range(8)]; bas += [(t + .25 * k, .2, m(r_) - 12 if m(r_) > 45 else r_, 86 + 3 * i) for k in range(4)]; tai += [(t, .2, 'D2', 92 + 3 * i), (t + .75, .2, 'D2', 74 + 3 * i)]; st += stack(t, 1.02, n, 48 + 5 * i)
    hn += stack(9.6, 1.4, ['D3', 'A3', 'D4'], 104); br += stack(12, 1.0, ['A3', 'C#4', 'E4', 'A4'], 104) + stack(13, 1.45, ['A3', 'D4', 'E4', 'A4'], 96); bas += [(12 + .25 * k, .2, 'A1' if k % 2 == 0 else 'A2', 104) for k in range(10)]; ost += [(12 + .125 * k, .1, ['A4', 'E5', 'C#5', 'E5'][k % 4], 80 + k) for k in range(20)]; dr += [(12.5 + .125 * i, .05, 38, 44 + 4 * i) for i in range(16)] + [(12, 1, 49, 88)]
    st += stack(14.5, 1.95, ['A3', 'E4', 'A4', 'B4'], 58) # the ball in the air
    A4 = [('D', 'maj'), ('A', 'maj'), ('B', 'min'), ('G', 'maj')]; seq = [(16.5, 'D', 'maj'), (17.5, 'G', 'maj'), (18.5, 'D', 'maj'), (19.5, 'G', 'maj'), (20.5, 'A', 'maj'), (21.5, 'D', 'maj'), (22.5, 'A', 'maj'), (23.5, 'B', 'min'), (24.5, 'G', 'maj'), (25.5, 'A', 'maj'), (26.5, 'D', 'maj')]
    for t, r_, q in seq:
        L = 1 if t < 26 else 1.4; c = ch(r_, q, 3); br += stack(t, L, [x + 12 if x < 50 else x for x in c], 100); st += stack(t, L + .03, [x + 12 for x in c], 86); chx += stack(t, L, [x + 12 for x in c], 84); b0 = m(f'{r_}2') - (12 if r_ in 'GAB' else 0); bas += [(t + .25 * k, .22, b0, 106) for k in range(4 if L == 1 else 1)]
        if L == 1: dr += [(t, .1, 36, 112), (t + .25, .1, 36, 104), (t + .5, .1, 39, 112), (t + .5, .1, 38, 84)] + [(t + .25 * k, .05, 42, 46) for k in range(4)]
    tpt += [(16.5, .5, 'A5', 108), (17, .25, 'F#5', 100), (17.25, .25, 'A5', 100), (17.5, .75, 'B5', 108), (18.25, .25, 'A5', 98), (18.5, .5, 'F#5', 104), (19, .5, 'D5', 100), (19.5, .5, 'G5', 104), (20, .5, 'B5', 104), (20.5, .9, 'C#6', 110), (21.5, .5, 'D6', 112), (22, .5, 'A5', 104), (22.5, .75, 'C#6', 108), (23.25, .25, 'B5', 100), (23.5, .5, 'B5', 104), (24, .5, 'F#5', 100), (24.5, .5, 'G5', 104), (25, .5, 'B5', 104), (25.5, .5, 'A5', 106), (26, .5, 'C#6', 110), (26.5, 1.4, 'D6', 114)]
    dr += [(t, 1.2, 49, v) for t, v in ((16.5, 108), (18.5, 90), (21.5, 104), (26.5, 108))]; tai += [(16.5, .5, 'D2', 124), (21.5, .5, 'D2', 118), (26.5, .8, 'D2', 122)]
    A = plays({'lo': dict(prog=43, notes=lo), 'pno': dict(prog=0, notes=pno), 'ost': dict(prog=45, notes=ost), 'tai': dict(prog=116, notes=tai), 'br': dict(prog=61, notes=br), 'hn': dict(prog=60, notes=hn), 'st': dict(prog=48, notes=st), 'bas': dict(prog=38, notes=bas), 'dr': dict(prog=16, notes=dr, drums=True), 'chx': dict(prog=52, notes=chx), 'tpt': dict(prog=56, notes=tpt)})
    for k, r, w, db in (('lo', 2, .25, 4), ('pno', 3, .4, 5), ('ost', 1.6, .22, 6), ('tai', 2.4, .3, 3), ('br', 2.4, .28, 0), ('hn', 3, .34, 3), ('st', 3, .32, 1), ('bas', 1, .06, 2), ('dr', 1.6, .2, 3), ('chx', 3.2, .4, 0), ('tpt', 2.4, .3, 2)): mu.add(reverb(A[k], r, w), db=db)
    fx.add(crowd(2.22, [(0, .5), (1.4, .8), (2.18, 1.25), (2.2, 0)]), 0, -6)
    for t in (.1, .9, 1.7): fx.add(heart(), t, -8)
    for k in range(5): fx.add(filt(np.sign(np.sin(2 * np.pi * (90 + 60 * k) * T(.03))), 300, 5000) * .5, 2.2 + .045 * k, -14)
    fx.add(sub(60, 32, .7), 2.22, -9)
    for k in range(14): fx.add(click(1500, .01, .5), 2.75 + .25 * k, -21)
    fx.add(crowd(2.6, [(0, 0), (.4, .35), (1.4, .28), (2.6, 0)], 200, 900), 3.4, -17); fx.add(whoosh(2.4, 200, 2600, .7), 6.6, -13); fx.add(whoosh(.7, 300, 4000, .85), 8.95, -9); fx.add(clunk(150, .5), 9.6, -5); fx.add(thud(.6, 45, 900), 9.6, -6); fx.add(clunk(260, .2), 10.15, -13)
    fx.add(beam(1.0), 11.0, -8); fx.add(ping(1175, 1.3), 12.0, -9); fx.add(ping(1760, 1.1), 12.12, -12); fx.add(whoosh(1.7, 250, 5000, .85), 12.6, -8); fx.add(riser(1.9, 120, 480), 12.55, -13); fx.add(ping(1568, .8), 13.4, -13)
    fx.add(crowd(2.05, [(0, .25), (1.2, .6), (1.88, 1.1), (1.92, .2), (2.05, .2)]), 14.5, -8)
    for t in (14.5, 15.1, 15.65, 16.1): fx.add(heart(), t, -6)
    n_ = int(.4 * SR); fx.add(filt(noise(.4), 1800, 9000) * np.exp(-np.arange(n_) / SR * 11) * np.minimum(1, np.arange(n_) / SR * 60), 16.38, -6); fx.add(thud(.4, 60, 1200), 16.36, -4)
    fx.add(crowd(11.6, [(0, .2), (.25, 1.5), (2.4, 1.2), (4.6, .9), (5.4, .45), (10, .3), (11.6, .15)], 280, 3000), 16.4, -8); fx.add(sub(80, 34, 1.4, 6), 16.5, -7); fx.add(whoosh(.35, 400, 5000, .7), 21.2, -10); fx.add(boing(m('D4')), 21.95, -10); fx.add(boing(m('A4')), 22.58, -11)
    for a, e in ((22.6, 23.55), (23.75, 24.7)): fx.add(filt(noise(e - a), 900, 5000) * np.sin(np.linspace(0, np.pi, int((e - a) * SR))) ** .6 * .5, a, -17)
    return gate(mu.b, [(0, 1.1), (2.18, 1.1), (2.21, 0), (2.9, 0), (2.95, 2.0), (5.8, 1.7), (6.2, 1.15), (14.4, .95), (16.3, .9), (16.5, 1), (31, 1)]) * 1.5, fx.b
def maze(): # 120 BPM: tiptoe in A minor between the hedges, then the view opens in A major
    fx = Bus(); mu = Bus(); piz, bsn, cel, bas, hrp, st, flu, hn, chx, tim, dr, vln, mrb = ([] for _ in range(13))
    prog = [('A', 'min'), ('A', 'min'), ('D', 'min'), ('E', 'dom'), ('A', 'min'), ('F', 'maj'), ('D', 'min'), ('E', 'dom'), ('A', 'min'), ('F', 'maj'), ('E', 'dom')]
    for i, (r_, q) in enumerate(prog):
        t = i * 1.0; c = ch(r_, q, 4); v = 66 + 2 * i; piz += [(t + .25, .15, p, v) for p in c[:3]] + [(t + .75, .15, p, v - 6) for p in c[:3]]; b0 = m(f'{r_}2'); bas += [(t, .2, b0, v + 18), (t + .5, .2, b0 + 7 if q != 'dom' else b0 + 4, v + 10)]; mrb += [(t + .125 * k, .1, c[[0, 1, 2, 1, 2, 1, 0, 1][k]] + 12, 34 + 3 * i) for k in range(8)] if i >= 3 else []; dr += [(t + .5 * k, .05, 70, 40 + i) for k in (0, 1)] + ([(t + .25 * k, .05, 42, 26 + i) for k in range(4)] if i > 3 else [])
    bsn += [(t, d, p, 98) for t, d, p in [(0, .22, 'A3'), (.25, .22, 'C4'), (.5, .22, 'E4'), (.75, .22, 'D#4'), (1, .45, 'E4'), (1.5, .22, 'C4'), (1.75, .22, 'B3'), (2, .22, 'D4'), (2.25, .22, 'F4'), (2.5, .22, 'A4'), (2.75, .22, 'G#4'), (3, .8, 'E4'), (4, .22, 'A3'), (4.25, .22, 'C4'), (4.5, .22, 'E4'), (4.75, .22, 'A4'), (5, .22, 'G4'), (5.25, .22, 'F4'), (5.5, .45, 'C4'), (6, .22, 'D4'), (6.25, .22, 'F4'), (6.5, .22, 'A4'), (6.75, .22, 'D5'), (7, .45, 'B4'), (7.5, .4, 'G#4'), (8, .22, 'C5'), (8.25, .22, 'A4'), (8.5, .22, 'E4'), (8.75, .22, 'A4')]]
    hrp += [(11 + .0625 * k, .9, p, 60 + 2 * k) for k, p in enumerate(['E3', 'G#3', 'B3', 'D4', 'E4', 'G#4', 'B4', 'D5', 'E5', 'G#5', 'B5', 'D6', 'E6', 'G#6'])]
    H = [(12, 'A', 'maj'), (13, 'F#', 'min'), (14, 'D', 'maj'), (15, 'E', 'maj'), (16.5, 'A', 'maj'), (17.5, 'E', 'maj'), (18.5, 'F#', 'min'), (19.5, 'D', 'maj'), (20.5, 'E', 'maj'), (21.5, 'A', 'maj'), (22.5, 'F#', 'min'), (23.5, 'D', 'maj'), (24.5, 'E', 'maj'), (25.5, 'D', 'maj'), (26.5, 'A', 'maj')]
    for i, (t, r_, q) in enumerate(H):
        L = (H[i + 1][0] - t) if i < len(H) - 1 else 1.4; c = ch(r_, q, 3); up = [x + 12 for x in c]; big = t >= 16.5; st += stack(t, L + .04, up + [c[0]], 82 if big else 62); b0 = m(f'{r_}2') - (12 if r_ in ('A', 'F#') else 0); bas += [(t, L * .95, b0, 98)]; hrp += [(t + .25 * k, .6, (up + [up[0] + 12, up[1] + 12])[[0, 1, 2, 3, 4, 3, 2, 1][k % 8]], 74) for k in range(int(L / .25))]
        if big: hn += stack(t, L, c, 82); chx += stack(t, L, up, 66); dr += ([(t, .1, 36, 90), (t + .5, .1, 36, 74)] + [(t + .25 * k, .05, 42, 38) for k in range(4)] if L == 1 else [])
    flu += [(12, .5, 'E5', 92), (12.5, .5, 'A5', 96), (13, .75, 'C#6', 98), (13.75, .25, 'B5', 90), (14, .5, 'A5', 94), (14.5, .5, 'F#5', 90), (15, 1.4, 'G#5', 94)]
    vln += [(16.5, .75, 'C#6', 104), (17.25, .25, 'D6', 98), (17.5, .5, 'E6', 104), (18, .5, 'B5', 100), (18.5, .5, 'C#6', 102), (19, .5, 'A5', 98), (19.5, .75, 'F#6', 108), (20.25, .25, 'E6', 100), (20.5, .9, 'E6', 104), (21.5, .5, 'A6', 110), (22, .5, 'E6', 102), (22.5, .5, 'F#6', 104), (23, .5, 'C#6', 100), (23.5, .75, 'D6', 104), (24.25, .25, 'C#6', 98), (24.5, .5, 'B5', 102), (25, .5, 'E6', 104), (25.5, .5, 'F#6', 106), (26, .5, 'E6', 102), (26.5, 1.4, 'C#6', 108)]
    cel += [(16.5 + .0833 * k, .8, p, 74) for k, p in enumerate(['A5', 'C#6', 'E6', 'A6', 'C#7'])] + [(26.5 + .1 * k, .9, p, 76) for k, p in enumerate(['A5', 'C#6', 'E6', 'A6'])]
    tim += [(16.5, 1, 'A2', 110), (21.5, 1, 'A2', 112), (26.5, 1.2, 'A2', 112)] + [(15.9 + .075 * i, .1, 'E2', 44 + 7 * i) for i in range(8)] + [(20.9 + .075 * i, .1, 'E2', 44 + 7 * i) for i in range(8)]; dr += [(16.5, 1, 49, 86), (21.5, 1, 49, 90), (26.5, 1.3, 49, 84)]
    A = plays({'piz': dict(prog=45, notes=piz), 'bsn': dict(prog=70, notes=bsn), 'mrb': dict(prog=12, notes=mrb), 'cel': dict(prog=8, notes=cel), 'bas': dict(prog=32, notes=bas), 'hrp': dict(prog=46, notes=hrp), 'st': dict(prog=48, notes=st), 'flu': dict(prog=73, notes=flu), 'hn': dict(prog=60, notes=hn), 'chx': dict(prog=52, notes=chx), 'tim': dict(prog=47, notes=tim), 'dr': dict(prog=0, notes=dr, drums=True), 'vln': dict(prog=48, notes=[(t, d + .03, p, v) for t, d, p, v in vln])})
    for k, r, w, db in (('piz', 1.4, .18, 7), ('bsn', 1.4, .18, 6), ('mrb', 1.6, .2, 3), ('cel', 2.6, .34, 3), ('bas', 1, .08, 5), ('hrp', 2.4, .28, 5), ('st', 3, .32, 2), ('flu', 2.6, .3, 3), ('hn', 3, .34, 1), ('chx', 3.4, .4, 0), ('tim', 2.6, .3, 1), ('dr', 1.2, .15, 1), ('vln', 3, .32, 2)): mu.add(reverb(A[k], r, w), db=db)
    for k in range(12): fx.add(filt(noise(.09), 500, 3500) * np.exp(-T(.09) * 45), .1 + .27 * k, -17 - .5 * k, pan=.15 * (-1) ** k) # steps on gravel
    fx.add(filt(noise(11.0), 300, 1800)[:, None].repeat(2, 1) * np.linspace(.15, .5, int(11 * SR))[:, None], 0, -30); fx.add(whoosh(4.5, 180, 1800, .6), 4.0, -16)
    for t, f in ((9.14, 196), (9.9, 185), (10.02, 175)): fx.add(filt(np.sign(np.sin(2 * np.pi * f * T(.17))) * np.exp(-T(.17) * 9), 120, 2200) * .6, t, -12); fx.add(thud(.2, 70, 900), t, -13)
    fx.add(whoosh(.9, 250, 4500, .7), 10.95, -8); fx.add(whoosh(.9, 250, 3000, .7), 14.0, -13); fx.add(clunk(240, .3), 14.95, -8); fx.add(beam(1.0), 15.5, -8); fx.add(ping(1109, 1.3), 16.5, -9); fx.add(ping(1661, 1.1), 16.62, -12)
    n_ = int(2.6 * SR); rum = (filt(noise(2.6), 40, 260) * 1.2 + filt(noise(2.6), 1200, 5000) * .16) * np.sin(np.linspace(0, np.pi, n_)) ** .8; fx.add(rum, 16.75, -9); fx.add(whoosh(.4, 300, 4000, .8), 21.2, -12); fx.add(thud(.4, 50, 900), 22.0, -8)
    for t in (22.42, 22.92, 23.52):
        fx.add(thud(.25, 80, 1100), t, -10)
        for k in range(5): fx.add(click(3200 + 500 * rs.rand(), .02, .7), t + .03 * k + .02 * rs.rand(), -16 - k)
    return gate(mu.b, [(0, 1.1), (10.9, 1.15), (12, 1.05), (16.4, 1.12), (31, 1.12)]) * 1.8, fx.b
def lift(): # 120 BPM elevator bossa in F: the tune stops at every floor, one step higher each time; on the roof it becomes a big band
    fx = Bus(); mu = Bus(); gtr, bas, vib, flu, shk, dr, br, st, pno, tpt, tim = ([] for _ in range(11)); B = .5
    prog = [(0, 'F', 'maj7'), (2, 'D', 'min7'), (4, 'G', 'min7'), (5, 'C', 'dom'), (6, 'G', 'maj7'), (8, 'A', 'min7'), (9, 'D', 'dom'), (10, 'A', 'maj7'), (12, 'E', 'dom')]
    for i, (t, r_, q) in enumerate(prog):
        L = (prog[i + 1][0] - t) if i < len(prog) - 1 else 1.1; c = ch(r_, q, 3); c = [x + 12 if x < 54 else x for x in c]; b0 = m(f'{r_}2') - (12 if r_ in 'GAB' else 0)
        for k in range(int(round(L / .25))):
            a = k % 8
            if a in (0, 3, 4, 6): gtr += [(t + .25 * k, .2, p, 74 if a in (0, 4) else 62) for p in c[-3:]]
            if a in (0, 3, 4, 7): bas.append((t + .25 * k, .24, b0 if a in (0, 7) else b0 + 7, 98))
            shk.append((t + .25 * k, .05, 70, 50 if k % 2 == 0 else 34))
            if a in (0, 3, 6): shk.append((t + .25 * k, .05, 37, 58))
    M0 = [(.0, .5, 'C5'), (.5, .25, 'A4'), (.75, .5, 'C5'), (1.25, .75, 'E5'), (2, .5, 'D5'), (2.5, .25, 'C5'), (2.75, .5, 'D5'), (3.25, .75, 'F5'), (4, .25, 'G5'), (4.25, .25, 'F5'), (4.5, .5, 'D5'), (5, .25, 'E5'), (5.25, .25, 'G5'), (5.5, .5, 'A#5')]
    vib += [(t, d, p, 92) for t, d, p in M0] + [(6 + t, d, m(p) + 2, 94) for t, d, p in M0 if t < 4] + [(10 + t, d, m(p) + 4, 96) for t, d, p in M0 if t < 2]; flu += [(6 + t, d, m(p) + 14, 62) for t, d, p in M0 if t < 4] + [(10 + t, d, m(p) + 16, 66) for t, d, p in M0 if t < 2]
    vib += [(12 + .125 * k, .3, p, 72 + 3 * k) for k, p in enumerate(['E4', 'G#4', 'B4', 'D5', 'E5', 'G#5', 'B5', 'D6'])]
    H = [(13.5, 'A', 'maj'), (14.5, 'D', 'maj'), (15.5, 'E', 'maj'), (16.5, 'A', 'maj'), (17.5, 'F#', 'min'), (18.5, 'D', 'maj'), (19.5, 'E', 'maj'), (20.5, 'E', 'dom'), (21.5, 'A', 'maj'), (22.5, 'F#', 'min'), (23.5, 'D', 'maj'), (24.5, 'E', 'maj'), (25.5, 'D', 'maj'), (26.5, 'A', 'maj')]
    for i, (t, r_, q) in enumerate(H):
        L = 1.0 if i < len(H) - 1 else 1.4; c = [x + 12 if x < 55 else x for x in ch(r_, q, 3)]; b0 = m(f'{r_}2') - (12 if r_ in ('A', 'F#') else 0); full = t >= 16.5; st += stack(t, L + .03, [x + 12 for x in c[:3]], 78 if full else 60)
        w = [b0, b0 + 4 if q != 'min' else b0 + 3, b0 + 7, b0 + 9 if q != 'min' else b0 + 10]; bas += [(t + .25 * k, .23, w[k], 104) for k in range(4)] if L == 1 else [(t, 1.3, b0, 110)]
        if full: br += [(t, .22, p, 104) for p in c] + ([(t + .375, .12, p, 92) for p in c] + [(t + .75, .2, p, 98) for p in c] if L == 1 else [(t, 1.3, p, 104) for p in c])
        if L == 1: pno += [(t + a, .18, p + 12, 74) for a in (.25, .625) for p in c]; dr += [(t, .1, 36, 104), (t + .5, .1, 36, 96), (t + .25, .1, 38, 88), (t + .75, .1, 38, 92)] + [(t + x, .05, 51, 62 if x in (0, .5) else 48) for x in (0, .25, .4167, .5, .75, .9167)]
    tpt += [(t, d, p, v) for t, d, p, v in [(13.5, .5, 'E5', 88), (14, .5, 'C#5', 84), (14.5, .75, 'F#5', 92), (15.25, .25, 'A5', 90), (15.5, .95, 'B5', 98), (16.5, .5, 'C#6', 108), (17, .25, 'A5', 98), (17.25, .25, 'C#6', 100), (17.5, .5, 'A5', 102), (18, .5, 'F#5', 98), (18.5, .5, 'F#5', 100), (19, .25, 'A5', 100), (19.25, .25, 'D6', 104), (19.5, .75, 'B5', 104), (20.25, .25, 'G#5', 96), (20.5, .9, 'E6', 110), (21.5, .5, 'C#6', 108), (22, .5, 'A5', 100), (22.5, .5, 'F#5', 98), (23, .5, 'C#6', 104), (23.5, .5, 'D6', 106), (24, .5, 'A5', 100), (24.5, .5, 'B5', 104), (25, .5, 'G#5', 100), (25.5, .5, 'F#5', 102), (26, .5, 'A5', 104), (26.5, 1.4, 'A5', 108)]]
    dr += [(13.5, 1, 49, 80), (16.5, 1.2, 49, 100), (21.5, 1, 49, 94), (26.5, 1.3, 49, 100)] + [(16.0 + .0625 * i, .05, 38, 46 + 6 * i) for i in range(8)] + [(21.0 + .0625 * i, .05, 38, 46 + 6 * i) for i in range(8)]; vib += [(16.5 + .083 * k, .8, p, 80) for k, p in enumerate(['A5', 'C#6', 'E6', 'A6'])] + [(26.5 + .083 * k, .9, p, 80) for k, p in enumerate(['A5', 'C#6', 'E6', 'A6'])]
    A = plays({'gtr': dict(prog=24, notes=gtr), 'bas': dict(prog=32, notes=bas), 'vib': dict(prog=11, notes=vib), 'flu': dict(prog=73, notes=flu), 'shk': dict(prog=0, notes=shk, drums=True), 'dr': dict(prog=0, notes=dr, drums=True), 'br': dict(prog=61, notes=br), 'st': dict(prog=48, notes=st), 'pno': dict(prog=0, notes=pno), 'tpt': dict(prog=56, notes=tpt)})
    for k, r, w, db in (('gtr', 1.4, .16, 7), ('bas', 1, .06, 6), ('vib', 2.2, .24, 6), ('flu', 2.2, .26, 3), ('shk', 1, .1, 3), ('dr', 1.3, .14, 3), ('br', 1.8, .22, 1), ('st', 2.8, .3, 2), ('pno', 1.6, .18, 3), ('tpt', 2, .24, 3)): mu.add(reverb(A[k], r, w), db=db)
    def door(t, d=.5): fx.add(filt(noise(d), 180, 1500) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** .6, t, -14); fx.add(thud(.18, 60, 900), t + d - .03, -13)
    for t, f in ((1.0, 1047), (5.4, 1175), (9.05, 1319), (12.95, 1760)): fx.add(ping(f, 1.0), t, -8); fx.add(ping(f * .75, 1.1), t + .16, -10)
    for a, b, c, d in ((1.15, 1.65, 4.05, 4.5), (5.55, 6.0, 7.7, 8.15), (9.2, 9.65, 11.35, 11.8), (13.1, 13.65, 99, 100)): door(a, b - a); (c < 28) and door(c, d - c)
    for a, b in ((4.55, 5.4), (8.2, 9.05), (11.85, 12.95)): n_ = int((b - a) * SR); fx.add((np.sin(2 * np.pi * np.cumsum(np.interp(np.arange(n_), [0, n_ * .3, n_ * .7, n_], [55, 110, 110, 60])) / SR) * .6 + filt(noise(b - a), 90, 500)[:n_] * .5) * np.sin(np.linspace(0, np.pi, n_)) ** .5, a, -13)
    fx.add(whoosh(.8, 300, 4500, .7), 13.5, -12); fx.add(clunk(230, .3), 15.0, -10); fx.add(beam(.9), 15.6, -8); fx.add(ping(1109, 1.3), 16.5, -9); fx.add(ping(1661, 1.1), 16.62, -12); fx.add(whoosh(1.3, 250, 3500, .6), 16.8, -11)
    for t, f in ((18.0, 'E5'), (18.45, 'A5'), (18.9, 'C#6')): fx.add(boing(m(f)), t, -9); fx.add(ping(440 * 2 ** ((m(f) - 57) / 12), .7), t + .12, -14)
    door(21.05, .45); door(21.58, .45)
    for t, f in ((22.7, 1319), (23.4, 1760)): fx.add(click(1100, .02, .6), t, -8); fx.add(ping(f, 1.1), t + .03, -9)
    return gate(mu.b, [(0, 1.1), (12.9, 1.05), (13.5, .95), (16.4, 1), (31, 1)]) * 1.8, fx.b
def falcon(): # 120 BPM film score in D minor: held breath, a galloping string ostinato over Homs, the stoop, one hit on the dish, D major when the signal finds its tower
    fx = Bus(); mu = Bus(); ost, low, hrn, chr_, ney, tai, trm, sol, harp, tb = ([] for _ in range(10)); sec = lambda t, L, c, v: stack(t, L, c, v)
    low += [(0, 3.45, 'D1', 96), (0, 3.45, 'D2', 84)]; trm += [(0, 3.45, p, 52) for p in ('A3', 'D4')] + [(1.5, 1.95, 'F4', 58), (2.5, .95, 'A4', 70)]; tai += [(t, .3, 41, v) for t, v in ((0, 100), (.25, 60), (2.0, 92), (2.25, 58), (3.0, 78), (3.25, 92))]
    H = [(3.5, 'D', 'min'), (5, 'A#', 'maj'), (6.5, 'C', 'maj'), (8, 'G', 'min'), (9.5, 'D', 'min'), (10.5, 'A#', 'maj'), (11.25, 'A', 'maj')]
    for i, (t, r_, q) in enumerate(H):
        L = (H[i + 1][0] if i < len(H) - 1 else 12) - t; c = ch(r_, q, 3); c = [x + 12 if x < 55 else x for x in c]; b0 = m(f'{r_}2') - (12 if r_ in ('A#', 'A', 'G') else 0); low += [(t, L, b0, 100), (t, L, b0 + 12, 74)]; big = t >= 8
        pat = [0, 0, 1, 0, 2, 0, 1, 0]
        for k in range(int(round(L / .125))):
            if k % 4 == 3 and not big: continue
            ost.append((t + .125 * k, .1, c[pat[k % 8]] + (12 if big and k % 2 == 0 else 0), 96 if k % 4 == 0 else 74))
        hrn += sec(t, L, c, 70 if not big else 58); big and chr_.extend(sec(t, L, [x + 12 for x in c], 78))
    for k in range(17): t = 3.5 + .5 * k; tai += [(t, .3, 41 if k % 2 == 0 else 43, 106 if k % 2 == 0 else 84), (t + .25, .2, 45, 62)] + ([(t + .375, .2, 45, 70)] if k % 4 == 3 else [])
    tb += [(t, d, p, v) for t, d, p, v in ((3.5, 1.0, 'D4', 96), (4.5, .5, 'A3', 88), (5.0, 1.0, 'F4', 98), (6.0, .5, 'D4', 90), (6.5, 1.4, 'G4', 102))]
    ney += [(t, d, p, v) for t, d, p, v in ((8.0, .75, 'D5', 92), (8.75, .25, 'E5', 82), (9.0, .5, 'F5', 92), (9.5, .75, 'E5', 94), (10.25, .25, 'D5', 84), (10.5, .5, 'F5', 94), (11.0, .25, 'E5', 86), (11.25, .75, 'C#5', 96))]
    # stoop
    trm += [(12 + .25 * k, .27, p, 66 + 5 * k) for k, p in enumerate(['A5', 'G5', 'F5', 'E5', 'D5', 'C5', 'A#4', 'A4', 'G4'])] + [(12 + .25 * k, .27, m(p) - 12, 62 + 5 * k) for k, p in enumerate(['A5', 'G5', 'F5', 'E5', 'D5', 'C5', 'A#4', 'A4', 'G4'])]; low += [(12, 2.3, 'A1', 100)]
    tai += [(12 + .25 * k, .2, 43, 58 + 5 * k) for k in range(5)] + [(13.25 + .125 * k, .1, 43, 74 + 5 * k) for k in range(8)]
    # landing, the look
    low += [(15.5, 2.95, 'D1', 116), (15.5, 2.95, 'D2', 104)]; hrn += sec(15.5, 2.2, ['D3', 'A3', 'D4', 'F4'], 100); tai += [(15.5, .8, 41, 124), (15.5, .8, 35, 118), (15.5, 2.5, 49, 88), (17.0, .3, 41, 70), (17.25, .3, 43, 60)]; chr_ += sec(16.0, 2.4, ['D4', 'F4', 'A4'], 60)
    harp += [(16.5 + .25 * k, .8, p, 74) for k, p in enumerate(['D4', 'F4', 'A4', 'D5', 'F5', 'E5', 'D5', 'A4'])]
    for i, (t, r_, q) in enumerate(((18.5, 'A#', 'maj'), (19.5, 'C', 'maj'))): c = ch(r_, q, 4); trm += sec(t, 1.0, c, 74 + 12 * i); low += [(t, 1, m(f'{r_}2') - 12 * (r_ == 'A#'), 100)]; ost += [(t + .125 * k, .1, c[[0, 1, 2, 1][k % 4]], 74 + 3 * k + 10 * i) for k in range(8)]; tai += [(t + .25 * k, .2, 43, 66 + 6 * k + 14 * i) for k in range(4)]
    # the signal lands: D major
    G_ = [(20.5, 'D', 'maj'), (21.5, 'A', 'maj'), (22.5, 'D', 'maj'), (23.5, 'G', 'maj'), (24.5, 'A', 'sus'), (25.0, 'A', 'maj'), (25.5, 'D', 'maj')]
    for i, (t, r_, q) in enumerate(G_):
        L = (G_[i + 1][0] if i < len(G_) - 1 else 27.6) - t; c = [x + 12 if x < 55 else x for x in ch(r_, q, 3)]; b0 = m(f'{r_}2') - (12 if r_ in 'AG' else 0); low += [(t, L, b0, 108), (t, L, b0 - 12 if b0 > 36 else b0, 90)]; hrn += sec(t, L, c, 96); chr_ += sec(t, L, [x + 12 for x in c], 84); trm += sec(t, L, [x + 12 for x in c], 66)
        if t < 25.5: ost += [(t + .125 * k, .1, c[[0, 1, 2, 1][k % 4]] + 12, 84 if k % 4 == 0 else 66) for k in range(int(round(L / .125)))]; tai += [(t + .5 * k, .3, 41 if k % 2 == 0 else 43, 104) for k in range(max(1, int(L / .5)))]
    tb += [(t, d, p, v) for t, d, p, v in ((20.5, .75, 'A4', 104), (21.25, .25, 'F#4', 92), (21.5, 1, 'E4', 98), (22.5, .75, 'A4', 104), (23.25, .25, 'B4', 98), (23.5, .5, 'D5', 108), (24, .5, 'B4', 98), (24.5, 1.0, 'A4', 104), (25.5, 1.9, 'D5', 108))]
    tai += [(20.5, .8, 35, 120), (20.5, 2, 49, 100), (22.5, 2, 49, 84), (25.5, .8, 35, 118), (25.5, .8, 41, 118), (25.5, 2, 49, 96)]; harp += [(22.7 + .125 * k, 1, p, 70) for k, p in enumerate(['D4', 'F#4', 'A4', 'D5', 'F#5', 'A5', 'D6'])]
    A = plays({'ost': dict(prog=48, notes=ost), 'low': dict(prog=43, notes=low), 'hrn': dict(prog=60, notes=hrn), 'chr': dict(prog=52, notes=chr_), 'ney': dict(prog=77, notes=ney), 'tai': dict(prog=0, notes=tai, drums=True), 'trm': dict(prog=44, notes=trm), 'harp': dict(prog=46, notes=harp), 'tb': dict(prog=57, notes=tb)})
    for k, r, w, db in (('ost', 1.8, .2, 4), ('low', 2, .16, 5), ('hrn', 3, .3, 1), ('chr', 3.4, .36, 1), ('ney', 3, .34, 6), ('tai', 2.4, .24, 7), ('trm', 2.4, .26, 2), ('harp', 2.8, .3, 6), ('tb', 2.8, .28, 3)): mu.add(reverb(A[k], r, w), db=db)
    for t, v in ((0, -9), (3.5, -6), (8, -9), (15.5, -3), (20.5, -5), (25.5, -7)): fx.add(sub(68, 32, .9, 5), t, v)
    # air, wings, claws, beam
    n_ = int(22.6 * SR); w = filt(noise(22.6), 250, 1400)[:n_] * np.interp(np.arange(n_) / SR, [0, 1.6, 3.4, 5, 8, 10, 12, 13.8, 14.45, 14.6, 15.6, 18.5, 22, 22.6], [.25, .5, .3, .55, .45, .6, .7, 1.7, 1.9, .45, .3, .35, .3, 0]); fx.add(w * .8, 0, -17)
    def wing(t, d=.24, db=-11): fx.add(filt(noise(d), 110, 1300) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 1.4 * 1.2, t, db)
    for t in (3.95, 4.55, 8.0 + .15, 8.72, 22.75, 23.3): wing(t, .26, -10)
    for t in (14.55, 14.87, 15.19): wing(t, .22, -6)
    fx.add(whoosh(2.3, 300, 6500, .85), 12.1, -9); fx.add(clunk(310, .35), 15.5, -7); fx.add(thud(.25, 55, 900), 15.5, -8); fx.add(scratch(.12) if False else click(1700, .02, .5), 15.62, -13)
    fx.add(beam(.95), 19.5, -7); fx.add(ping(1175, 1.4), 20.5, -8); fx.add(ping(1760, 1.2), 20.62, -11); fx.add(whoosh(1.4, 200, 2500, .55), 22.5, -13)
    for t, f in ((24.0, 1175), (24.5, 1480), (24.75, 1760)): fx.add(ping(f, 1.0), t, -15)
    return gate(mu.b, [(0, 1.15), (3.4, 1.15), (3.5, 1), (12, 1.05), (14.36, 1.1), (14.46, .12), (15.42, .12), (15.5, 1.1), (31, 1)]) * 1.6, fx.b
if __name__ == '__main__':
    n = sys.argv[1]; M, F = globals()[n](); print('music', round(ms(M[:int(28 * SR)]), 1), 'fx', round(ms(F[:int(28 * SR)]), 1), 'peaks', round(float(np.abs(M).max()), 2), round(float(np.abs(F).max()), 2)); master(n, M, F, *(sys.argv[2:4] if len(sys.argv) > 3 else (None, None)))
