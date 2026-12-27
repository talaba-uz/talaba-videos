"""Fon musiqa (o'zimiz sintez qilamiz). Usage: python3 music.py seconds out.wav [seed] [style]
style: lofi (standart) | yangiyil (Jingle Bells kuyi — 1857, ommaviy mulk; qo'ng'iroqchalar) | quiz (soat chiqillashi bilan) | shchedryk (Carol of the Bells kuyi, 1916, ommaviy mulk) | pop (o'zimiz yozgan quvnoq ritm) | hikoya (tinch sharqona, dutorga o'xshash — hikoya videolari)
 | hujjatli (2026-12-23: tushuntiruvchi/hujjatli video foni — yumshoq pianino arpedjio, iliq torli pad, sekin puls, keyinroq yengil ritm)
 | ilhom (2026-12-23: ilhomlantiruvchi — pianino + marimba ostinato, yorqinroq, yumshoq baraban)"""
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
elif style == "shchedryk":
    # "Shchedryk" (Carol of the Bells) kuyi — M. Leontovich, 1916, ommaviy mulk. 3/4, mashhur 4 notali ostinato, qo'ng'iroq tembri.
    out_sig *= 0.25
    q = 0.30 + 0.01 * (seed % 3)
    def bell(s0, m, amp, dec=0.5):
        Ln = min(int(1.4 * sr), n - s0)
        if Ln <= 0: return
        pt = np.arange(Ln) / sr; fr = f(m)
        out_sig[s0:s0+Ln] += amp * (np.sin(2*np.pi*fr*pt) + 0.45*np.sin(2*np.pi*fr*2.76*pt)*np.exp(-pt/0.2) + 0.2*np.sin(2*np.pi*fr*5.4*pt)*np.exp(-pt/0.1)) * np.exp(-pt/dec)
    ost = [(70,1),(69,.5),(70,.5),(67,1)]            # Bb A Bb G (G minor)
    bass = [43,43,41,41,39,39,38,38]                    # G G F F Eb Eb D D
    bar_i = 0; tpos = 0.0
    while tpos < sec:
        for m, d in ost:
            s0 = int(tpos * sr)
            if s0 >= n: break
            bell(s0, m + 12, 0.5)
            if bar_i >= 4: bell(s0, m + 24, 0.22, 0.3)     # 4-taktdan keyin oktava yuqori
            if bar_i >= 8: bell(s0, m + 7 + 12, 0.18, 0.35)
            tpos += d * q
        s0 = int((tpos - 3 * q) * sr)
        Ln = min(int(3 * q * sr), n - s0)
        if Ln > 0:
            pt = np.arange(Ln) / sr
            out_sig[s0:s0+Ln] += 0.45 * np.sin(2*np.pi*f(bass[bar_i % 8])*pt) * np.exp(-pt / 0.9)
        bar_i += 1
