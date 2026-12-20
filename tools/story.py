"""Hikoya videosi: rasmlar (ChatGPT'da chizilgan) + ovoz/musiqa (make_video.py base) + harakat (Ken Burns) + yozuvlar.
Usage: python3 story.py story.json imgdir base.mp4 out.mp4
 story.json: [{"img":"01","cap":"...","chart":0|1,"voice":"..."}, ..., {"ad":true,...}]
 imgdir: 01.png/jpg ... rasmlar. base.mp4: make_video.py natijasi (ovoz+musiqa; sahna uzunliklari base_work/p{i}.mp4).
"""
import json, sys, os, subprocess, glob
from playwright.sync_api import sync_playwright

spec = json.load(open(sys.argv[1])); imgdir = sys.argv[2]; base = os.path.abspath(sys.argv[3]); out = os.path.abspath(sys.argv[4])
work = os.path.splitext(base)[0] + "_work"; sw = os.path.splitext(out)[0] + "_story"; os.makedirs(sw, exist_ok=True)
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
CHART = """<div class="ch"><div class="ct">Bir yildan keyin</div>
<div class="r"><span>1-o'g'il</span><i style="width:6%;background:#ef4444"></i><em>0 hunar</em></div>
<div class="r"><span>2-o'g'il</span><i style="width:55%;background:#22c55e"></i><em>3 tandir</em></div></div>"""
def overlay(s, path):
    body = ""
    if s.get("cap"): body += f'<div class="cap">{s["cap"]}</div>'
    if s.get("chart"): body += CHART
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url("{FONT}");font-weight:100 900}}
html,body{{margin:0;background:transparent}}
#c{{width:1080px;height:1920px;position:relative;font-family:M,'Noto Color Emoji',sans-serif;color:#fff;text-align:center}}
.cap{{position:absolute;left:70px;right:70px;bottom:470px;background:#000000b0;border:3px solid #ffffff40;border-radius:34px;padding:26px 30px;font-weight:800;font-size:58px;line-height:1.25;box-shadow:0 10px 40px #0008}}
.cap b{{color:#facc15}}
.ch{{position:absolute;left:80px;right:80px;top:250px;background:#0b1020e0;border-radius:30px;padding:30px 36px;text-align:left;border:3px solid #ffffff30}}
.ct{{font-weight:900;font-size:46px;margin-bottom:20px}}
.r{{display:flex;align-items:center;gap:18px;font-weight:800;font-size:40px;margin:14px 0}}
.r span{{width:170px}} .r i{{height:30px;border-radius:15px;display:block}} .r em{{font-style:normal;color:#facc15;white-space:nowrap}}
.h{{position:absolute;bottom:395px;left:0;right:0;font-weight:800;font-size:36px;color:#ffffffcc;text-shadow:0 2px 8px #000}}
.bn{{position:absolute;bottom:290px;left:90px;right:90px;background:#facc15;color:#1a0510;font-weight:900;font-size:40px;padding:16px 20px;border-radius:22px;white-space:nowrap}}
.fl{{position:absolute;top:100px;left:0;right:0}}
.fl span{{background:#00000080;border:3px solid #ffffff66;font-weight:800;font-size:40px;padding:12px 34px;border-radius:40px}}
</style></head><body><div id="c">{body}<div class="fl"><span>🔔 Obuna bo'ling — har kuni yangi</span></div><div class="h">@talaba__uz</div><div class="bn">📚 Mustaqil ish, slayd 👉 profilda</div></div></body></html>"""
    hp = path.replace(".png", ".html"); open(hp, "w").write(html)
    pg.goto("file://" + hp); pg.wait_for_timeout(250)
    pg.screenshot(path=path, omit_background=True, clip={"x":0,"y":0,"width":1080,"height":1920})

parts = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    for i, s in enumerate(spec):
        d = dur(f"{work}/p{i}.mp4"); n = int(round(d * 30)); o = f"{sw}/p{i}.mp4"
        if s.get("ad"):
            subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",f"{work}/s{i}.png","-filter_complex",
                f"scale=1188:2112,zoompan=z='min(1+on*0.0012,1.1)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,format=yuv420p",
                "-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","20",o],check=True)
        else:
            img = sorted(glob.glob(f"{imgdir}/{s['img']}.*"))[0]
            ov = f"{sw}/o{i}.png"; overlay(s, ov)
            # Ken Burns: navbatma-navbat yaqinlashish / uzoqlashish va chapga-o'ngga surilish
            mode = i % 4
            z = {0:"1+0.10*on/{n}",1:"1.10-0.10*on/{n}",2:"1.06",3:"1.06"}[mode].format(n=n)
            x = {0:"iw/2-iw/zoom/2",1:"iw/2-iw/zoom/2",2:"(iw-iw/zoom)*on/{n}",3:"(iw-iw/zoom)*(1-on/{n})"}[mode].format(n=n)
            w, h = map(int, subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=width,height","-of","csv=p=0",img]).decode().split(","))
            fh = min(1920, int(round(1080*h/w/2))*2)
            fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,boxblur=30:2,eq=brightness=-0.15[bg];"
                  f"[0:v]scale=2160:-2:flags=lanczos,unsharp=5:5:0.6,zoompan=z='{z}':x='{x}':y='ih/2-ih/zoom/2':d={n}:s=1080x{fh}:fps=30[fg];"
                  f"[bg][fg]overlay=(W-w)/2:(H-h)/2:shortest=1[v0];"
                  f"[1:v]format=rgba,fade=in:st=0.25:d=0.4:alpha=1[ov];[v0][ov]overlay=0:0,format=yuv420p,fade=in:st=0:d=0.25")
            if h / w > 1.6:
                fc = (f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{z}':x='{x}':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30[v0];"
                      f"[1:v]format=rgba,fade=in:st=0.25:d=0.4:alpha=1[ov];[v0][ov]overlay=0:0,format=yuv420p,fade=in:st=0:d=0.25")
            subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-i",img,"-loop","1","-i",ov,"-filter_complex",fc,
                "-frames:v",str(n),"-r","30","-c:v","libx264","-preset","veryfast","-crf","19",o],check=True)
        parts.append(o)
    b.close()
open(f"{sw}/list.txt","w").write("".join(f"file '{x}'\n" for x in parts))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"{sw}/list.txt","-i",base,"-map","0:v","-map","1:a",
    "-c:v","copy","-c:a","copy","-shortest","-movflags","+faststart",out],check=True)
print(out, dur(out))
