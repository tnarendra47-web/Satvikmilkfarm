import cv2, numpy as np
exec(open('warp.py').read().split("A=214")[0])
def detq(i):
  m=gmask(F[i]); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  if not c: return None
  c=max(c,key=cv2.contourArea)
  if cv2.contourArea(c)<20000: return None
  hull=cv2.convexHull(c); ap=cv2.approxPolyDP(hull,0.02*cv2.arcLength(hull,True),True).reshape(-1,2)
  if len(ap)!=4: return None
  s=ap.sum(1); d=ap[:,0]-ap[:,1]
  return np.float32([ap[np.argmin(s)],ap[np.argmax(d)],ap[np.argmax(s)],ap[np.argmin(d)]])  # tl,tr,br,bl
A=202
Q=[None]*N
for i in range(A,N):
  q=detq(i); Q[i]=q if q is not None else Q[i-1]
for i in range(A-1,150,-1):
  Q[i]=cv2.perspectiveTransform(Q[i+1][None],homog(i+1,i))[0]
idx=[i for i in range(N) if Q[i] is not None]; arr=np.array([Q[i] for i in idx]); sm=arr.copy()
for j in range(len(idx)):
  lo,hi=max(0,j-2),min(len(idx),j+3); sm[j]=arr[lo:hi].mean(0)
for j,i in enumerate(idx): Q[i]=sm[j]
for i in [155,180,201,202,230,260,330,400]: print(i,np.round(Q[i]).astype(int).tolist())
# grid texture: 2x2 real packs with thin dark gaps and carton margin
pk=cv2.imread('/home/user/satvikmilkfarm/satvik_sambrani_pack.jpg')[6:761,6:758]
S=600;G=14;M=60
pk=cv2.resize(pk,(S,S),interpolation=cv2.INTER_AREA)
T=2*S+G; tex=np.full((T+2*M,T+2*M,3),(32,52,74),np.uint8)
for r in range(2):
  for cc in range(2):
    y=M+r*(S+G); x=M+cc*(S+G); tex[y:y+S,x:x+S]=pk
    cv2.rectangle(tex,(x,y),(x+S-1,y+S-1),(60,95,120),2)
# inner shading along carton walls
sh=np.ones(tex.shape[:2],np.float32)
for e in range(M+40):
  v=0.55+0.45*min(1,e/(M+40))
  sh[e,:]=np.minimum(sh[e,:],v); sh[-1-e,:]=np.minimum(sh[-1-e,:],v); sh[:,e]=np.minimum(sh[:,e],v); sh[:,-1-e]=np.minimum(sh[:,-1-e],v)
tex=(tex*sh[...,None]).astype(np.uint8)
src=np.float32([[M,M],[M+T,M],[M+T,M+T],[M,M+T]])
SC=1.5; OW,OH=1080,1920
fourcc=cv2.VideoWriter_fourcc(*'mp4v'); vw=cv2.VideoWriter('warp_raw.mp4',fourcc,30,(OW,OH))
KS=[]
lf=cv2.resize(F[N-5],(OW,OH)); lm=gmask(lf)
rg=cv2.dilate(lm,np.ones((61,61),np.uint8))-cv2.dilate(lm,np.ones((15,15),np.uint8))
REF=float(np.median(cv2.cvtColor(lf,cv2.COLOR_BGR2GRAY)[rg>0])); print('REF',REF)
for i in range(N):
  f=cv2.resize(F[i],(OW,OH),interpolation=cv2.INTER_LANCZOS4)
  m=gmask(f)
  if Q[i] is not None and m.sum()>0:
    Hm=cv2.getPerspectiveTransform(src,Q[i]*SC)
    bg=cv2.warpPerspective(tex,Hm,(OW,OH),flags=cv2.INTER_LINEAR,borderValue=(32,52,74))
    ring=cv2.dilate(m,np.ones((61,61),np.uint8))-cv2.dilate(m,np.ones((15,15),np.uint8))
    lum=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[ring>0]
    cur=float(np.median(lum)) if lum.size>500 else REF
    k=float(np.clip(cur/REF,0.55,1.0)); KS.append(k)
    k=float(np.mean(KS[-9:]))
    bg=cv2.GaussianBlur(bg,(3,3),0)
    bg=np.clip(bg.astype(np.float32)*k,0,255).astype(np.uint8)
    # soft key
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    a=cv2.inRange(hsv,(38,90,90),(88,255,255)).astype(np.float32)/255
    a=cv2.GaussianBlur(a,(5,5),0)[...,None]
    fg=f.astype(np.float32); g=fg[...,1]; lim=np.maximum(fg[...,0],fg[...,2]); fg[...,1]=np.minimum(g,lim*1.05)  # despill
    out=fg*(1-a)+bg.astype(np.float32)*a
    f=np.clip(out,0,255).astype(np.uint8)
  vw.write(f)
vw.release(); print('done')
