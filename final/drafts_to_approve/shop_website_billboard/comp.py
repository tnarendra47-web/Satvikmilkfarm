import cv2,numpy as np
S=1.5
q=np.float32([[204,328.5],[597,336],[597.5,510.5],[207,509]])*S
c=q.mean(0); q=c+(q-c)*1.012
B=cv2.imread('banner.png'); h,w=B.shape[:2]
M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q)
cap=cv2.VideoCapture('src.mp4')
vw=cv2.VideoWriter('raw.mp4',cv2.VideoWriter_fourcc(*'mp4v'),24,(1080,1920));mx=0
while True:
    ok,f=cap.read()
    if not ok:break
    f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_CUBIC)
    bg=cv2.warpPerspective(B,M,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32)
    m=cv2.inRange(cv2.cvtColor(f,cv2.COLOR_BGR2HSV),(38,80,80),(88,255,255))
    k=cv2.GaussianBlur(m,(5,5),0).astype(np.float32)/255
    ff=f.astype(np.float32); ff[...,1]=np.minimum(ff[...,1],np.maximum(ff[...,0],ff[...,2])*1.05)
    o=(ff*(1-k[...,None])+bg*0.97*k[...,None]).clip(0,255).astype(np.uint8)
    mx=max(mx,int((cv2.inRange(cv2.cvtColor(o,cv2.COLOR_BGR2HSV),(40,120,120),(85,255,255))>0).sum()))
    vw.write(o)
vw.release();print('max green',mx)
