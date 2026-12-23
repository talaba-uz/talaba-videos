"""KOLLAJ-HIKOYA (2026-12-23): real rasmlar (egasi ChatGPT'da chizdiradi) + qog'oz-kollaj: yirtilgan qog'oz yorliq, muhr, tag, raqamli kartalar, manba.
Usage: SEED=.. python3 tools/kollaj.py stories/<nom>/kollaj.json stories/<nom>/base.mp4 out.mp4   (rasmlar: stories/<nom>/img/)
(asosi chiziq.py dan)
CHIZIQLI ANIMATSIYA (2026-12-23, sahifa egasi namuna videoni yuborib: "keyingi videolar ham shu ko'rinishda bo'lsin").
Oq/krem fon, rasmlar bitta chiziq bilan o'zi chizilib boradi, to'q sariq urg'u, katta 1-5 raqamlar, pastda so'zma-so'z yozuv,
oxirida OVOZSIZ talaba.uz kartasi (3 s, faqat musiqa).
Usage:
  1) MUSIC=lofi VOICE=ASOSIY VOICE_KEY=.. RATE=-9% SEED=.. BANNER=0 python3 tools/make_video.py x.json x_base.mp4   (ovoz+musiqa)
  2) HEADER="5 ODAT" [NAME=Marjona ENDK=tabrik] python3 tools/chiziq.py x.json x_base.mp4 x.mp4
JSON sahna: {"draw":"<tools/chiziq.html dagi SC kaliti>","num":0..5,"text":"... <o>urg'u</o> ...","voice":"...","pad":0.5}
Yangi rasm kerak bo'lsa tools/chiziq.html ichidagi SC ga qo'shing (L=yopiq chiziq, O=ochiq chiziq, A=to'q sariq urg'u, person()=odam).
"""
import sys, os, json, subprocess, shutil
from playwright.sync_api import sync_playwright
spec_f, base, out = sys.argv[1:4]
spec = json.load(open(spec_f)); T = os.path.dirname(os.path.abspath(__file__))
work = os.path.splitext(base)[0] + "_work"; fr = os.path.splitext(out)[0] + "_frames"
shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
D = [dur(f"{work}/p{i}.mp4") for i in range(len(spec))]
END = float(os.environ.get("END", "3.2")); FPS = 30
spec2 = spec + [{"kind": "card", "card": "end"}]; D2 = D + [END]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + T + "/kollaj.html"); pg.wait_for_timeout(600)
    pg.evaluate("a=>setup(a[0],a[1])", [spec2, "file://" + os.path.abspath(os.path.join(os.path.dirname(spec_f), "img"))])
    pg.wait_for_timeout(300)
    n = 0
    for i, d in enumerate(D2):
        for k in range(int(round(d * FPS))):
            pg.evaluate(f"render({i},{k/FPS},{d})")
            if k == 0: pg.evaluate("Promise.all([...document.images].map(im=>im.complete?1:new Promise(r=>{im.onload=r;im.onerror=r})))")
            pg.screenshot(path=f"{fr}/{n:05d}.jpg", type="jpeg", quality=95); n += 1
    b.close()
subprocess.run(["python3", T + "/music.py", str(END + 0.5), fr + "/m.wav", str(int(os.environ.get("SEED", "7")) + 1), os.environ.get("MUSIC", "lofi")], check=True, stdout=subprocess.DEVNULL)
# SOKIN=1 (standart): egasi tanlagan "sokin diktor" ovozi — ohang ~6% past, iliq EQ, yengil xona aksi (make_video'da RATE=-9% bilan)
SOK = "asetrate=44100*0.94,aresample=44100,atempo=1.0638,equalizer=f=140:t=q:w=1:g=2.5,equalizer=f=4500:t=q:w=1.5:g=-1.5,aecho=0.8:0.5:45|70:0.12|0.07,loudnorm=I=-15:TP=-1.5," if os.environ.get("SOKIN","1")=="1" else ""
fc = (f"[1:a]{SOK}aresample=44100,aformat=channel_layouts=stereo,afade=out:st={sum(D)-0.4}:d=0.4[a0];"
      f"[2:a]atrim=0:{END},afade=in:st=0:d=0.4,afade=out:st={END-0.9}:d=0.9,volume=0.6,aresample=44100,aformat=channel_layouts=stereo[a1];"
      f"[a0][a1]concat=n=2:v=0:a=1[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{fr}/%05d.jpg", "-i", base, "-i", fr + "/m.wav",
                "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("ok", out, dur(out))
