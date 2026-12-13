#!/usr/bin/env python3
"""Beat-cut cow reel: farm footage only, fake camera moves timed to detected beats.
usage: build_reel.py AUDIO OUT.mp4   (AUDIO = placeholder_beat.wav now; the reference audio can be dropped in later)
"""
import sys, os, subprocess, numpy as np, cv2, librosa
HERE=os.path.dirname(os.path.abspath(__file__))
UP='/root/.claude/uploads/51a259ad-bcec-5f33-8406-91ccad803c37/'
W,H,FPS,DUR=1080,1920,30,15.0
audio, out = sys.argv[1], sys.argv[2]
tmp_v=out.replace('.mp4','_noaudio.mp4')

# ---------- 1. beats ----------
y,sr=librosa.load(audio,sr=22050,duration=DUR)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units='time')
on=librosa.onset.onset_detect(y=y,sr=sr,units='time',backtrack=False)
snap=[]
for b in beats:                       # snap each beat to the nearest onset within 60 ms (beat tracker lags)
    d=np.abs(on-b); snap.append(on[d.argmin()] if d.min()<0.06 else b)
beats=np.array(snap); period=np.median(np.diff(beats))
while beats[-1]<DUR: beats=np.append(beats,beats[-1]+period)
print('tempo %.1f  period %.3f s  beats:'%(float(np.atleast_1d(tempo)[0]),period),np.round(beats[:26],2))

# ---------- 2. edit plan (src, src_start_s, beats, move) ----------
plan=[('8f0d94b0-VIDEO-2026-12-04-15-10-27.mp4',0.0,'HOOK','hook'),
      ('12bb95ce-VIDEO-2026-12-04-15-10-28.mp4',0.2,2,'punch'),
      ('2ae93478-VIDEO-2026-12-04-15-10-14.mp4',0.0,2,'rotate'),
      ('15b47052-VIDEO-2026-12-04-15-10-09.mp4',0.0,2,'punch'),
      ('f524b26e-VIDEO-2026-12-04-15-10-24.mp4',0.3,2,'panl'),
      ('456e0bfc-VIDEO-2026-12-04-15-10-28.mp4',0.5,2,'punch'),
      ('fa33f112-VIDEO-2026-12-04-15-10-24.mp4',0.0,2,'rotate'),
      ('cfb95874-VIDEO-2026-12-04-15-10-29.mp4',0.5,2,'panr'),
      ('663ab157-VIDEO-2026-12-04-15-10-26.mp4',0.0,2,'ramp'),
      ('f5679b84-VIDEO-2026-12-04-15-10-28.mp4',0.5,2,'punch'),
      ('fa9d3170-VIDEO-2026-12-04-15-10-28.mp4',0.0,'END','end')]
WHIP_AFTER={0,4,8}          # whip-pan blur transitions on these cuts
HOOK_BEATS=6                # hook = first 3 s (6 beats at 120 bpm)
cuts=[0.0]; bi=HOOK_BEATS-1
for p in plan[1:-1]:
    cuts.append(beats[bi]); bi+=p[2]
cuts.append(beats[bi]); cuts.append(DUR)
segs=[(p,cuts[i],cuts[i+1]) for i,p in enumerate(plan)]
for p,a,b in segs: print('%-42s %5.2f-%5.2f  %s'%(p[0],a,b,p[3]))

def load(src,start,need):
    cap=cv2.VideoCapture(UP+src); fps=cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC,start*1000); fr=[]
    while len(fr)<int(need*fps)+4:
        ok,f=cap.read()
        if not ok: break
        fr.append(f)
    return fr,fps
ease=lambda x:1-(1-np.clip(x,0,1))**3
def punch(t,beat_ts,amp=0.07,dec=0.18):
    """zoom bump that hits on each beat and decays"""
    z=0
    for bt in beat_ts:
        if t>=bt-1e-6: z=max(z,amp*np.exp(-(t-bt)/dec))
    return z

def render(fr,M_params):
    z,rot,dx,dy=M_params
    h,w=fr.shape[:2]; s=max(W/w,H/h)*z
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,s)
    M[0,2]+=W/2-w/2+dx; M[1,2]+=H/2-h/2+dy
    o=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    bl=cv2.GaussianBlur(o,(0,0),1.6); return cv2.addWeighted(o,1.45,bl,-0.45,0)   # mild unsharp after upscale

