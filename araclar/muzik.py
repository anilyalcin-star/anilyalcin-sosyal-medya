"""Telifsiz, sözsüz müzik üretici. Stiller: gitar, piyano_yayli, lofi, sinematik, enerjik, funk, tropikal, trap, derin_house.
Kullanım: python3 -I muzik.py <stil> <süre_sn> <çıktı.wav> [tohum]"""
import sys, wave, numpy as np
style, dur, outp = sys.argv[1], float(sys.argv[2]), sys.argv[3]
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
rng = np.random.default_rng(seed)
sr = 44100; n = int(sr * dur); t = np.arange(n) / sr
def hz(m): return 440 * 2 ** ((m - 69) / 12)
mix = np.zeros((n, 2))
def add(sig, start, pan=0.0, gain=1.0):
    s = int(start * sr)
    if s >= n: return
    e = min(n, s + len(sig)); seg = sig[:e - s] * gain
    mix[s:e, 0] += seg * (1 - pan) * 0.5 * 2 ** 0.5
    mix[s:e, 1] += seg * (1 + pan) * 0.5 * 2 ** 0.5

def pluck(f, length=2.5, bright=0.5):
    # Karplus-Strong telli çalgı
    N = int(sr / f); buf = rng.uniform(-1, 1, N) * 0.5
    out = np.zeros(int(length * sr)); idx = 0
    for i in range(len(out)):
        a = buf[idx]; b = buf[(idx + 1) % N]
        out[i] = a; buf[idx] = (bright * a + (1 - bright) * b) * 0.996
        idx = (idx + 1) % N
    return out

def epiano(f, length=3.0):
    tt = np.arange(int(length * sr)) / sr
    env = np.exp(-tt * 1.3) * np.minimum(1, tt / 0.005)
    mod = np.sin(2 * np.pi * f * 2 * tt) * 1.2 * np.exp(-tt * 3)
    return (np.sin(2 * np.pi * f * tt + mod) + 0.25 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 2)) * env

def strings(f, length):
    tt = np.arange(int(length * sr)) / sr
    env = np.minimum(1, tt / 1.5) * np.minimum(1, (length - tt) / 1.2)
    vib = 0.003 * np.sin(2 * np.pi * 5 * tt)
    sig = sum(np.sin(2 * np.pi * f * (1 + d + vib) * tt) for d in (-0.004, 0, 0.004))
    sig += 0.4 * sum(np.sin(2 * np.pi * 2 * f * (1 + d) * tt) for d in (-0.003, 0.003))
    return sig * env / 4

def soft_kick(length=0.4):
    tt = np.arange(int(length * sr)) / sr
    f = 90 * np.exp(-tt * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 9)

def brush(length=0.18):
    tt = np.arange(int(length * sr)) / sr
    return rng.uniform(-1, 1, len(tt)) * np.exp(-tt * 30) * 0.3

if style == 'gitar':
    # Re majör, 84 BPM, akustik gitar arpejleri + yumuşak bas
    bpm = 84; beat = 60 / bpm
    prog = [[50, 57, 62, 66, 69], [45, 52, 57, 61, 64], [47, 54, 59, 62, 66], [43, 50, 55, 59, 62]]  # D A Bm G
    pattern = [0, 2, 3, 4, 3, 2, 3, 4]
    bar = 4 * beat; b = 0; tm = 0
    while tm < dur:
        ch = prog[b % 4]
        add(pluck(hz(ch[0] - 12), 3.5, 0.3), tm, -0.1, 0.55)
        for k, p in enumerate(pattern):
            add(pluck(hz(ch[p]), 2.2, 0.55), tm + k * beat / 2, 0.25 if k % 2 else -0.25, 0.32)
        tm += bar; b += 1
elif style == 'piyano_yayli':
    # Fa majör, 66 BPM, piyano melodisi + yaylı arka plan
    bpm = 66; beat = 60 / bpm; bar = 4 * beat
    prog = [[41, 53, 57, 60, 65], [38, 50, 53, 57, 62], [46, 50, 53, 58, 62], [36, 48, 52, 55, 60]]  # F Dm Bb C
    melody = [[72, 69, 67, 65], [69, 65, 64, 62], [70, 69, 65, 62], [67, 64, 65, 67]]
    b = 0; tm = 0
    while tm < dur:
        ch = prog[b % 4]
        for m in ch[1:]:
            add(strings(hz(m), bar + 1.0), tm, rng.uniform(-0.4, 0.4), 0.10)
        add(epiano(hz(ch[0]), bar), tm, 0, 0.35)
        for k, m in enumerate(melody[b % 4]):
            add(epiano(hz(m), 2.5), tm + k * beat + rng.uniform(0, 0.03), 0.15, 0.30)
        tm += bar; b += 1
