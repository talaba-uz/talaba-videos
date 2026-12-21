"""5 qismli kunlik hikoya (serial). Rasm kerak emas: qahramonlar va joylar kod bilan chiziladi.
Usage:
  VOICE_KEY=.. python3 seriya.py ovoz  seriya/<papka> [1-5]   # ovoz+musiqa (build/qN_base.mp4)
  python3 seriya.py kadr  seriya/<papka> N soniya out.jpg       # bitta kadr (tekshirish)
  python3 seriya.py varaq seriya/<papka> N out.jpg              # hamma sahna bitta rasmda (tekshirish)
  python3 seriya.py video seriya/<papka> [1-5]                  # qismN.mp4 + muqovaN.jpg
  python3 seriya.py tavsif seriya/<papka>                      # tavsif1..5.txt
hikoya.json: {"nom","qismlar":[{"vaqt","mavzu","savol","final"?,"sahnalar":[{bg,chars,props,cap,voice,sfx?,cliff?}]}]}. Reklama sahnasi avtomatik.
"""
import json, sys, os, subprocess, tempfile, wave
import numpy as np
T = os.path.dirname(os.path.abspath(__file__)); cmd, P = sys.argv[1], os.path.abspath(sys.argv[2])
H = json.load(open(f"{P}/hikoya.json")); B = f"{P}/build"; os.makedirs(B, exist_ok=True)
AD = {"ad": True, "text": "📚 Mustaqil ish yoki <b>slayd</b> kerakmi?", "voice": "Mustaqil ish yoki slayd kerakmi? Profildagi havola orqali botga yozing!"}
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
FPS = 30; NQ = len(H["qismlar"])

def ovoz(n):
    q = H["qismlar"][n-1]
    mv = [{"emoji":"🎬","label":"-","text":"-","voice":s["voice"]} for s in q["sahnalar"]] + [AD]
    json.dump(mv, open(f"{B}/q{n}_mv.json","w"), ensure_ascii=False)
    env = dict(os.environ, BG="tun", MUSIC=os.environ.get("MUSIC","hikoya"), VOICE=os.environ.get("VOICE","ASOSIY"), SEED=str(int(os.environ.get("SEED","0"))+n))
    subprocess.run(["python3", f"{T}/make_video.py", f"{B}/q{n}_mv.json", f"{B}/q{n}_base.mp4"], check=True, env=env)

def durs(n):
    k = len(H["qismlar"][n-1]["sahnalar"]) + 1
    try: return [dur(f"{B}/q{n}_base_work/p{i}.mp4") for i in range(k)]
    except Exception: return [5.0]*k

def page(n):
    q = H["qismlar"][n-1]; D = durs(n)
    nxt = H["qismlar"][n]["vaqt"].lstrip("0") if n < NQ else ""
    S = [dict(s) for s in q["sahnalar"]] + [AD]
    data = dict(S=S, D=D, nom=H["nom"], n=n, nq=NQ, final=bool(q.get("final")), nxt=nxt, logo="file://"+T+"/talaba_uz_profil.png",
                cover=H.get("muqova") or {k: S[0][k] for k in ("bg","chars","props","tun","kech","tong") if k in S[0]})
    h = open(f"{T}/seriya.html").read().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False))
    f = f"{B}/q{n}.html"; open(f,"w").write(h); return f, D

