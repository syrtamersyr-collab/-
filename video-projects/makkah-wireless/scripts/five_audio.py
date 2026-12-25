# Original music + sound design for the five reels. FluidR3 GM sound font (MIT licence) through fluidsynth, the rest is synthesised here.
import numpy as np, mido, subprocess, tempfile, os, json, sys, pathlib, wave
from concurrent.futures import ThreadPoolExecutor
SR = 48000; DUR = 28.0; N = int(SR * (DUR + 3)); root = pathlib.Path(__file__).resolve().parent.parent; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
rs = np.random.RandomState(7); NOTE = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}; NOTE.update(Db=1, Eb=3, Gb=6, Ab=8, Bb=10)
def m(s): return s if isinstance(s, (int, np.integer)) else NOTE[s[:-1]] + 12 * (int(s[-1]) + 1)
def wavread(p):
    with wave.open(p) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, w.getnchannels()) / 32768
    return a if a.shape[1] == 2 else np.repeat(a, 2, 1)
def fitn(a): o = np.zeros((N, 2), np.float32); k = min(N, len(a)); o[:k] = a[:k]; return o
def play(prog, notes, drums=False, pan=64, expr=None):
    """notes: (t, dur, pitch|name, vel) in seconds -> stereo array"""
    mf = mido.MidiFile(ticks_per_beat=500); tr = mido.MidiTrack(); mf.tracks.append(tr); ch = 9 if drums else 0; ev = [(0, 0, mido.Message('program_change', program=prog, channel=ch)), (0, 0, mido.Message('control_change', control=10, value=pan, channel=ch))]
    for t, d, p, v in notes:
        if t < 0: d += t; t = 0
        if d <= 0: continue
        p = m(p); ev += [(int(t * 1000), 2, mido.Message('note_on', note=int(p), velocity=int(np.clip(v, 1, 127)), channel=ch)), (int((t + d) * 1000), 1, mido.Message('note_off', note=int(p), channel=ch))]
    for t, v in expr or []: ev.append((int(t * 1000), 0, mido.Message('control_change', control=11, value=int(v), channel=ch)))
    last = 0
    for t, _, msg in sorted(ev, key=lambda e: (e[0], e[1])): tr.append(msg.copy(time=t - last)); last = t
    tr.append(mido.Message('note_off', note=0, channel=ch, time=max(0, int((DUR + 2.9) * 1000) - last)))
    d = tempfile.mkdtemp(); mf.save(d + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-g', '0.6', '-R', '0', '-C', '0', '-r', str(SR), '-F', d + '/a.wav', SF, d + '/a.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); a = wavread(d + '/a.wav'); subprocess.run(['rm', '-r', d]); return fitn(a)
def plays(specs):
    with ThreadPoolExecutor(3) as ex: return dict(zip(specs, ex.map(lambda k: play(**specs[k]), specs)))
def conv(x, ir): n = len(x) + len(ir); f = 1 << (n - 1).bit_length(); return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], f) * np.fft.rfft(ir[:, c], f), f)[:len(x)] for c in (0, 1)], 1).astype(np.float32)
def reverb(x, sec=2.2, mix=.25, pre=.018, dark=5000):
    n = int(sec * SR); t = np.arange(n) / SR; ir = rs.randn(n, 2) * np.exp(-6.9 * t / sec)[:, None]; ir = filt(ir, 180, dark); ir[:int(pre * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)) + 1e-9; return x * (1 - mix * .4) + conv(x, ir) * mix
def filt(x, lo=None, hi=None):
    y = x if x.ndim == 2 else x[:, None]; n = len(y); f = np.fft.rfftfreq(n, 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 6)
    if hi: g *= 1 / np.sqrt(1 + (f / hi) ** 6)
    o = np.stack([np.fft.irfft(np.fft.rfft(y[:, c]) * g, n) for c in range(y.shape[1])], 1); return o if x.ndim == 2 else o[:, 0]
class Bus:
    def __init__(s): s.b = np.zeros((N, 2), np.float32)
    def add(s, a, t=0, db=0, pan=0):
        if a.ndim == 1: a = np.stack([a * np.sqrt((1 - pan) / 2) * 1.414, a * np.sqrt((1 + pan) / 2) * 1.414], 1)
        i = int(t * SR)
        if i < 0: a = a[-i:]; i = 0
        k = min(len(a), N - i)
        if k > 0: s.b[i:i + k] += a[:k] * 10 ** (db / 20)
        return s
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def T(s): return np.arange(int(s * SR)) / SR
def sub(f0=90, f1=38, d=.9, k=9): t = T(d * 2.2); f = f1 + (f0 - f1) * np.exp(-t * k); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .002, d / 2.2)
def noise(d): return rs.randn(int(d * SR)).astype(np.float32)
def click(f=2400, d=.03, body=.5): t = T(d * 5); return (np.sin(2 * np.pi * f * t) * body + filt(noise(d * 5), f * .6, f * 3) * (1 - body)) * env(len(t), .0006, d)
def tile(size=1.0): # lacquer block hitting another
    t = T(.35); f = 1250 / size; return .55 * np.sin(2 * np.pi * f * t) * np.exp(-t * 60 / size) + .4 * np.sin(2 * np.pi * f * 2.31 * t) * np.exp(-t * 95) + .5 * filt(noise(.35), 900 / size, 5200) * np.exp(-t * 110)