elif style == 'lofi':
    # Mi bemol majör, 72 BPM, elektrik piyano akorları + yumuşak davul + bas
    bpm = 72; beat = 60 / bpm; bar = 4 * beat
    prog = [[51, 58, 62, 65, 70], [48, 55, 58, 63, 67], [44, 51, 55, 60, 63], [46, 53, 56, 60, 65]]  # Ebmaj9 Cm7 Abmaj7 Bb7sus
    b = 0; tm = 0
    while tm < dur:
        ch = prog[b % 4]
        for k in (0, 2.5):
            for m in ch[1:]:
                add(epiano(hz(m), 2.6), tm + k * beat + rng.uniform(0, 0.02), rng.uniform(-0.3, 0.3), 0.13)
        for k in (0, 2):
            add(epiano(hz(ch[0] - 12), 1.8) , tm + k * beat, 0, 0.35)
        if tm > 2 * bar - 0.1:
            for k in (0, 2.5): add(soft_kick(), tm + k * beat, 0, 0.35)
            for k in (1, 3): add(brush(), tm + k * beat, 0.2, 0.5)
            for k in range(8): add(brush(0.06) * 0.4, tm + k * beat / 2 + beat / 4, -0.3, 0.35)
        tm += bar; b += 1
elif style == 'sinematik':
    # La minör, 100 BPM: nabız gibi atan synth, yükselen arpej, pad ve hafif davul (dikkat çekici, sözsüz)
    bpm = 100; beat = 60 / bpm; bar = 4 * beat
    prog = [[45, 57, 60, 64, 69], [41, 53, 57, 60, 65], [36, 48, 52, 55, 60], [43, 55, 59, 62, 67]]  # Am F C G
    b = 0; tm = 0
    def pulse(f, length):
        tt = np.arange(int(length * sr)) / sr
        saw = sum(np.sin(2 * np.pi * f * k * tt) / k for k in range(1, 7))
        return saw * np.exp(-tt * 6) * np.minimum(1, tt / 0.004)
    while tm < dur:
        ch = prog[b % 4]
        for m in ch[1:]:
            add(strings(hz(m), bar + 1.0), tm, rng.uniform(-0.5, 0.5), 0.08)
        for k in range(8):
            add(pulse(hz(ch[0]), beat / 2), tm + k * beat / 2, 0, 0.16 if tm > bar - 0.1 else 0.10)
        if tm > 2 * bar - 0.1:
            arp = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[4] + 12] * 4
            for k, m in enumerate(arp):
                add(epiano(hz(m), 0.9), tm + k * beat / 4, 0.35 if k % 2 else -0.35, 0.10)
        if tm > bar - 0.1:
            for k in (0, 2): add(soft_kick(0.5), tm + k * beat, 0, 0.55)
            for k in (1, 3): add(brush(0.25) * 1.4, tm + k * beat, 0.1, 0.6)
            for k in range(8): add(brush(0.05) * 0.5, tm + k * beat / 2 + beat / 4, -0.2, 0.4)
        tm += bar; b += 1
