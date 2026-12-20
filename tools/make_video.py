"""Usage: python3 make_video.py scenes.json out.mp4
scenes.json: [{"emoji":..,"label":..,"text":..,"voice":..,"ad":false}, ...]"""
import json, sys, os, subprocess, html, re
from playwright.sync_api import sync_playwright

spec = json.load(open(sys.argv[1]))
out = os.path.abspath(sys.argv[2])
work = os.path.splitext(out)[0] + "_work"
os.makedirs(work, exist_ok=True)
TTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),"tts.py")
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
LOGO = "file://"+os.path.dirname(os.path.abspath(__file__))+"/talaba_uz_profil.png"

CSS = f"""
@font-face{{font-family:M;src:url("{FONT}");font-weight:100 900;}}
html,body{{margin:0}}
.c{{width:1080px;height:1920px;box-sizing:border-box;padding:120px 80px;
 background:radial-gradient(circle at 50% 35%,#1e3a8a 0%,#0f1e4a 60%,#0a1433 100%);
 font-family:M,'Noto Color Emoji',sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff}}
.e{{font-size:260px;line-height:1.1;font-family:'Noto Color Emoji'}}
.l{{background:#facc15;color:#0f1e4a;font-weight:900;font-size:64px;padding:14px 44px;border-radius:24px;margin:50px 0 50px;letter-spacing:3px}}
.t{{font-weight:900;font-size:92px;line-height:1.18}}
.t b{{color:#facc15}}
.h{{position:absolute;bottom:395px;left:0;right:0;font-weight:800;font-size:40px;color:#ffffffaa}}
.bn{{position:absolute;bottom:290px;left:90px;right:90px;background:#facc15;color:#0f1e4a;font-weight:900;font-size:40px;padding:16px 20px;border-radius:22px;white-space:nowrap}}
.fl{{position:absolute;top:110px;left:0;right:0;text-align:center}}
.fl span{{background:#ffffff22;border:3px solid #ffffff66;color:#fff;font-weight:800;font-size:40px;padding:12px 34px;border-radius:40px}}
.logo{{width:420px;border-radius:50%}}
"""

def page(s):
    if s.get("ad"):
        body = f'<img class="logo" src="{LOGO}"><div class="t" style="margin-top:70px">{s["text"]}</div><div class="l" style="font-size:60px;white-space:nowrap">👉 Profilga kiring 🎁</div>'
    else:
        body = f'<div class="e">{s["emoji"]}</div><div class="l">{html.escape(s["label"])}</div><div class="t">{s["text"]}</div><div class="h">{os.environ.get("HANDLE","@talaba__uz")}</div>'
        if os.environ.get("BANNER","1")=="1":   # har sahnada: xizmat banneri + obuna chaqiruvi (2026-12-20)
            body += '<div class="fl"><span>🔔 Obuna bo\'ling — har kuni yangi</span></div><div class="bn">📚 Mustaqil ish, slayd 👉 profilda</div>'
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c" style="position:relative">{body}</div></body></html>'

def dur(f):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())

parts = []
VOICE=os.environ.get("VOICE","ASOSIY").upper()
_T=os.path.dirname(os.path.abspath(__file__))
if VOICE=="ASOSIY" and not os.path.exists(f"{_T}/voices/asosiy/ref.wav"):
    k=os.environ.get("VOICE_KEY")
    assert k, "VOICE_KEY (Project: claude/ovoz-kaliti.md) kerak"
    os.makedirs(f"{_T}/voices/asosiy",exist_ok=True)
    flac=subprocess.run(["openssl","enc","-d","-aes-256-cbc","-pbkdf2","-pass","pass:"+k,"-in",f"{_T}/voices/asosiy.flac.enc"],capture_output=True,check=True).stdout
    subprocess.run(["ffmpeg","-y","-v","error","-i","-","-ar","16000","-ac","1",f"{_T}/voices/asosiy/ref.wav"],input=flac,check=True)
