import cv2, numpy as np
cap=cv2.VideoCapture('src.mp4'); F=[]
while True:
  ok,f=cap.read()
  if not ok: break
  F.append(f)
N=len(F)
def gm(f): return cv2.inRange(cv2.cvtColor(f,cv2.COLOR_BGR2HSV),(40,120,120),(85,255,255))
def order(ap):
  s=ap.sum(1); d=ap[:,0]-ap[:,1]
  return np.float32([ap[np.argmin(s)],ap[np.argmax(d)],ap[np.argmax(s)],ap[np.argmin(d)]])
def detq(i):
  m=gm(F[i]); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  if not c: return None,0
  c=max(c,key=cv2.contourArea); a=cv2.contourArea(c)
  h=cv2.convexHull(c); ap=cv2.approxPolyDP(h,0.02*cv2.arcLength(h,True),True).reshape(-1,2)
  if len(ap)!=4: return None,a
  return order(ap),cv2.contourArea(h)
FULL=52
Q=[None]*N; A=np.zeros(N)
for i in range(FULL,N):
  q,a=detq(i); Q[i]=q; A[i]=a if q is not None else 0
# reject occluded frames: hull area well below local median
for i in range(FULL,N):
  lo,hi=max(FULL,i-15),min(N,i+16); med=np.median([x for x in A[lo:hi] if x>0])
  if Q[i] is None or A[i]<0.96*med: Q[i]=None
good=[i for i in range(FULL,N) if Q[i] is not None]
G=np.array([Q[i] for i in good])
for i in range(FULL,N):
  if Q[i] is None:
    Q[i]=np.float32([[np.interp(i,good,G[:,k,j]) for j in range(2)] for k in range(4)])
# smooth
arr=np.array(Q[FULL:]); sm=arr.copy()
for j in range(len(arr)):
  lo,hi=max(0,j-3),min(len(arr),j+4); sm[j]=np.median(arr[lo:hi],0)*0.5+arr[lo:hi].mean(0)*0.5
for j in range(len(arr)): Q[FULL+j]=sm[j]
# unroll frames: full quad translated by the top edge position of the visible strip
ref=Q[FULL]; last=None
for i in range(FULL-1,-1,-1):
  m=gm(F[i]); ys,xs=np.where(m>0)
  if len(xs)>800:
    top=np.percentile(ys,2); left=np.percentile(xs,1); right=np.percentile(xs,99)
    dy=top-ref[:2,1].mean(); dx=(left+right)/2-ref[[0,1],0].mean()
    last=(dx,dy)
  if last is None: last=(0,0)
  Q[i]=ref+np.float32(last)
np.save('quads.npy',np.array(Q))
# poster
P=cv2.imread('poster_clean.png')
P=cv2.resize(P,(1240,1754),interpolation=cv2.INTER_AREA)
ph,pw=P.shape[:2]; src=np.float32([[0,0],[pw,0],[pw,ph],[0,ph]])
SC=1.5; OW,OH=1080,1920
vw=cv2.VideoWriter('raw.mp4',cv2.VideoWriter_fourcc(*'mp4v'),30,(OW,OH))
for i in range(N):
  f=cv2.resize(F[i],(OW,OH),interpolation=cv2.INTER_LANCZOS4)
  hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
  a=cv2.inRange(hsv,(38,80,80),(88,255,255)).astype(np.float32)/255
  if a.sum()>0:
    q=Q[i]*SC
    # grow quad 1.5% so poster edges cover green fringes
    c=q.mean(0); q=c+(q-c)*1.015
    Hm=cv2.getPerspectiveTransform(src,q)
    bg=cv2.warpPerspective(P,Hm,(OW,OH),flags=cv2.INTER_AREA,borderValue=(40,40,40))
    bg=cv2.GaussianBlur(bg,(3,3),0).astype(np.float32)
    ring=(cv2.dilate((a>0).astype(np.uint8),np.ones((121,121),np.uint8))-cv2.dilate((a>0).astype(np.uint8),np.ones((31,31),np.uint8)))>0
    amb=f[ring].reshape(-1,3).astype(np.float32).mean(0) if ring.sum()>500 else np.array([60,60,60],np.float32)
    tint=np.clip(amb/ max(amb.mean(),1),0.75,1.35)   # colour of the light around the billboard
    lvl=float(np.clip(0.80+amb.mean()/600,0.82,1.0))
    bg=bg*lvl*(0.82+0.18*tint)
    a=cv2.GaussianBlur(a,(5,5),0)[...,None]
    fg=f.astype(np.float32); lim=np.maximum(fg[...,0],fg[...,2]); fg[...,1]=np.minimum(fg[...,1],lim*1.05)
    f=np.clip(fg*(1-a)+bg*a,0,255).astype(np.uint8)
  vw.write(f)
vw.release(); print('done',N)