elif style == 'enerjik':
    # Re majör, 122 BPM: dörtlük kick, el çırpma, offbeat hi-hat, sekizlik bas, pluck arpej ve akor vuruşları (hareketli, sözsüz)
    bpm = 122; beat = 60 / bpm; bar = 4 * beat
    prog = [[38, 62, 66, 69, 74], [45, 61, 64, 69, 73], [47, 62, 66, 71, 74], [43, 62, 67, 71, 74]]  # D A Bm G
    def synth(f, length, decay=8.0, harm=8):
        tt = np.arange(int(length * sr)) / sr
        sig = sum(np.sin(2 * np.pi * f * (1 + d) * k * tt) / k for k in range(1, harm) for d in (-0.003, 0.003))
        return sig * np.exp(-tt * decay) * np.minimum(1, tt / 0.003) / 2
    def kick(length=0.35):
        tt = np.arange(int(length * sr)) / sr
        f = 150 * np.exp(-tt * 30) + 48
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 8)
    def clap(length=0.2):
        tt = np.arange(int(length * sr)) / sr
        x = rng.uniform(-1, 1, len(tt)) * np.exp(-tt * 22)
        return np.diff(x, prepend=0) * 0.8
    def hat(length=0.08, dec=60):
        tt = np.arange(int(length * sr)) / sr
        x = rng.uniform(-1, 1, len(tt)); x = np.diff(x, prepend=0)
        return x * np.exp(-tt * dec) * 0.5
    b = 0; tm = 0
    while tm < dur:
        ch = prog[b % 4]
        full = tm > 2 * bar - 0.1
        for k in range(8):  # sekizlik bas
            add(synth(hz(ch[0]), beat / 2, 7, 5), tm + k * beat / 2, 0, 0.30 if full else 0.18)
        arp = [ch[1], ch[2], ch[3], ch[4], ch[3], ch[2], ch[3], ch[4]] * 2
        for k, m in enumerate(arp):  # onaltılık pluck arpej
            add(synth(hz(m + 12), 0.25, 14, 6), tm + k * beat / 4, 0.35 if k % 2 else -0.35, 0.10)
        if full:
            for k in (0, 1.5, 3, 3.5 if b % 2 else 2.5):  # senkoplu akor vuruşları
                for m in ch[1:]:
                    add(synth(hz(m), 0.4, 6, 8), tm + k * beat, rng.uniform(-0.3, 0.3), 0.05)
            for k in range(4): add(kick(), tm + k * beat, 0, 0.75)
            for k in (1, 3): add(clap(), tm + k * beat, 0.05, 0.55)
            for k in range(4): add(hat(0.12, 30), tm + k * beat + beat / 2, 0.25, 0.35)
            for k in range(16): add(hat(), tm + k * beat / 4, -0.25, 0.12)
        elif tm > bar - 0.1:
            for k in range(4): add(kick(), tm + k * beat, 0, 0.5)
        tm += bar; b += 1
elif style == 'funk':
    # Mi minör dorian, 112 BPM: slap bas, klavinet vuruşları, disko hi-hat, bakır (brass) vuruşları ve akılda kalan melodi (eğlenceli, sözsüz)
    bpm = 112; beat = 60 / bpm; bar = 4 * beat; s16 = beat / 4
    prog = [(40, [64, 67, 71, 74]), (45, [64, 69, 72, 76]), (40, [64, 67, 71, 74]), (47, [66, 69, 71, 75])]  # Em9 A9 Em9 B7
    def tone(f, length, dec, harm=6, bright=1.0):
        tt = np.arange(int(length * sr)) / sr
        sig = sum(np.sin(2 * np.pi * f * k * tt) * (bright ** (k - 1)) / k for k in range(1, harm + 1))
        return sig * np.exp(-tt * dec) * np.minimum(1, tt / 0.002)
    def kick():
        tt = np.arange(int(0.3 * sr)) / sr; f = 130 * np.exp(-tt * 28) + 50
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 9)
    def snare():
        tt = np.arange(int(0.22 * sr)) / sr
        return (rng.uniform(-1, 1, len(tt)) * 0.7 + np.sin(2 * np.pi * 190 * tt) * 0.5) * np.exp(-tt * 18)
    def hat(open_=False):
        L = 0.18 if open_ else 0.05; tt = np.arange(int(L * sr)) / sr
        x = np.diff(rng.uniform(-1, 1, len(tt)), prepend=0); return x * np.exp(-tt * (14 if open_ else 70))
    bassline = [0, None, 12, 0, None, 0, 10, None, 0, None, 12, None, 7, None, 10, 12]  # onaltılık slap deseni
    hook = [(0, 76), (3, 74), (6, 71), (8, 74), (10, 76), (12, 79), (14, 76)]
    b = 0; tm = 0
    while tm < dur:
        root, ch = prog[b % 4]; full = tm > bar - 0.1
        for k, iv in enumerate(bassline):
            if iv is None: continue
            add(tone(hz(root + iv), s16 * 1.6, 9, 7, 0.75), tm + k * s16, 0, 0.42)
        for k in (2, 6, 10, 14):  # klavinet: offbeat vuruşlar
            for m in ch: add(tone(hz(m), 0.12, 25, 8, 0.85), tm + k * s16, 0.3, 0.05)
        if full:
            for k in range(4): add(kick(), tm + k * beat, 0, 0.8)
            for k in (1, 3): add(snare(), tm + k * beat, 0.05, 0.45)
            for k in range(4): add(hat(True), tm + k * beat + beat / 2, 0.25, 0.3)
            for k in range(16):
                if k % 2: add(hat(), tm + k * s16, -0.25, 0.14)
            if b % 2 == 0:  # bakır vuruşları
                for m in ch[:3]: add(tone(hz(m), 0.35, 5, 9, 0.9), tm, rng.uniform(-0.2, 0.2), 0.06)
                for m in ch[:3]: add(tone(hz(m), 0.25, 7, 9, 0.9), tm + 1.5 * beat, rng.uniform(-0.2, 0.2), 0.05)
        if tm > 2 * bar - 0.1:
            shift = 0 if b % 4 != 1 else 2
            for k, m in hook: add(tone(hz(m + shift), s16 * 1.8, 6, 4, 0.6), tm + k * s16, -0.1, 0.16)
        tm += bar; b += 1
