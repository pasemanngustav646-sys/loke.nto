import json, subprocess, sys, numpy as np
V=sys.argv[1]; SPEC=json.load(open(f'{V}/spec.json')); EV=json.load(open(f'{V}/events.json')); M=SPEC['music']
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
T = {x['id']: (x['start'], x['end']) for x in json.load(open(f'{V}/schedule.json'))}
D = float(open(f'{V}/dur.txt').read())
N = int(D * SR)
rng = np.random.default_rng(M['seed'])
t = np.arange(N) / SR

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a, r):
    e = np.ones(n); A = int(a * SR); R = int(r * SR)
    if A: e[:A] = np.linspace(0, 1, A)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
def add(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf): return
    x = x[:len(buf) - i]
    buf[i:i + len(x)] += g * x

L = np.zeros(N); R = np.zeros(N)
s = lambda k: T[k][0]; e = lambda k: T[k][1]
cut = [0] + EV['cuts']
TZ = EV['impacts']; tz = TZ[0] if TZ else -99
drop = tz if TZ else cut[2]

# ---- pad: Dm9 - Bbmaj7 - Fmaj7/A - C6sus, 4 beats @ 92bpm, 2 bars per chord
bpm = M['bpm']; beat = 60 / bpm; bar = 4 * beat
chords = M['prog']
cl = 2 * bar
k = 0; t0 = 0.0
while t0 < D + 1:
    ch = chords[k % 4]; n = int((cl + 1.2) * SR); tt = np.arange(n) / SR
    for j, m in enumerate(ch):
        f = mtof(m)
        for det, pan in ((-0.09, 0.2), (0.09, 0.8)):
            ph = rng.uniform(0, 6.28)
            x = 2 * ((tt * f * (1 + det / 100) + ph / 6.28) % 1) - 1   # saw
            x = lp(x, 1400 + 600 * np.sin(k + j), 2) * env(n, 1.1, 1.2) * (0.05 if j else 0.07)
            add(L, x * (1 - pan) * 2, t0); add(R, x * pan * 2, t0)
    # sub bass root
    f = mtof(ch[0] - 12); x = np.sin(2 * np.pi * f * tt) * env(n, .4, 1.0) * .16
    if t0 >= cut[1] - 0.5: add(L, x, t0); add(R, x, t0)
    t0 += cl; k += 1

# ---- shimmer arpeggio (bell), 8th notes, from S1 onwards quietly
def bell(f, d=1.6):
    n = int(d * SR); tt = np.arange(n) / SR
    x = (np.sin(2*np.pi*f*tt) + .35*np.sin(2*np.pi*f*2.01*tt) + .12*np.sin(2*np.pi*f*3.98*tt)) * np.exp(-tt * 3.2)
    return x * env(n, .004, .05)
arp = [0, 7, 12, 14, 16, 12, 7, 14]
i = 0; tb = 0.0
while tb < D:
    ch = chords[int(tb // cl) % 4]; m = ch[1] + 12 + arp[i % 8] - 7 + (5 if i % 16 >= 8 else 0)
    g = 0.035 if tb < cut[2] else 0.05
    if not (tz - .9 < tb < tz + .1):
        x = bell(mtof(m)); p = 0.5 + 0.35 * np.sin(i * 1.3)
        add(L, x * (1 - p) * 2 * g, tb); add(R, x * p * 2 * g, tb)
    tb += beat / 2; i += 1

# ---- drums: soft kick from S2, hats + clap after 0 € hit
def kick():
    n = int(.45 * SR); tt = np.arange(n) / SR
    f = 46 + 90 * np.exp(-tt * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-tt * 7) * .55
def hat(d=.05):
    n = int(d * SR); return hp(rng.standard_normal(n), 7000, 4) * np.exp(-np.arange(n) / SR * 70) * .1
def clap():
    n = int(.25 * SR); x = bp(rng.standard_normal(n), 900, 3500) * np.exp(-np.arange(n) / SR * 18)
    for o in (0.0, .011, .022): pass
    return x * .22
K = kick(); tb = 0.0; bi = 0
while tb < D:
    stop = cut[-1] - .1 < tb < s('d2') + .2 or (tz - 1.2 < tb < tz)
    if tb >= cut[1] and not stop and tb < D - 1.2:
        if bi % 4 in (0, 2) or (tb > drop and bi % 8 == 7): add(L, K, tb); add(R, K, tb)
        if tb > drop:
            if bi % 4 in (1, 3): c = clap(); add(L, c, tb); add(R, c * .9, tb)
            for h in (0, .5):
                x = hat(); add(L, x * .8, tb + h * beat); add(R, x, tb + h * beat)
    tb += beat; bi += 1

# ---- sfx
def whoosh(d=.7, up=True):
    n = int(d * SR); x = rng.standard_normal(n); out = np.zeros(n); seg = n // 24
    for q in range(24):
        a, b = q * seg, (q + 1) * seg; fr = q / 23 if up else 1 - q / 23
        out[a:b] = bp(x[a:b], 300 + 5000 * fr, 600 + 9000 * fr)
    return lp(out, 9000) * np.sin(np.linspace(0, np.pi, n)) ** 2 * .35
for c in cut[1:]:
    w = whoosh(); add(L, w, c - .35); add(R, w[::-1] * .0 + w * .9, c - .33)
def pop(f=900, d=.18, g=.2):
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.exp(-tt * 40))) / SR) * np.exp(-tt * 22) * g
for tz_ in TZ:
    n = int(1.6 * SR); tt = np.arange(n) / SR
    rs = bp(rng.standard_normal(n), 800, 6000) * (tt / 1.6) ** 2.5 * .28
    tone = np.sin(2 * np.pi * np.cumsum(200 + 700 * (tt / 1.6) ** 2) / SR) * (tt / 1.6) ** 3 * .06
    add(L, rs + tone, tz_ - 1.4); add(R, rs + tone, tz_ - 1.4)
    n = int(2.2 * SR); tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 70 * np.exp(-tt * 9)) / SR) * np.exp(-tt * 2.2) * .8
    crash = hp(rng.standard_normal(n), 3000) * np.exp(-tt * 2.6) * .12
    add(L, boom + crash, tz_ + .2); add(R, boom + crash * .9, tz_ + .2)
