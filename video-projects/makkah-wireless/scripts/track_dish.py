# Track the tower dish centre in n5.mp4 with LK optical flow; writes assets/dish_track.json
import cv2, numpy as np, json, sys
src, out = sys.argv[1], sys.argv[2]
cap=cv2.VideoCapture(src); ok,f0=cap.read()
g0=cv2.cvtColor(f0,cv2.COLOR_BGR2GRAY)
x0,y0,x1,y1=(list(map(int,sys.argv[3].split(","))) if len(sys.argv)>3 else [440,660,590,940])  # dish bbox on frame 0 (1080x1920)
mask=np.zeros_like(g0); mask[y0:y1,x0:x1]=255
pts=cv2.goodFeaturesToTrack(g0,80,0.01,5,mask=mask)
c=np.array([(x0+x1)/2,(y0+y1)/2]); off=pts.reshape(-1,2)-c
track=[c.tolist()]; prev=g0; scale=1.0
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    nxt,st,_=cv2.calcOpticalFlowPyrLK(prev,g,pts,None,winSize=(31,31),maxLevel=4)
    st=st.reshape(-1)==1; a=pts.reshape(-1,2)[st]; b=nxt.reshape(-1,2)[st]
    # similarity transform estimate (handles zoom)
    M,_=cv2.estimateAffinePartial2D(a,b,method=cv2.RANSAC,ransacReprojThreshold=3)
    if M is not None:
        c=M[:,:2]@c+M[:,2]; scale*=np.sqrt(abs(np.linalg.det(M[:,:2])))
    pts=b.reshape(-1,1,2).astype(np.float32)
    if len(pts)<25:
        r=int(90*scale); m=np.zeros_like(g); cx,cy=c.astype(int)
        m[max(cy-r,0):cy+r,max(cx-int(r*.6),0):cx+int(r*.6)]=255
        p2=cv2.goodFeaturesToTrack(g,80,0.01,5,mask=m)
        if p2 is not None: pts=p2
    track.append(c.tolist()); prev=g
json.dump({'fps':30,'frames':[[round(x,1),round(y,1)] for x,y in track]},open(out,'w'))
print(len(track),'frames', track[0], track[75], track[-1])
