"""Soft lo-fi background pad. Usage: python3 music.py seconds out.wav [seed]"""
import sys, numpy as np, wave
sec = float(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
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
out_sig *= 0.6 + 0.4 * np.minimum(1, t / 1.5) * np.minimum(1, (sec - t) / 1.5).clip(0)
out_sig = out_sig / np.max(np.abs(out_sig)) * 0.8
st = np.stack([out_sig, np.roll(out_sig, 300)], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
