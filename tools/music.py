"""Fon musiqa (o'zimiz sintez qilamiz). Usage: python3 music.py seconds out.wav [seed] [style]
style: lofi (standart) | yangiyil (Jingle Bells kuyi — 1857, ommaviy mulk; qo'ng'iroqchalar) | quiz (soat chiqillashi bilan)"""
import sys, numpy as np, wave
sec = float(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
style = sys.argv[4] if len(sys.argv) > 4 else "lofi"
sr = 44100; n = int(sec * sr); t = np.arange(n) / sr
f = lambda m: 440 * 2 ** ((m - 69) / 12)
progs = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
rng = np.random.default_rng(seed); rot = seed % 4; progs = progs[rot:] + progs[:rot]
bar = 2.4
out_sig = np.zeros(n)
for i in range(int(sec / bar) + 1):
    s = int(i * bar * sr); e = min(n, int((i + 1) * bar * sr) + int(0.6 * sr))
    if s >= n: break
    tt = np.arange(e - s) / sr
    env = np.minimum(1, tt / 0.5) * np.exp(-tt / 3.0)
    ch = progs[i % 4]
    pad = sum(np.sin(2 * np.pi * f(m) * tt) + 0.3 * np.sin(2 * np.pi * f(m) * 2.003 * tt) for m in ch)
    bass = 0.8 * np.sin(2 * np.pi * f(ch[0] - 12) * tt) * np.exp(-tt / 1.2)
    out_sig[s:e] += (pad * 0.18 + bass) * env
    for k in range(8):  # gentle plucks
        ps = s + int(k * bar / 8 * sr)
        if ps >= n or rng.random() < 0.35: continue
        L = min(int(0.5 * sr), n - ps); pt = np.arange(L) / sr
        m = ch[rng.integers(0, 4)] + 12
        out_sig[ps:ps + L] += 0.25 * np.sin(2 * np.pi * f(m) * pt) * np.exp(-pt / 0.18)

if style == "yangiyil":
    out_sig *= 0.35  # pad yumshoq fon bo'lib qoladi
    q = 0.42 - 0.02 * (seed % 3)  # chorak nota uzunligi
    L1 = [(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4)]
    L2 = [(65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(64,1),(62,1),(62,1),(64,1),(62,2),(67,2)]
    L4 = L2[:9] + [(67,1),(67,1),(65,1),(62,1),(60,4)]
    mel = L1 + L2 + L1 + L4
    roots = [48,48,48,48, 53,48,43,43, 48,48,48,48, 53,48,43,48]
    tpos = 0.0; k = 0
    while tpos < sec:
        m, d = mel[k % len(mel)]; k += 1
        s0 = int(tpos * sr); Ln = min(int(1.2 * sr), n - s0)
        if Ln > 0:
            pt = np.arange(Ln) / sr; fr = f(m + 12)
            bell = (np.sin(2*np.pi*fr*pt) + 0.5*np.sin(2*np.pi*fr*2.76*pt)*np.exp(-pt/0.15) + 0.25*np.sin(2*np.pi*fr*5.4*pt)*np.exp(-pt/0.08))
            out_sig[s0:s0+Ln] += 0.55 * bell * np.exp(-pt / 0.45)
        tpos += d * q
    for b in range(int(sec / (4 * q)) + 1):  # bas + qo'ng'iroqchalar
        s0 = int(b * 4 * q * sr)
        if s0 >= n: break
        Ln = min(int(4 * q * sr), n - s0); pt = np.arange(Ln) / sr
        out_sig[s0:s0+Ln] += 0.5 * np.sin(2*np.pi*f(roots[b % 16] - 12)*pt) * np.exp(-pt / 0.8)
        for e8 in range(8):
            j0 = s0 + int(e8 * q / 2 * sr)
            if j0 >= n: break
            jl = min(int(0.07 * sr), n - j0)
            out_sig[j0:j0+jl] += 0.12 * rng.standard_normal(jl) * np.exp(-np.arange(jl) / sr / 0.02) * (1.0 if e8 % 2 else 0.6)
elif style == "quiz":
    for k in range(int(sec / 0.5) + 1):  # soat chiqillashi
        s0 = int(k * 0.5 * sr)
        if s0 >= n: break
        Ln = min(int(0.03 * sr), n - s0); pt = np.arange(Ln) / sr
        out_sig[s0:s0+Ln] += (0.35 if k % 2 else 0.25) * np.sin(2*np.pi*(2400 if k % 2 else 1800)*pt) * np.exp(-pt / 0.006)
out_sig *= 0.6 + 0.4 * np.minimum(1, t / 1.5) * np.minimum(1, (sec - t) / 1.5).clip(0)
out_sig = out_sig / np.max(np.abs(out_sig)) * 0.8
st = np.stack([out_sig, np.roll(out_sig, 300)], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
