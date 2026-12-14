# Deterministic synthesized SFX (soft palette: air, damped taps, gentle pulse).
import numpy as np, wave, sys, os
SR=48000; rng=np.random.default_rng(7)
out=sys.argv[1]
def save(name,x,pan=0.0):
    x=x/ (np.abs(x).max()+1e-9)*0.9
    st=np.stack([x*(1-max(pan,0)),x*(1+min(pan,0))],1)
    w=wave.open(os.path.join(out,name+'.wav'),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
def t(d): return np.arange(int(SR*d))/SR
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def bp_sweep(x,f0,f1):
    n=len(x); f=np.geomspace(f0,f1,n); y=np.zeros(n); lo=0;bo=0
    for i in range(n):
        g=2*np.sin(np.pi*f[i]/SR); q=0.5
        hi=x[i]-lo-q*bo; bo+=g*hi; lo+=g*bo; y[i]=bo
    return y
def reverb(x,dec=0.35):
    y=np.copy(x)
    for d,g in [(0.029,.5),(0.041,.42),(0.053,.35),(0.071,.28),(0.097,.2),(0.131,.14)]:
        k=int(d*SR); z=np.zeros_like(x); z[k:]=x[:-k]*g; y+=z
    return y
# 1 air whoosh (0.6s), peak at 0.32s
d=0.7; tt=t(d); n=rng.standard_normal(len(tt))
env=np.exp(-((tt-0.32)/0.13)**2)
w=bp_sweep(n,400,2600)*env; save('whoosh_air',reverb(w))
w2=bp_sweep(n[::-1].copy(),2200,500)*np.exp(-((tt-0.30)/0.16)**2); save('whoosh_air_b',reverb(w2))
# 2 signal pulse: soft sine blip w/ gentle harmonic, peak at onset
d=0.9; tt=t(d)
p=(np.sin(2*np.pi*880*tt)+0.3*np.sin(2*np.pi*1320*tt))*np.exp(-tt*9)*(1-np.exp(-tt*400))
save('signal_pulse',reverb(p))
p2=(np.sin(2*np.pi*660*tt)+0.25*np.sin(2*np.pi*990*tt))*np.exp(-tt*8)*(1-np.exp(-tt*400)); save('signal_pulse_low',reverb(p2))
# 3 travel swell: rising filtered noise + faint tone 1.6s, ends at 1.6
d=1.6; tt=t(d); n=rng.standard_normal(len(tt))
sw=bp_sweep(n,300,3000)*(tt/d)**2*0.8 + 0.15*np.sin(2*np.pi*(440+300*tt/d)*tt)*(tt/d)**2
sw*=np.minimum(1,(d-tt)/0.05); save('travel_swell',sw)
# 4 damped tap (contact): low body + click
d=0.5; tt=t(d)
tap=np.sin(2*np.pi*110*tt)*np.exp(-tt*28)+0.4*lp(rng.standard_normal(len(tt)),0.3)*np.exp(-tt*120)
save('tap_damped',tap)
tap2=np.sin(2*np.pi*160*tt)*np.exp(-tt*35)+0.3*lp(rng.standard_normal(len(tt)),0.4)*np.exp(-tt*150); save('tap_soft',tap2)
# 5 logo land: soft low boom + airy shimmer tail
d=2.2; tt=t(d)
boom=np.sin(2*np.pi*(70-25*tt)*tt)*np.exp(-tt*5)
sh=lp(rng.standard_normal(len(tt)),0.6)*np.exp(-tt*2.2)*0.12
sh=bp_sweep(sh,3000,6000)*3
tone=(np.sin(2*np.pi*523.25*tt)+0.5*np.sin(2*np.pi*784*tt))*np.exp(-tt*2.5)*0.12
save('logo_land',reverb(boom+sh+tone))
# 6 icon pop (soft ceramic tick) x3 variants
for i,f in enumerate([1800,2100,2400,1950,2250]):
    d=0.25; tt=t(d); c=np.sin(2*np.pi*f*tt)*np.exp(-tt*60)+0.3*np.sin(2*np.pi*f*1.5*tt)*np.exp(-tt*90)
    save(f'tick_{i}',c)
print('ok')
