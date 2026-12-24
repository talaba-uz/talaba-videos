"""CHIZIQLI ANIMATSIYA (2026-12-23, sahifa egasi namuna videoni yuborib: "keyingi videolar ham shu ko'rinishda bo'lsin").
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
spec2 = spec + [{"draw": "end", "num": 0, "text": ""}]; D2 = D + [END]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + T + "/chiziq.html#" + os.environ.get("THEME", "")); pg.wait_for_timeout(600)
    pg.evaluate("a=>setup(a[0],a[1],a[2])", [spec2, os.environ.get("NAME", ""), os.environ.get("ENDK", "xizmat")])
    pg.evaluate("h=>document.getElementById('hd').textContent=h", os.environ.get("HEADER", ""))
    n = 0
    for i, d in (enumerate(D2) if not os.environ.get("COVER_ONLY") else []):
        for k in range(int(round(d * FPS))):
            pg.evaluate(f"render({i},{k/FPS},{d})")
            pg.screenshot(path=f"{fr}/{n:05d}.jpg", type="jpeg", quality=95); n += 1
    if os.environ.get("COVER"):  # muqova (2026-12-24): COVER=muqova.jpg COVER_I=<sahna> COVER_TITLE="1-QATOR|<o>2-QATOR</o>" COVER_TOP="HAYOT SABOQLARI" COVER_QISM="1-QISM"
        ci = int(os.environ.get("COVER_I", "0")); pg.evaluate(f"render({ci},{D2[ci]-0.5},{D2[ci]})")
        pg.evaluate("""a=>{const hd=document.getElementById('hd');hd.innerHTML='<div>'+a[0]+'</div>'+(a[1]?'<div style="display:inline-block;margin-top:26px;background:'+OR+';color:#fff;font-size:46px;letter-spacing:3px;padding:12px 38px;border-radius:50px">'+a[1]+'</div>':'');
          hd.style.cssText='position:absolute;left:0;right:0;top:300px;text-align:center;font-size:72px;font-weight:800;letter-spacing:4px;line-height:1.1;color:'+getComputedStyle(document.getElementById('cap')).color;
          const art=document.getElementById('art');art.style.cssText='position:absolute;left:180px;top:520px;width:720px;height:720px;opacity:1;transform:none';
          const c=document.getElementById('cap');c.style.top='1270px';c.style.fontSize='84px';c.style.fontWeight='800';
          c.innerHTML=a[2].split('|').map(x=>'<div>'+x.replace(/<o>/g,'<b style="color:'+OR+';font-weight:800">').replace(/<\\/o>/g,'</b>')+'</div>').join('');}""",
          [os.environ.get("COVER_TOP", "HAYOT SABOQLARI"), os.environ.get("COVER_QISM", ""), os.environ.get("COVER_TITLE", "")])
        pg.screenshot(path=os.environ["COVER"], type="jpeg", quality=92)
        if os.environ.get("COVER_ONLY"): b.close(); print("muqova", os.environ["COVER"]); sys.exit(0)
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