for a_, b_ in EV['typing']:
    for q in range(20):
        tc = a_ + q * ((b_ - a_) / 20)
        x = bp(rng.standard_normal(int(.02 * SR)), 2000, 6000) * np.exp(-np.arange(int(.02 * SR)) / SR * 300) * .12
        add(L, x, tc); add(R, x, tc)
for j, tp in enumerate(EV['pops']):
    p = pop(700 + 90 * (j % 5), .22, .2); b2_ = bell(mtof(chords[0][1] + 24 + [0, 2, 4, 7, 9][j % 5]), .6) * .07
    for x_ in (p, b2_): add(L, x_, tp); add(R, x_, tp)
for ts_ in EV.get('stamps', []):
    n = int(.6 * SR); tt = np.arange(n) / SR
    th = np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-tt * 25)) / SR) * np.exp(-tt * 9) * .7 + bp(rng.standard_normal(n), 200, 2500) * np.exp(-tt * 30) * .35
    add(L, th, ts_); add(R, th, ts_)
for ts_ in EV.get('swoosh', []):
    w = whoosh(.9); add(L, w * 1.3, ts_ - .2); add(R, w * 1.3, ts_ - .18)
ch = sum(bell(mtof(m), 2.5) for m in (77, 81, 84, 88)) * .07
add(L, ch, EV['chime']); add(R, ch, EV['chime'] + .02)
add(L, pop(500, .3, .25), EV['btn']); add(R, pop(500, .3, .25), EV['btn'])
# end: final pad swell already present; fade at end
fade = np.ones(N); fn = int(1.4 * SR); fade[-fn:] = np.linspace(1, 0, fn) ** 1.5
fi = int(.25 * SR); fade[:fi] *= np.linspace(0, 1, fi)
mus = np.stack([L, R]) * fade

# ---- VO
vo = np.zeros(N)
for k, (a, b) in T.items():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f'{V}/proc/{k}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
    add(vo, x, a)
# ducking envelope
envl = np.abs(vo); w = int(.05 * SR); envl = np.convolve(envl, np.ones(w) / w, 'same')
g = np.clip(envl / (np.percentile(envl[envl > 1e-4], 60) + 1e-9), 0, 1)
att = int(.12 * SR); g = np.convolve(g, np.ones(att) / att, 'same')
duck = 1 - .55 * np.clip(g, 0, 1)
mus = mus * duck
# small room reverb on vo
ir_n = int(.6 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 9); ir = lp(ir, 5000); ir /= np.abs(ir).sum() / 6
wet = fftconvolve(vo, ir)[:N] * .07
voS = np.stack([vo + wet, vo + np.roll(wet, 240)])
mix = voS * 1.0 + mus * 0.55
mix /= np.abs(mix).max() / .9
import scipy.io.wavfile as wf
wf.write(f'{V}/mix_raw.wav', SR, (mix.T * 32767).astype(np.int16))
print('ok', mix.shape)
