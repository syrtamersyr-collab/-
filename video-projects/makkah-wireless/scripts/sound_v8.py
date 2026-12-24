import subprocess, numpy as np, wave, pathlib
root=pathlib.Path(__file__).resolve().parent.parent; SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(root/'media/gen/music_hf.mp3'),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
def wr(p,x):
    x=np.clip(x,-1,1); w=wave.open(str(p),'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
s0,A,B=2.05,14.05,12.05; f=int(.02*SR); i=lambda t:int(round(t*SR)); r=np.linspace(0,1,f)[:,None]
x=np.concatenate([a[i(s0):i(A)-f], a[i(A)-f:i(A)]*(1-r)+a[i(B)-f:i(B)]*r, a[i(B):]]); wr(root/'media/gen/music_v8.wav',x); print('music',len(x)/SR)
rng=np.random.default_rng(8); t=np.arange(int(2.6*SR))/SR
fr=30+48*np.exp(-t*7); b=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*1.7)*np.minimum(1,t/.004); n=np.convolve(rng.standard_normal(len(t)),np.ones(60)/60,'same')*np.exp(-t*5)*1.6; y=np.tanh(1.5*(b+.35*n)); wr(root/'media/sfx/boom.wav',np.stack([y,y],1)*.85)
t=np.arange(int(3.0*SR))/SR; u=t/3; N=rng.standard_normal(len(t)); lo=0; o=np.empty(len(t)); c=.004+.22*u**2.6
for k in range(len(t)): lo+=c[k]*(N[k]-lo); o[k]=lo
o=o/np.abs(o).max()*u**2.2*np.where(t>2.97,np.maximum(0,(3-t)/.03),1); wr(root/'media/sfx/riser.wav',np.stack([o,np.roll(o,300)],1)*.9)
t=np.arange(int(6.4*SR))/SR; d=sum(np.sin(2*np.pi*q*t+i)*g for i,(q,g) in enumerate([(36.7,.6),(55,.45),(73.4,.3),(110.2,.12)]))*np.minimum(1,t/.25)*(1+.2*np.sin(t*1.9)); d*=np.where(t>5.6,np.maximum(0,(6.0-t)/.4),1); wr(root/'media/sfx/space_drone.wav',np.stack([d,np.roll(d,500)],1)*.5)