def thud(d=.5, lo=45, hi=900): t = T(d * 2); return filt(noise(d * 2), lo, hi) * env(len(t), .003, d / 3) * 3 + sub(110, 42, d)[:len(t)] * .9
def whoosh(d=.8, lo=300, hi=5000, peak=.6): n = int(d * SR); t = np.arange(n) / n; x = noise(d); bands = [(lo * (hi / lo) ** (k / 6), lo * (hi / lo) ** ((k + 1.4) / 6)) for k in range(6)]; o = sum(filt(x, a, b) * np.exp(-((t - peak * (k + 1) / 6 - .12) / .22) ** 2) for k, (a, b) in enumerate(bands)); return o * np.sin(np.pi * np.minimum(1, t / peak * .5 + (t > peak) * (t - peak) / (1 - peak) * .5)) ** 2 * 1.6
def riser(d=2.0, f0=180, f1=900): t = T(d); k = t / d; f = f0 * (f1 / f0) ** k; ph = 2 * np.pi * np.cumsum(f) / SR; return (sum(np.sin(ph * h * (1 + .004 * i)) / h for i, h in enumerate([1, 2, 3, 1.5])) * .3 + filt(noise(d), 1500, 9000) * .5) * k ** 2.4
def beam(d=1.0): # soft rising glass tone for the signal
    t = T(d); k = t / d; f = 520 + 520 * k; return (np.sin(2 * np.pi * np.cumsum(f) / SR + 2.2 * np.sin(2 * np.pi * 14 * t)) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * k) ** .7 * .4
def ping(f=1318, d=1.1): t = T(d * 1.5); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.01 * t) + .2 * np.sin(2 * np.pi * f * 3.02 * t)) * env(len(t), .002, d / 4) * .5
def revcym(d=1.6): t = T(d); return filt(noise(d), 2500, 12000) * (t / d) ** 3 * .8
def crash(d=2.5): t = T(d); return filt(noise(d), 3000, 14000) * env(len(t), .002, d / 3.2) * .8
def duck(x, times, amt=.55, rel=.22):
    g = np.ones(N, np.float32)
    for t in times: i = int(t * SR); k = np.arange(min(N - i, SR)); g[i:i + len(k)] = np.minimum(g[i:i + len(k)], 1 - amt * np.exp(-k / SR / rel))
    return x * g[:, None]
def gate(x, pts): g = np.interp(np.arange(N) / SR, [p[0] for p in pts], [p[1] for p in pts]); return x * g[:, None].astype(np.float32)
def ms(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
def master(name, music, fx, video, out, music_db=0, fx_db=0):
    x = (music * 10 ** (music_db / 20) + fx * 10 ** (fx_db / 20))[:int(DUR * SR)]; x = filt(x, 28, 17500); x /= np.abs(x).max() + 1e-9; x = np.tanh(x * 1.7) / np.tanh(1.7) * .8; f = np.ones(len(x)); k = int(.35 * SR); f[-k:] = np.linspace(1, 0, k); x = x * f[:, None]
    d = root / 'media/five'; d.mkdir(parents=True, exist_ok=True); w = str(d / f'{name}.wav')
    with wave.open(w, 'wb') as h: h.setnchannels(2); h.setsampwidth(2); h.setframerate(SR); h.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', w, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    # static gain + true-peak limiter keeps the dynamics of the piece
    g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-af', f'volume={g + .3:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample=48000', '-c:a', 'pcm_s16le', w.replace('.wav', '_m.wav')], check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', w.replace('.wav', '_m.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = [l.strip() for l in r[r.rindex('Summary'):].splitlines() if 'I:' in l or 'Peak:' in l or 'LRA:' in l]; b = x[:len(x) // SR * SR].reshape(-1, SR, 2); print(name, I, 'rms/s', [int(round(ms(q))) for q in b])
    if video: mux(w.replace('.wav', '_m.wav'), video, out)
def mux(wav, frames, out):
    lt = str(out).replace('.mp4', '_light.mp4'); a = ['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{frames}/f_%04d.jpg', '-i', wav, '-t', '28', '-vf', 'scale=out_range=tv:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-ar', '48000', '-movflags', '+faststart']
    subprocess.run(a + ['-preset', 'medium', '-crf', '17', '-maxrate', '20M', '-bufsize', '30M', '-b:a', '256k', str(out)], check=True); subprocess.run(a + ['-preset', 'slow', '-b:v', '2500k', '-maxrate', '5M', '-bufsize', '8M', '-b:a', '160k', lt], check=True); print(out, os.path.getsize(out) // 1048576, 'MB', os.path.getsize(lt) // 1048576, 'MB')