elif style == 'tropikal':
    # Sol majör, 104 BPM: marimba melodisi, yumuşak four-on-the-floor, shaker, sıcak bas ve pad (neşeli, yaz havası, sözsüz)
    bpm = 104; beat = 60 / bpm; bar = 4 * beat; s16 = beat / 4
    prog = [(43, [67, 71, 74]), (40, [64, 67, 71]), (36, [64, 67, 72]), (38, [66, 69, 74])]  # G Em C D
    def marimba(f, length=0.5):
        tt = np.arange(int(length * sr)) / sr
        return (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 4 * tt) * np.exp(-tt * 30)) * np.exp(-tt * 9) * np.minimum(1, tt / 0.002)
    def kick():
        tt = np.arange(int(0.3 * sr)) / sr; f = 110 * np.exp(-tt * 25) + 48
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 10)
    def shaker():
        tt = np.arange(int(0.07 * sr)) / sr; x = np.diff(rng.uniform(-1, 1, len(tt)), prepend=0)
        return x * np.minimum(1, tt / 0.015) * np.exp(-tt * 45)
    def snap():
        tt = np.arange(int(0.12 * sr)) / sr; return rng.uniform(-1, 1, len(tt)) * np.exp(-tt * 40)
    mel = [[0, 2, None, 1, None, 2, 0, None], [1, None, 2, None, 0, 1, None, 2]]
    b = 0; tm = 0
    while tm < dur:
        root, ch = prog[b % 4]; full = tm > bar - 0.1
        for m in ch: add(strings(hz(m), bar + .5), tm, rng.uniform(-.4, .4), 0.06)
        for k in (0, 3, 6, 8, 11, 14): add(marimba(hz(root), 0.4) * 1.2, tm + k * s16, 0, 0.30)
        pat = mel[b % 2]
        for k in range(16):
            iv = pat[(k // 2) % 8] if k % 2 == 0 else None
            if iv is None: continue
            add(marimba(hz(ch[iv] + 12)), tm + k * s16 + (0.012 if k % 4 == 2 else 0), 0.3 if k % 4 else -0.3, 0.22)
        if full:
            for k in range(4): add(kick(), tm + k * beat, 0, 0.6)
            for k in (1, 3): add(snap(), tm + k * beat, 0.1, 0.25)
            for k in range(16): add(shaker(), tm + k * s16, -0.35, 0.10 if k % 2 else 0.05)
        tm += bar; b += 1
elif style == 'trap':
    # Fa minör, 140 BPM (yarım tempo hissi): 808 bas kaymaları, hi-hat rulolar, sert snare, karanlık-parlak synth (modern, kinetik videolar için)
    bpm = 140; beat = 60 / bpm; bar = 4 * beat; s16 = beat / 4
    prog = [(41, [65, 68, 72]), (37, [65, 68, 73]), (44, [63, 68, 72]), (39, [63, 67, 70])]  # Fm Db Ab Eb
    def k808(f, length):
        tt = np.arange(int(length * sr)) / sr; fr = f * (1 + 1.5 * np.exp(-tt * 40))
        sig = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(fr) / sr)); return sig * np.exp(-tt * 1.8) * np.minimum(1, tt / 0.003)
    def snare():
        tt = np.arange(int(0.25 * sr)) / sr
        return (rng.uniform(-1, 1, len(tt)) * 0.8 + np.sin(2 * np.pi * 200 * tt) * 0.4) * np.exp(-tt * 14)
    def hat(L=0.04):
        tt = np.arange(int(L * sr)) / sr; return np.diff(rng.uniform(-1, 1, len(tt)), prepend=0) * np.exp(-tt * 80)
    def bell(f, length=0.6):
        tt = np.arange(int(length * sr)) / sr
        return (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 6)) * np.exp(-tt * 4) * np.minimum(1, tt / 0.002)
    mel = [0, 2, 1, 2, 0, 1, 2, 1]
    b = 0; tm = 0
    while tm < dur:
        root, ch = prog[b % 4]; full = tm > bar - 0.1
        for m in ch: add(strings(hz(m), bar + .4), tm, rng.uniform(-.4, .4), 0.05)
        for k, iv in enumerate(mel): add(bell(hz(ch[iv] + 12)), tm + k * beat / 2, 0.3 if k % 2 else -0.3, 0.12)
        if full:
            for k, L in ((0, 1.2), (1.75, .5), (2.5, 1.0)): add(k808(hz(root - 12 if root > 40 else root), L), tm + k * beat, 0, 0.55)
            add(snare(), tm + 2 * beat, 0.05, 0.5)
            for k in range(16):
                if b % 2 == 1 and k >= 12:
                    for r in range(3): add(hat(0.03), tm + k * s16 + r * s16 / 3, -0.2, 0.18)
                else: add(hat(), tm + k * s16, -0.2, 0.2 if k % 2 == 0 else 0.12)
        tm += bar; b += 1
