# Print the supplied Makkah logo on the back of the client's dish in the wrench shot: tracked, foreshortened with the bowl, lit by it.
import cv2, numpy as np, sys, subprocess, pathlib
root=pathlib.Path(__file__).resolve().parent.parent; src,out=sys.argv[1:3]; cap=cv2.VideoCapture(src); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
H,W=F[0].shape[:2]; k=W/1080
# the rim ellipse is the most reliable feature: fit it on every frame, then smooth
E=[]
for f in F:
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); m=((hsv[:,:,2]>95)&(hsv[:,:,1]<70)).astype(np.uint8)*255; m[:, int(530*k):]=0; m[:int(480*k)]=0; m[int(1350*k):]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(np.float32)
    # keep only the free left/top edge of the bowl
    c=c[(c[:,0]<300*k)&(c[:,1]<1130*k)]; top=c[:,1].min(); left=c[:,0].min(); ly=np.median(c[c[:,0]<left+2][:,1]); E.append([left,ly,top])
E=np.array(E); t=np.arange(len(F)); S=np.stack([np.polyval(np.polyfit(t,E[:,j],2),t) for j in range(3)],1); print('fit residual px',np.abs(E-S).max(0).round(1),'left/ly/top',S[0].round(0),S[-1].round(0))
art=cv2.imread(str(root/'assets/logo/full_c.png'),-1).astype(np.float32); art[:,:,:3]*=art[:,:,3:]/255; ah,aw=art.shape[:2]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
r0=S[0,1]-S[0,2]
for i,f in enumerate(F):
    left,ly,top=S[i]; r=ly-top # vertical half-height of the bowl
    lh=.62*r; lw=lh*aw/ah*.80; cx=left+.60*r; cy=ly-.47*r; sh=-.05
    s=np.float32([[0,0],[aw,0],[0,ah]]); d=np.float32([[cx-lw/2-sh*lh/2,cy-lh/2-.01*lw],[cx+lw/2-sh*lh/2,cy-lh/2+.01*lw],[cx-lw/2+sh*lh/2,cy+lh/2-.01*lw]])
    L=cv2.warpAffine(cv2.GaussianBlur(art,(0,0),1.5),cv2.getAffineTransform(s,d),(W,H),flags=cv2.INTER_AREA); A=L[:,:,3:]/255
    g=cv2.GaussianBlur(f,(0,0),6).astype(np.float32)/235
    y=f*(1-A*.95)+(L[:,:,:3]*g*1.15+4*A)*.95; p.stdin.write(np.clip(y,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