def sfx(n, D, total):
    sr = 44100; a = np.zeros(int((total+2)*sr)); rng = np.random.default_rng(1)
    def add(t, x):
        i = int(t*sr); a[i:i+len(x)] += x[:len(a)-i]
    def boom():
        t = np.arange(int(1.3*sr))/sr; f = 38+60*np.exp(-t/0.08); return 0.75*np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t/0.38)
    def click():
        t = np.arange(int(0.25*sr))/sr
        return 0.5*(rng.standard_normal(len(t))*np.exp(-t/0.006)+0.7*np.sin(2*np.pi*2100*t)*np.exp(-t/0.05)+0.5*np.sin(2*np.pi*3170*t)*np.exp(-t/0.03))
    st = 0
    for s, d in zip(H["qismlar"][n-1]["sahnalar"], D):
        k = s.get("sfx")
        if k == "boom": add(st, boom())
        if k == "click": add(st+d*0.55, click())
        if k == "click2": add(st+d*0.18, click()); add(st+d*0.5, click())
        st += d
    w = wave.open(f"{B}/q{n}_sfx.wav","w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes()); w.close()

def browser():
    from playwright.sync_api import sync_playwright
    p = sync_playwright().start(); b = p.chromium.launch(); return p, b, b.new_page(viewport={"width":1080,"height":1920})

def video(n):
    f, D = page(n); tot = sum(D); N = int(tot*FPS); sfx(n, D, tot)
    p, b, pg = browser(); pg.goto("file://"+f); pg.wait_for_timeout(500)
    ff = subprocess.Popen(["ffmpeg","-y","-v","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-i",f"{B}/q{n}_base.mp4","-i",f"{B}/q{n}_sfx.wav",
        "-filter_complex","[2:a]volume=0.8[s];[1:a][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]","-map","0:v","-map","[a]",
        "-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{P}/qism{n}.mp4"], stdin=subprocess.PIPE)
    for k in range(N):
        pg.evaluate(f"draw({k/FPS:.4f})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=88))
    ff.stdin.close(); assert ff.wait() == 0
    pg.evaluate("cover()"); pg.screenshot(path=f"{P}/muqova{n}.jpg", type="jpeg", quality=90)
    b.close(); p.stop(); print("tayyor", f"{P}/qism{n}.mp4", round(dur(f"{P}/qism{n}.mp4"),1), "s")

def tavsif(n):
    q = H["qismlar"][n-1]; fin = n == NQ
    s = f"""🎬 {H['nom']} — {n}-QISM{' (FINAL)' if fin else ''}
{q['mavzu']}

{'📩 Butun hikoyani do‘stingizga yuboring!' if fin else '📩 Do‘stingizga yuboring — davomini birga kutasiz!'}
💬 {q['savol']} Izohda yozing 👇
{'▶️ Boshidan ko‘rish: 1–4-qismlar profilda. Ertaga — yangi hikoya!' if fin else f"▶️ {'FINAL' if n+1==NQ else str(n+1)+'-qism'} — bugun {H['qismlar'][n]['vaqt'].lstrip('0')} da" + (' (oldingi qismlar profilda)' if n>1 else '')}
🔔 Obuna bo‘ling — har kuni yangi hikoya

📚 Mustaqil ish, slayd, referat — 👆 profildagi havola → bot
🎁 Birinchi buyurtmaga sovg‘a

{H['hashtag']}"""
    open(f"{P}/tavsif{n}.txt","w").write(s.replace("‘","'"))

if cmd == "tavsif":
    for n in range(1, NQ+1): tavsif(n)
elif cmd == "ovoz":
    for n in ([int(sys.argv[3])] if len(sys.argv) > 3 else range(1, NQ+1)): ovoz(n)
elif cmd == "video":
    for n in ([int(sys.argv[3])] if len(sys.argv) > 3 else range(1, NQ+1)): video(n)
elif cmd in ("kadr","varaq"):
    n = int(sys.argv[3]); f, D = page(n); p, b, pg = browser(); pg.goto("file://"+f); pg.wait_for_timeout(500)
    if cmd == "kadr": pg.evaluate(f"draw({float(sys.argv[4])})"); pg.screenshot(path=sys.argv[5], type="jpeg", quality=88)
    else:
        d = tempfile.mkdtemp(); st = 0
        for i, x in enumerate(D):
            pg.evaluate(f"draw({st+x*0.75})"); pg.screenshot(path=f"{d}/{i:02d}.jpg", type="jpeg"); st += x
        pg.evaluate("cover()"); pg.screenshot(path=f"{d}/{len(D):02d}.jpg", type="jpeg")
        subprocess.run(["ffmpeg","-y","-v","error","-i",f"{d}/%02d.jpg","-vf","scale=360:-1,tile=5x2","-frames:v","1",sys.argv[4]], check=True)
    b.close(); p.stop()