elif style == 'derin_house':
    # 120 BPM derin house: ilk 4 ölçü pad + arpej (uzay girişi), sonra davul, bas ve akor vuruşları
    bpm = 120; beat = 60 / bpm; bar = 4 * beat; s16 = beat / 4
    prog = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 64]]  # Am7 Fmaj7 Cmaj7 G6
    def hk():
        tt = np.arange(int(0.32 * sr)) / sr
        f = 110 * np.exp(-tt * 30) + 48
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 10)
    def ohat():
        tt = np.arange(int(0.12 * sr)) / sr
        nz = rng.uniform(-1, 1, len(tt)); nz = np.diff(np.r_[0, nz])
        return nz * np.exp(-tt * 28) * 0.5
    def clap():
        tt = np.arange(int(0.18 * sr)) / sr
        nz = rng.uniform(-1, 1, len(tt))
        env = sum(np.exp(-np.maximum(0, tt - d) * 40) * (tt >= d) for d in (0, 0.01, 0.02))
        return nz * env * 0.35
    def bassn(f, length):
        tt = np.arange(int(length * sr)) / sr
        env = np.minimum(1, tt / 0.005) * np.exp(-tt * 4)
        return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * env
    drop = 4 * bar; b = 0; tm = 0
    while tm < dur:
        ch = prog[b % 4]
        for m in ch: add(strings(hz(m), bar + 0.3), tm, -0.2 + 0.13 * ch.index(m), 0.35 if tm < drop else 0.22)
        for k in range(8):  # arpej
            add(pluck(hz(ch[[0, 2, 1, 3, 2, 1, 3, 2][k]] + 12), 1.2, 0.7), tm + k * beat / 2, 0.35 if k % 2 else -0.35, 0.16)
        if tm >= drop:
            for q in range(4):
                add(hk(), tm + q * beat, 0, 0.75)
                add(ohat(), tm + q * beat + beat / 2, 0.25, 0.32)
                if q in (1, 3): add(clap(), tm + q * beat, -0.1, 0.5)
                add(bassn(hz(ch[0] - 24), beat * 0.45), tm + q * beat + beat / 2, 0, 0.55)
            for st in (0, 1.5, 2.5):
                for m in ch: add(epiano(hz(m), 0.4), tm + st * beat, 0.15, 0.13)
        elif tm >= drop - bar:  # yükselen gerilim
            for k in range(16): add(ohat(), tm + k * s16, 0, 0.05 + 0.25 * k / 16)
        tm += bar; b += 1
else:
    raise SystemExit('bilinmeyen stil')

# basit oda yankısı
rev = mix.copy()
for dl, g in [(0.089, 0.30), (0.137, 0.24), (0.211, 0.18), (0.293, 0.13), (0.41, 0.09)]:
    k = int(dl * sr); rev[k:] += mix[:-k] * g
# lofi için hafif sıcaklık (alçak geçiren)
if style == 'lofi':
    a = 0.15
    for ch in (0, 1):
        x = rev[:, ch]; y = np.zeros_like(x)
        for i in range(1, len(x)): y[i] = y[i - 1] + a * (x[i] - y[i - 1])
        rev[:, ch] = y
fade = np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 2.5)
rev *= fade[:, None]
rev /= np.max(np.abs(rev)) + 1e-9; rev *= 0.7
w = wave.open(outp, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((rev * 32767).astype('<i2').tobytes()); w.close()
print('ok', style, outp)
