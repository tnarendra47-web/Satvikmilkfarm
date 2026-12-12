import cv2,numpy as np
cap=cv2.VideoCapture('src.mp4')
C=cv2.imread('canvas.png'); P=cv2.imread('plate.png')
S=1080/1016; VH=round(720*S); Y0=520+(786-VH)//2  # video area 520..1306
x,y,w,h=498,102,419,528
X,Yr,W,H=[round(v*S) for v in (x-2,y-2,w+4,h+4)]
Pw=cv2.resize(P,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
vw=cv2.VideoWriter('raw.mp4',cv2.VideoWriter_fourcc(*'mp4v'),30,(1080,1920))
mx=0
while True:
    ok,f=cap.read()
    if not ok:break
    f=cv2.resize(f,(1080,VH),interpolation=cv2.INTER_CUBIC)
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    m=cv2.inRange(hsv,(38,80,80),(88,255,255))
    if m[Yr:Yr+H,X:X+W].mean()>20:
        k=cv2.GaussianBlur(m,(5,5),0).astype(np.float32)/255
        bg=np.zeros_like(f,dtype=np.float32); bg[Yr:Yr+H,X:X+W]=Pw
        ff=f.astype(np.float32)
        g=ff[...,1]; lim=np.maximum(ff[...,0],ff[...,2])*1.05; ff[...,1]=np.minimum(g,lim)
        f=(ff*(1-k[...,None])+bg*k[...,None]).clip(0,255).astype(np.uint8)
        mx=max(mx,int((cv2.inRange(cv2.cvtColor(f,cv2.COLOR_BGR2HSV),(40,120,120),(85,255,255))>0).sum()))
    o=C.copy(); o[Y0:Y0+VH]=f; vw.write(o)
vw.release(); print('max green',mx,'Y0',Y0,'VH',VH)
