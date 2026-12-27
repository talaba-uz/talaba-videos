"""Video oxiriga OVOZSIZ qisqa reklama kartasi qo'shadi (egasi, 2026-12-22: "oxirida qisqagina reklama, gapirish shart emas, shunchaki ekranga chiqsin").
Usage: python3 tools/endcard.py in.mp4 out.mp4 [soniya=3]
Karta: talaba.uz logosi + "Mustaqil ish, slayd, referat" + "Profildagi havola → bot" + "Birinchi buyurtmaga sovg'a". Ovoz yo'q — faqat hikoya musiqasi (tools/music.py) sekin so'nadi.
"""
import sys, os, subprocess, tempfile
from playwright.sync_api import sync_playwright
src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); D = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
T = os.path.dirname(os.path.abspath(__file__)); W = tempfile.mkdtemp()
probe = lambda *a: subprocess.check_output(["ffprobe", "-v", "error", *a, src]).decode().strip()
w, h = probe("-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0").split(",")
fps = probe("-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0")
sr = probe("-select_streams", "a:0", "-show_entries", "stream=sample_rate", "-of", "csv=p=0") or "44100"
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
html = f"""<html><head><style>@font-face{{font-family:M;src:url('{FONT}')}}
body{{margin:0;width:1080px;height:1920px;font-family:M;color:#fff;text-align:center;
background:radial-gradient(circle at 50% 40%,#1e1b4b 0%,#0b0a24 60%,#000 100%)}}
img{{width:300px;height:300px;border-radius:50%;margin-top:500px;box-shadow:0 0 60px rgba(250,204,21,.45)}}
.a{{margin-top:70px;font-size:62px;font-weight:900;line-height:1.2}}.a b{{color:#facc15}}
.b{{display:inline-block;margin-top:56px;background:#facc15;color:#1e1b4b;font-size:50px;font-weight:900;padding:24px 50px;border-radius:60px}}
.c{{margin-top:44px;font-size:42px;font-weight:700;color:#e0e7ff}}</style></head><body>
<img src="file://{T}/talaba_uz_profil.png"><div class="a">📚 Mustaqil ish, <b>slayd</b>,<br>referat, kurs ishi</div>
<div class="b">👆 Profildagi havola → bot</div><div class="c">🎁 Birinchi buyurtmaga sovg'a</div></body></html>"""
open(W + "/c.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + W + "/c.html"); pg.wait_for_timeout(800); pg.screenshot(path=W + "/c.png"); b.close()
subprocess.run(["python3", T + "/music.py", str(D + 0.5), W + "/m.wav", "5", "hikoya"], check=True, stdout=subprocess.DEVNULL)
vol = "0" if os.environ.get("SILENT") == "1" else "0.7"  # SILENT=1: musiqasiz (egasi 2026-12-27)
fc = (f"[1:v]scale={w}:{h},format=yuv420p,fps={fps},fade=in:st=0:d=0.35,setsar=1[cv];"
      f"[2:a]atrim=0:{D},afade=in:st=0:d=0.3,afade=out:st={D-0.8}:d=0.8,volume={vol},aresample={sr},aformat=channel_layouts=stereo[ca];"
      f"[0:v]setsar=1[v0];[0:a]aresample={sr},aformat=channel_layouts=stereo[a0];"
      f"[v0][a0][cv][ca]concat=n=2:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-loop", "1", "-t", str(D), "-i", W + "/c.png", "-i", W + "/m.wav",
                "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("ok", out)