elif style == "pop":
    # Original quvnoq ritm (o'zimiz yozgan): kick-snare-hihat + sintez bas, 118 BPM.
    out_sig *= 0.45
    beat = 60 / 118
    roots = [57, 53, 48, 55][rot:] + [57, 53, 48, 55][:rot]
    for b in range(int(sec / beat) + 1):
        s0 = int(b * beat * sr)
        if s0 >= n: break
        Lk = min(int(0.25 * sr), n - s0); pt = np.arange(Lk) / sr
        if b % 2 == 0:  # kick
            out_sig[s0:s0+Lk] += 0.9 * np.sin(2*np.pi*(50 + 90*np.exp(-pt/0.03))*pt) * np.exp(-pt/0.12)
        else:           # clap/snare
            out_sig[s0:s0+Lk] += 0.35 * rng.standard_normal(Lk) * np.exp(-pt/0.06)
        for h in range(2):  # hihat
            j0 = s0 + int(h * beat / 2 * sr); jl = min(int(0.04 * sr), n - j0)
            if jl > 0: out_sig[j0:j0+jl] += 0.1 * np.diff(rng.standard_normal(jl+1)) * np.exp(-np.arange(jl)/sr/0.01)
        r = roots[(b // 4) % 4] - 24
        for h in range(2):  # sakrovchi bas
            j0 = s0 + int(h * beat / 2 * sr); jl = min(int(beat / 2 * sr), n - j0)
            if jl > 0:
                pt2 = np.arange(jl) / sr
                out_sig[j0:j0+jl] += 0.35 * np.sign(np.sin(2*np.pi*f(r + (12 if h else 0))*pt2)) * np.exp(-pt2/0.12) * 0.5
elif style == "hikoya":
    # Tinch sharqona hikoya musiqasi (o'zimiz sintez qilamiz): D hijoz lad, dutorga o'xshash chertma (Karplus-Strong), burdon (D+A), yumshoq doira.
    out_sig[:] = 0
    def pluck(s0, fr, amp, L=1.6):
        Ln = min(int(L*sr), n - s0)
        if Ln <= 0: return
        N = max(2, int(sr/fr)); buf = rng.uniform(-1, 1, N); y = np.zeros(Ln)
        for i in range(Ln):
            y[i] = buf[i % N]; buf[i % N] = 0.5*(buf[i % N] + buf[(i+1) % N]) * 0.996
        out_sig[s0:s0+Ln] += amp * y
    scale = [62, 63, 66, 67, 69, 70, 72, 74]          # D Eb F# G A Bb C D (hijoz)
    phr = [[0,2,3,4,3,2,1,0],[4,5,4,3,2,3,2,1],[0,1,2,4,5,7,5,4],[3,2,1,2,1,0,0,0]]
    beat = 0.62 - 0.02*(seed % 3)
    # burdon
    dr = 0.10*(np.sin(2*np.pi*f(50)*t) + 0.6*np.sin(2*np.pi*f(57)*t) + 0.3*np.sin(2*np.pi*f(62)*t))
    out_sig += dr * (0.8 + 0.2*np.sin(2*np.pi*0.1*t))
    k = 0; tpos = 0.6
    while tpos < sec:
        ph = phr[(k // 8) % 4]; m = scale[ph[k % 8]] - 12
        pluck(int(tpos*sr), f(m), 0.55)
        if k % 2 == 0: pluck(int((tpos + beat/2)*sr), f(m), 0.2, 0.6)   # dutorcha takror
        if k % 4 == 0:   # doira: dum
            s0 = int(tpos*sr); Ln = min(int(0.3*sr), n - s0)
            if Ln > 0:
                pt = np.arange(Ln)/sr; out_sig[s0:s0+Ln] += 0.35*np.sin(2*np.pi*(70+40*np.exp(-pt/0.04))*pt)*np.exp(-pt/0.15)
        if k % 4 == 2:   # tak
            s0 = int(tpos*sr); Ln = min(int(0.08*sr), n - s0)
            if Ln > 0: out_sig[s0:s0+Ln] += 0.12*rng.standard_normal(Ln)*np.exp(-np.arange(Ln)/sr/0.02)
        tpos += beat; k += 1
elif style in ("hujjatli", "ilhom"):
    out_sig[:] = 0
    bright = style == "ilhom"
    bpm = (92 if bright else 80) + 2 * (seed % 3); beat = 60 / bpm; barL = 4 * beat
    P = [[57,60,64],[53,57,60],[48,52,55],[55,59,62]] if not bright else [[48,52,55],[55,59,62],[57,60,64],[53,57,60]]
    def piano(s0, m, amp, L=2.2):
        Ln = min(int(L*sr), n - s0)
        if Ln <= 0: return
        pt = np.arange(Ln)/sr; fr = f(m)
        y = sum((0.6**h) * np.sin(2*np.pi*fr*(h+1)*(1+0.0004*h*h)*pt) * np.exp(-pt*(1.2+0.9*h)) for h in range(6))
        y *= np.minimum(1, pt/0.004)
        out_sig[s0:s0+Ln] += amp * y
    def mallet(s0, m, amp):
        Ln = min(int(0.5*sr), n - s0)
        if Ln <= 0: return
        pt = np.arange(Ln)/sr; fr = f(m)
        out_sig[s0:s0+Ln] += amp*(np.sin(2*np.pi*fr*pt) + 0.25*np.sin(2*np.pi*fr*4*pt)*np.exp(-pt/0.03))*np.exp(-pt/0.12)
    nb = int(sec / barL) + 1
    padsig = np.zeros(n)
    for b in range(nb):
        ch = P[b % 4]; s0 = int(b*barL*sr)
        if s0 >= n: break
        e = min(n, int((b+1)*barL*sr) + int(0.8*sr)); tt = np.arange(e-s0)/sr
        env = np.minimum(1, tt/0.8) * np.minimum(1, np.maximum(0, (barL + 0.8 - tt))/0.8)
        pd = sum(np.sin(2*np.pi*f(m+12)*tt + 0.3*np.sin(2*np.pi*0.2*tt)) + np.sin(2*np.pi*f(m+12)*1.004*tt) for m in ch)
        padsig[s0:e] += 0.06 * pd * env
        out_sig[s0:e] += 0.22*np.sin(2*np.pi*f(ch[0]-12)*tt)*np.exp(-tt/2.5)        # bas
        arp = [0,1,2,1,0,1,2,1] if not bright else [0,2,1,2,0,2,1,2]
        for k in range(8):                                                           # pianino arpedjio (8-lik)
            ps = s0 + int(k*beat/2*sr); m = ch[arp[k]] + 12 + (12 if (k == 4 and b % 2) else 0)
            piano(ps, m, 0.16 if k % 4 else 0.22)
        if b % 2 == 1: piano(s0 + int(2*beat*sr), ch[2] + 24, 0.10)                # yuqori nota
        if bright and b >= 2:
            for k in range(16): mallet(s0 + int(k*beat/4*sr), ch[k % 3] + 24, 0.05 if k % 4 else 0.08)
        if b >= 4:                                                                    # yumshoq ritm keyinroq kiradi
            for k in range(4):
                ks = s0 + int(k*beat*sr); Ln = min(int(0.25*sr), n - ks)
                if Ln <= 0: continue
                pt = np.arange(Ln)/sr
                if k % 2 == 0: out_sig[ks:ks+Ln] += (0.30 if bright else 0.18)*np.sin(2*np.pi*(55+50*np.exp(-pt/0.03))*pt)*np.exp(-pt/0.12)
                hs = ks + int(beat/2*sr); hl = min(int(0.05*sr), n - hs)
                if hl > 0: out_sig[hs:hs+hl] += 0.03*rng.standard_normal(hl)*np.exp(-np.arange(hl)/sr/0.012)
                if bright and k % 2 == 1:
                    cl = min(int(0.12*sr), n - ks)
                    if cl > 0: out_sig[ks:ks+cl] += 0.07*rng.standard_normal(cl)*np.exp(-np.arange(cl)/sr/0.03)
    out_sig += padsig
    # reverb (eksponensial shovqin IR, FFT konvolyutsiya)
    irL = int(1.6*sr); ir = rng.standard_normal(irL) * np.exp(-np.arange(irL)/sr/0.45); ir /= np.sqrt(np.sum(ir**2))
    N2 = 1 << int(np.ceil(np.log2(n + irL)))
    wet = np.fft.irfft(np.fft.rfft(out_sig, N2) * np.fft.rfft(ir, N2), N2)[:n]
    out_sig = out_sig + 0.35 * wet / (np.max(np.abs(wet)) + 1e-9) * np.max(np.abs(out_sig))
if style == "aura":
    # 2026-12-27: AURA foni — qorong'i ambient, kuy YO'Q: past drone (D minor), sekin "nafas oluvchi" pad, yumshoq yurak urishi puls. Gapga xalaqit bermaydi.
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * t / 9.0)
    drone = sum(a * np.sin(2 * np.pi * f(m) * t + ph) for m, a, ph in [(38, .9, 0), (45, .45, 1.1), (50, .35, 2.0), (53, .22, .4)])
    det = 0.25 * np.sin(2 * np.pi * f(62) * 1.004 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 13.0))
    noise = rng.standard_normal(n); k = int(0.004 * sr); air = np.convolve(noise, np.ones(k) / k, "same") * 0.25
    out_sig = (drone * 0.5 + det) * lfo + air * lfo
    for b in range(int(sec / 1.6) + 1):  # yurak urishi: tuk-tuk
        for off, amp in ((0, 1.0), (0.22, 0.6)):
            s0 = int((b * 1.6 + off) * sr)
            if s0 >= n: continue
            Ln = min(int(0.35 * sr), n - s0); pt = np.arange(Ln) / sr
            out_sig[s0:s0 + Ln] += 0.9 * amp * np.sin(2 * np.pi * 52 * pt * (1 - 0.3 * pt)) * np.exp(-pt / 0.09)
out_sig *= 0.6 + 0.4 * np.minimum(1, t / 1.5) * np.minimum(1, (sec - t) / 1.5).clip(0)
out_sig = out_sig / np.max(np.abs(out_sig)) * 0.8
st = np.stack([out_sig, np.roll(out_sig, 300)], 1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
