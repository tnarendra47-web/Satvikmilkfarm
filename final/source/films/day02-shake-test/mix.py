"""Score + foley for the Day 1 reel. Kalimba/glock are modal synths written here (no samples)."""
import json, sys, numpy as np
LIB = sys.argv[1]; sys.path.insert(0, LIB + '/core/audio')
from sfx import *
import soundfile as sf
DUR = 28.5; N = int(DUR * SR); L = np.zeros(N); R = np.zeros(N)
def put(x, at, g=1.0, pan=0.0):
    i = int(at * SR); x = x[:max(0, N - i)] * g
    L[i:i + len(x)] += x * np.sqrt((1 - pan) / 2) * 1.41; R[i:i + len(x)] += x * np.sqrt((1 + pan) / 2) * 1.41
def kal(f, d=2.2, v=1.0):
    tt = t_(d); x = sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / tau) for m, a, tau in [(1, 1, .9), (5.93, .25, .12), (16.6, .08, .03)])
    x += hp(noise(d), 3000) * np.exp(-tt / .004) * .25
    return lp(x, 6000) * v * np.minimum(1, tt / .002)
def glock(f, d=3.0, v=1.0):
    tt = t_(d); return sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / tau) for m, a, tau in [(1, 1, 1.6), (2.76, .3, .4), (5.4, .12, .15)]) * v
def pad(f, d, v=1.0):
    tt = t_(d); x = sum(np.sin(2 * np.pi * f * m * tt + m) * a for m, a in [(1, 1), (2.001, .35), (3.002, .12), (1.5, .2)])
    e = np.minimum(1, tt / 1.2) * np.minimum(1, (d - tt) / 1.0); return lp(x, 1800) * e * v
nt = lambda n: 440 * 2 ** ((n - 69) / 12)
B = 60 / 90  # beat
# A: kalimba motif 0 – 9.6 (C pentatonic), pad under it
mot = [72, 76, 79, 76, 74, 72, 69, 72]
for bar in range(4):
    for i, n in enumerate(mot):
        at = .1 + bar * 8 * B / 2 + i * B / 2 if False else .1 + (bar * 8 + i) * B / 2
        if at < 9.4: put(kal(nt(n - (2 if bar == 2 and i > 3 else 0))), at, .32 * (1 if i % 4 == 0 else .7), pan=(-.3 if i % 2 else .3))
put(pad(nt(48), 9.6), .1, .12); put(pad(nt(55), 9.6), .1, .07)
# breath 9.6–10.5: silence. B: glock re-enters on the race, sparse
for i, n in enumerate([79, 76, 72, 74, 76, 79, 81, 79]):
    put(glock(nt(n)), 10.5 + i * B * 1.5, .18, pan=.2 * (-1) ** i)
put(pad(nt(45), 9.1, .9), 10.5, .08)
# C: resolve on the mist and the end card
for n, d in [(60, 0), (64, .08), (67, .16), (72, .24)]: put(kal(nt(n), 3), 19.6 + d, .3)
put(pad(nt(48), 7.4), 19.6, .12); put(pad(nt(52), 7.4), 19.6, .07)
for i, n in enumerate([72, 76, 79, 84]): put(glock(nt(n), 3.5), 22.9 + i * .3, .13)
# foley from the page's events
EV = json.load(open('events.json'))['ev']
for e in EV:
    t, ty = e['t'], e['type']
    if ty == 'pencil':
        d = e['d']; x = bp(noise(d), 2500, 7000) * (0.6 + .4 * np.abs(np.sin(2 * np.pi * 7 * t_(d)))) * np.minimum(1, t_(d) / .05) * np.minimum(1, (d - t_(d)) / .1)
        put(x, t, .05)
    elif ty == 'brush':
        d = e['d']; tt = t_(d); x = bp(noise(d), 500, 3500) * (.6 + .4 * np.sin(2 * np.pi * 9 * tt)) * np.sin(np.pi * tt / d)
        put(x, t, .09)
    elif ty in ('plink', 'drip'):
        d = .35; tt = t_(d); f = 900 * np.exp(-tt / .03) + 700 if ty == 'plink' else 1300 * np.exp(-tt / .02) + 900
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .06); put(x, t, .35 if ty == 'plink' else .22)
    elif ty == 'slide':
        d = e['d']; tt = t_(d); x = bp(noise(d), 1500, 6000) * (tt / d) ** 1.5 * np.minimum(1, (d - tt) / .1); put(x, t, .12, pan=.25)
    elif ty == 'crawl':
        d = e['d']; tt = t_(d); x = lp(noise(d), 400) * np.sin(np.pi * tt / d) ** .5; put(x, t, .05, pan=-.25)
    elif ty == 'stamp':
        put(thump(.8, 110), t, .3); put(click(.6, .5), t, .08)
    elif ty == 'thump':
        put(thump(1, 70), t, .35)
    elif ty == 'mist':
        d = e['d']; tt = t_(d); x = lp(noise(d), 1200) * np.sin(np.pi * tt / d) ** 2; put(x, t, .14)
# room tone
room = lp(noise(DUR), 300) * .006; L += room[:N]; R += room[:N]
# short reverb
ir = noise(.8) * np.exp(-t_(.8) / .18); ir = lp(ir, 5000); ir /= np.abs(ir).sum() / 6
from scipy.signal import fftconvolve
L = L + fftconvolve(L, ir)[:N] * .18; R = R + fftconvolve(R, ir[::-1])[:N] * .18
st = np.stack([L, R], 1); st = st / np.abs(st).max() * .89
sf.write('mix.wav', st.astype(np.float32), SR); print('mix.wav', st.shape)
