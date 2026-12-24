# 2.5D move on the back-view still: subject and background travel at different speeds; the supplied logo is printed on the jacket.
import cv2, numpy as np, subprocess, sys, pathlib
root=pathlib.Path(__file__).resolve().parent.parent; W,H=1080,1920; N=int(sys.argv[3]) if len(sys.argv)>3 else 33
im=cv2.imread(str(root/'media/ai/tech_back.png')); K=1.25; w2,h2=int(W*K),int(H*K); im=cv2.resize(im,(w2,h2),interpolation=cv2.INTER_LANCZOS4)
s=.4; sm=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=np.full(sm.shape[:2],cv2.GC_PR_BGD,np.uint8); P=lambda pts:np.int32(np.array(pts)*K*s)
cv2.fillPoly(m,[P([[300,820],[560,820],[575,1010],[560,1110],[760,1220],[960,1500],[820,1790],[690,1919],[160,1919],[90,1840],[-5,1760],[-5,1330],[120,1220],[320,1110]])],cv2.GC_PR_FGD)
cv2.fillPoly(m,[P([[340,860],[530,860],[540,980],[520,1100],[700,1230],[660,1700],[640,1900],[200,1900],[170,1240],[350,1100]])],cv2.GC_FGD)
m[:int(800*K*s)]=cv2.GC_BGD; m[:,int(975*K*s):]=cv2.GC_BGD
cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
fg=((m==1)|(m==3)).astype(np.uint8)*255; n,l,st,_=cv2.connectedComponentsWithStats(fg); fg=(l==1+st[1:,4].argmax()).astype(np.uint8)*255; fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
hole=cv2.dilate(fg,np.ones((17,17),np.uint8)); bg=cv2.resize(cv2.inpaint(sm,hole,9,cv2.INPAINT_TELEA),(w2,h2),interpolation=cv2.INTER_CUBIC)
hm=cv2.GaussianBlur(cv2.resize(hole,(w2,h2)),(0,0),5)[:,:,None]/255.; bg=im*(1-hm)+bg*hm
a=cv2.GaussianBlur(cv2.resize(fg,(w2,h2),interpolation=cv2.INTER_CUBIC),(0,0),1.6).astype(np.float32)[:,:,None]/255
# logo, untouched artwork, lit by the jacket
art=cv2.imread(str(root/'assets/logo/full_w.png'),-1).astype(np.float32); LW=300*K; q=LW/art.shape[1]; art[:,:,:3]*=art[:,:,3:]/255
L=cv2.warpAffine(art,np.float64([[q,0,437*K-LW/2],[0,q,1275*K]]),(w2,h2),flags=cv2.INTER_AREA); A=L[:,:,3:]/255
g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(0,0),5).astype(np.float32); ref=np.median(g[int(1300*K):int(1600*K),int(320*K):int(560*K)]); sh=np.clip(g/ref,.45,1.5)[:,:,None]**.5
fgim=im*(1-A*.95)+L[:,:,:3]*np.float32([.93,.88,.86])*sh*.95
cv2.imwrite(sys.argv[2],(fg)); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
fgp=fgim*a
for i in range(N):
    t=i/(N-1); e=t
    def M(z,cx,cy,dx): z/=K; return np.float64([[z,0,W/2-cx*K*z+dx],[0,z,H/2-cy*K*z]])
    zb,zf=1.03+.03*e,1.03+.115*e
    B=cv2.warpAffine(bg.astype(np.float32),M(zb,540-3+0*e,960-6,-10+16*e),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    mf=M(zf,540,985-25*(1-e)*0,-2-6*e); F=cv2.warpAffine(fgp.astype(np.float32),mf,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); Q=cv2.warpAffine(a,mf,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,:,None]
    p.stdin.write(np.clip(B*(1-Q)+F,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
