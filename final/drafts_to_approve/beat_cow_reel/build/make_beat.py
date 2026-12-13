#!/usr/bin/env python3
"""Original placeholder beat (no third-party music), 120 BPM, 15 s.
6 bars of groove, then a final chord on bar 7 that rings out and fades (clean end)."""
import numpy as np, wave, sys
SR=44100; BPM=120; B=60/BPM; DUR=15.0
out=sys.argv[1] if len(sys.argv)>1 else 'placeholder_beat.wav'
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*(1-pan)/1.0; R[i:j]+=s*(1+pan)/1.0
def env(n,a=0.002,d=0.2):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def kick():
    n=int(.45*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.001,.18)
def clap():
    n=int(.25*SR); x=rng.standard_normal(n); e=env(n,.001,.06)
    for k in (0.01,0.02): e+=np.roll(env(n,.001,.012),int(k*SR))*.6
    return np.convolve(x,[1,-.9],'same')*e*.5
def hat(o=False):
    n=int((.25 if o else .06)*SR); x=rng.standard_normal(n)
    x=np.convolve(x,[1,-1],'same'); return x*env(n,.0005,.08 if o else .015)*.18
def tone(f,d,dec,harm=(1,.5,.25),g=1):
    n=int(d*SR); t=np.arange(n)/SR; s=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(harm))
    return s*env(n,.004,dec)*g
mid=lambda m:440*2**((m-69)/12)
prog=[(57,[69,72,76]),(53,[65,69,72]),(48,[67,72,76]),(55,[67,71,74])]  # Am F C G
bars=6
for bar in range(bars):
    t0=bar*4*B; root,ch=prog[bar%4]
    for b in range(4):
        add(kick(),t0+b*B,g=.9)
        if b in (1,3): add(clap(),t0+b*B,g=.7)
        add(hat(),t0+b*B+B/2,pan=.3); add(hat(),t0+b*B,pan=.3,g=.6)
        add(tone(mid(root-12),B*.9,.25,(1,.3)),t0+b*B,g=.35)
    arp=ch+[ch[1]+12]
    for k in range(8):
        add(tone(mid(arp[k%4]),.4,.18,(1,.4,.1)),t0+k*B/2,pan=(-.4 if k%2 else .4),g=.16)
    if bar==bars-1:  # little fill into ending
        for k in range(4): add(clap(),t0+3*B+k*B/4,g=.35+.1*k)
tend=bars*4*B   # 12.0 s: final hit
add(kick(),tend,g=1.0)
crash=rng.standard_normal(int(3*SR)); crash=np.convolve(crash,[1,-.7],'same')*env(len(crash),.001,1.1)*.12
add(crash,tend)
for m in [45,57,64,69,72,76]:
    add(tone(mid(m),3.0,1.3,(1,.35,.12)),tend,g=.18)
x=np.stack([L,R],1); x/=np.abs(x).max()*1.12
# fade last 1.5 s so nothing is cut mid-sound
fs=int(13.5*SR); x[fs:]*=np.linspace(1,0,N-fs)[:,None]**1.5
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print('wrote',out)