# Yangi ovozlar (2026-12-20): A/B/C/D — o'zbekcha talaffuz Sardor/Madina'dan, ovoz tembri kNN-VC bilan almashtiriladi (tools/vc.py).
VC = {"ASOSIY":("sardor","asosiy"),"A":("sardor","andrew"),"B":("sardor","brian"),"C":("sardor","ahmet"),"D":("madina","emma")}
base = VC[VOICE][0] if VOICE in VC else VOICE.lower()
vname,vpitch=("uz-UZ-MadinaNeural","+0Hz") if base=="madina" else ("uz-UZ-SardorNeural","+0Hz" if VOICE in VC else "-2Hz")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    for i, s in enumerate(spec):
        hp = f"{work}/s{i}.html"; open(hp,"w").write(page(s))
        pg.goto("file://"+hp); pg.wait_for_timeout(300)
        pg.screenshot(path=f"{work}/s{i}.png")
        subprocess.run(["python3",TTS,vname,s["voice"],f"{work}/s{i}.mp3",os.environ.get("RATE","+5%"),vpitch],check=True)
        if VOICE in VC and re.search(r"g['‘’ʻ`]", s["voice"], re.I):   # g' tuzatish uchun g'->x nusxa
            vx = re.sub(r"g['‘’ʻ`]", "x", s["voice"]); vx = re.sub(r"G['‘’ʻ`]", "X", vx)
            subprocess.run(["python3",TTS,vname,vx,f"{work}/s{i}_x.mp3",os.environ.get("RATE","+5%"),vpitch],check=True)
        elif os.path.exists(f"{work}/s{i}_x.mp3"): os.remove(f"{work}/s{i}_x.mp3")
    b.close()
if VOICE in VC:
    subprocess.run(["python3",os.path.join(os.path.dirname(os.path.abspath(__file__)),"vc.py"),VC[VOICE][1]]+
                   [x for i in range(len(spec)) for x in (f"{work}/s{i}.mp3",f"{work}/s{i}_vc.wav")],check=True)
    AF="highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.5:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-15:TP=-1.5,apad"
else:
    AF="highpass=f=80,equalizer=f=200:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,aecho=0.8:0.6:35:0.08,loudnorm=I=-15:TP=-1.5,apad"
for i, s in enumerate(spec):
        a = f"{work}/s{i}_vc.wav" if VOICE in VC else f"{work}/s{i}.mp3"
        d = dur(a) + 0.35
        n = int(d*30)
        subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"{work}/s{i}.png","-i",a,
            "-filter_complex",f"[0:v]scale=1188:2112,zoompan=z='min(1+on*0.0012,1.1)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,format=yuv420p[v];[1:a]{AF},atrim=0:{d:.3f}[a]",
            "-map","[v]","-map","[a]","-t",f"{d:.3f}","-c:v","libx264","-preset","veryfast","-crf","20","-c:a","aac","-ar","44100","-ac","2",f"{work}/p{i}.mp4"],check=True)
        parts.append(f"{work}/p{i}.mp4")
open(f"{work}/list.txt","w").write("".join(f"file '{x}'\n" for x in parts))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{work}/list.txt","-c","copy",f"{work}/voice.mp4"],check=True)
D=dur(f"{work}/voice.mp4")
seed=int(os.environ.get("SEED","0"))
subprocess.run(["python3",os.path.join(os.path.dirname(os.path.abspath(__file__)),"music.py"),str(D+1),f"{work}/music.wav",str(seed),os.environ.get("MUSIC","lofi")],check=True)
subprocess.run(["ffmpeg","-y","-v","error","-i",f"{work}/voice.mp4","-i",f"{work}/music.wav","-filter_complex",
 "[1:a]volume=0.22,lowpass=f=5000[m];[0:a]asplit=2[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v1][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
 "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True)
print(out, dur(out))