def whip(img,amt,direction):
    if amt<=0: return img
    k=int(5+amt*140)|1; ker=np.zeros((1,k),np.float32); ker[0,:]=1/k
    sh=int(direction*amt*W*0.5)
    img=cv2.warpAffine(img,np.float32([[1,0,sh],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return cv2.filter2D(img,-1,ker)

enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p',tmp_v],stdin=subprocess.PIPE)
NF=int(round(DUR*FPS)); WF=4   # whip frames each side
for i in range(NF):
    t=i/FPS
    k=max(j for j,(p,a,b) in enumerate(segs) if a<=t+1e-9)
    (src,st,nb,mv),a,b=segs[k]; L=b-a; u=(t-a)/L
    key=(src,st)
    if getattr(render,'key',None)!=key:
        speed_max=1.6 if mv=='ramp' else 1.0
        render.frames,render.fps=load(src,st,L*speed_max+0.2); render.key=key
    fr,sfps=render.frames,render.fps
    lt=t-a
    if mv=='ramp':      # speed ramp: 1.8x then 0.5x slow-mo, switch on the middle beat
        mid=L/2; stime=lt*1.8 if lt<mid else mid*1.8+(lt-mid)*0.5
    elif mv=='end': stime=lt*0.7
    else: stime=lt
    f=fr[min(int(stime*sfps),len(fr)-1)]
    bts=[x for x in beats if a-1e-6<=x<b]
    if mv=='hook':      # slow push-in with beat punches
        z=1.04+0.16*ease(u)+punch(t,[0.0]+bts,0.06); P=(z,0,0,0)
    elif mv=='punch':   # snap zoom: land tight on the cut, settle
        z=1.04+0.14*(1-ease(lt/0.3))+punch(t,bts[1:],0.05); P=(z,0,0,0)
    elif mv=='rotate':
        z=1.12+0.06*u+punch(t,bts[1:],0.05); P=(z,-3+6*ease(u),0,0)
    elif mv in('panl','panr'):
        sgn=-1 if mv=='panl' else 1; z=1.18+punch(t,bts[1:],0.04); P=(z,0,sgn*(-50+100*ease(u)),0)
    elif mv=='ramp':
        z=1.06+0.10*u+punch(t,bts,0.06); P=(z,0,0,0)
    else:               # end: gentle push-in, no punches
        z=1.04+0.08*ease(u); P=(z,0,0,-40)
    img=render(f,P)
    # whip pan out of segment k / into segment k+1
    if k in WHIP_AFTER and b-t<=WF/FPS+1e-6: img=whip(img,(1-(b-t)*FPS/WF)+0.25,-1)
    if k-1 in WHIP_AFTER and t-a<WF/FPS-1e-6: img=whip(img,1-(t-a)*FPS/WF,1)
    enc.stdin.write(img.tobytes())
enc.stdin.close(); enc.wait()

# ---------- 3. overlays + audio (ffmpeg) ----------
hook_end=cuts[1]; end_in=cuts[-2]
fade_st=DUR-1.5
fc=(f"[1:v]format=rgba,fade=t=out:st={hook_end-0.25:.2f}:d=0.25:alpha=1[h];"
    f"[2:v]format=rgba,fade=t=in:st={end_in+0.1:.2f}:d=0.3:alpha=1[e];"
    f"[0:v][h]overlay=0:0:enable='lte(t,{hook_end:.2f})'[v1];[v1][e]overlay=0:0:enable='gte(t,{end_in:.2f})',format=yuv420p[v];"
    f"[3:a]atrim=0:{DUR},asetpts=N/SR/TB,afade=t=in:st=0:d=0.02,afade=t=out:st={fade_st}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp_v,'-loop','1','-t',str(DUR),'-i',f'{HERE}/ov_hook.png',
    '-loop','1','-t',str(DUR),'-i',f'{HERE}/ov_end.png','-i',audio,'-filter_complex',fc,'-map','[v]','-map','[a]',
    '-c:v','libx264','-preset','slow','-crf','18','-r',str(FPS),'-c:a','aac','-b:a','192k','-t',str(DUR),
    '-movflags','+faststart',out],check=True)
os.remove(tmp_v); print('done',out)
