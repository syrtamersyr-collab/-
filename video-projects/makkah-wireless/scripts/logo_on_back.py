# Composite the supplied Makkah logo on the technician's back: track the body, scale/shift the untouched artwork, take the fabric's light.
import cv2, numpy as np, sys, subprocess, pathlib
root=pathlib.Path(__file__).resolve().parent.parent; src,out=sys.argv[1:3]
cap=cv2.VideoCapture(src); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
H,W=F[0].shape[:2]; g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]
mask=np.zeros((H,W),np.uint8); cv2.fillPoly(mask,[np.array([[400,390],[660,390],[680,650],[900,860],[950,1700],[140,1700],[190,860],[390,660]])],255)
clahe=cv2.createCLAHE(4,(8,8)); e=[clahe.apply(x) for x in g]
p0=cv2.goodFeaturesToTrack(e[0],700,.004,12,mask=mask); M=[np.float64([[1,0,0],[0,1,0]])]; p=p0; keep=np.arange(len(p0))
for i in range(1,len(F)):
    q,st,_=cv2.calcOpticalFlowPyrLK(e[i-1],e[i],p,None,winSize=(41,41),maxLevel=4); b,sb,_=cv2.calcOpticalFlowPyrLK(e[i],e[i-1],q,None,winSize=(41,41),maxLevel=4)
    ok=(st[:,0]>0)&(sb[:,0]>0)&(np.linalg.norm((b-p)[:,0],axis=1)<1.0); p=q[ok]; keep=keep[ok]
    m,inl=cv2.estimateAffinePartial2D(p0[keep],p,method=cv2.RANSAC,ransacReprojThreshold=2.5,maxIters=5000); M.append(m)
    if i%10==0 or i==len(F)-1: print(i,'pts',len(p),'inliers',int(inl.sum()),'scale',round(float(np.hypot(m[0,0],m[1,0])),4),'shift',m[:,2].round(1))
A=np.array(M); k=np.hanning(9); k/=k.sum(); pad=np.pad(A,((4,4),(0,0),(0,0)),mode='reflect',reflect_type='odd'); A=np.stack([(pad[i:i+9]*k[:,None,None]).sum(0) for i in range(len(F))])
art=cv2.imread(str(root/'assets/logo/full_w.png'),cv2.IMREAD_UNCHANGED).astype(np.float32); ah,aw=art.shape[:2]
CX,TOP,LW=545,905,330; s=LW/aw; ss=2
pipe=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
base=np.vstack([[s,0,CX-aw*s/2],[0,s,TOP],[0,0,1]])
pm=art.copy(); pm[:,:,:3]*=art[:,:,3:]/255
pm=cv2.GaussianBlur(pm,(0,0),.9)
for i,f in enumerate(F):
    m=(np.vstack([A[i],[0,0,1]])@base)[:2]
    L=cv2.warpAffine(pm,m,(W,H),flags=cv2.INTER_AREA); a=L[:,:,3:]/255
    lum=cv2.GaussianBlur(g[i],(0,0),2.5).astype(np.float32); ref=float(np.median(lum[1000:1300,430:660])); shade=np.clip(lum/ref,.55,1.55)[:,:,None]**.6
    tint=np.float32([.80,.70,.66]) # BGR: blue-hour light on white print
    y=f*(1-a*.94)+L[:,:,:3]*tint*shade*.94
    pipe.stdin.write(np.clip(y,0,255).astype(np.uint8).tobytes())
pipe.stdin.close(); pipe.wait(); print('frames',len(F))
