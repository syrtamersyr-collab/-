# wind bed that follows the gusts in src/v9/homs.js, plus a cloth drop. No samples, no downloads.
import numpy as np, wave, pathlib
root=pathlib.Path(__file__).resolve().parent.parent; SR=48000; rng=np.random.default_rng(9)
def wr(p,x): x=np.clip(x,-1,1); w=wave.open(str(p),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def band(n,lo,hi):
    F=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); F*=np.exp(-(np.log(np.maximum(f,1)/np.sqrt(lo*hi))/np.log(np.sqrt(hi/lo)))**2)/np.sqrt(np.maximum(f,20)); y=np.fft.irfft(F,n); return y/np.sqrt((y**2).mean())
N=int(28*SR); t=np.arange(N)/SR; g=lambda c,w,a:a*np.exp(-((t-c)/w)**2)
env=.42+g(.2,.5,.25)+g(3.75,.5,.45)+g(5.55,.4,.40)+g(7.1,.6,.75)+g(10.8,.6,.55)+g(12.1,.5,.4)+g(16.7,.6,.6)+g(18.6,.5,.4)
env*=np.interp(t,[0,7.72,7.86,8.0,8.02,10.0,10.4,13.0,13.2,15.8,16.0,19.8,21.8,24,28],[1,1,.05,.05,.35,.35,.9,.9,.3,.3,.9,.8,.45,.25,.2])
out=np.zeros((N,2))
for ch in (0,1):
    for lo,hi,a,p in [(60,220,.50,1.0),(200,600,.42,1.2),(550,1400,.24,1.7),(1400,4200,.12,2.2)]:
        lf=np.interp(t,np.arange(0,29,.35),1+.28*rng.standard_normal(len(np.arange(0,29,.35)))); out[:,ch]+=a*band(N,lo,hi)*env**p*np.clip(lf,.35,1.7)
wr(root/'media/sfx/wind_v9.wav',out*.20)
n=int(2.4*SR); t=np.arange(n)/SR; y=np.zeros((n,2)); env=np.zeros(n)
for k,(c,a) in enumerate([(.05,.3),(.22,.4),(.38,.5),(.55,.6),(.72,.75),(.95,1),(1.12,.55),(1.27,.4),(1.45,.28),(1.68,.18),(1.95,.1)]): env+=a*np.where(t>c,np.exp(-(t-c)*22)*np.minimum(1,np.maximum(0,(t-c)/.006)),0)
for ch in (0,1): y[:,ch]=(band(n,120,500)*.6+band(n,500,2600)*.35)*env
wr(root/'media/sfx/cloth_drop.wav',np.tanh(y*.5)*.8); print('ok',np.abs(out*.20).max())
