"""Harakatlanuvchi (animatsiyali) video: make_video.py yasagan videoning OVOZI + MUSIQASI ustiga jonli kadrlar.
Usage: BG=... python3 anim.py scenes.json base.mp4 out.mp4
 - base.mp4 = make_video.py natijasi (sahna uzunliklari base_work/p{i}.mp4 dan olinadi, audio shu fayldan).
 - Har sahna: emoji "pop" bilan chiqadi, so'zlar birma-bir paydo bo'ladi, fon zarrachalari harakatlanadi, pastda jarayon chizig'i.
 - scenes.json da ixtiyoriy "counter": {"rate": soniyasiga son, "label": "..."} (birinchi elementda),
   sahnada "timer":3 — emoji o'rnida doiraviy 3-2-1 sanoq (make_video'da "pad":2 bilan o'ylash vaqti), "tone":"ok"|"bad" — yashil/qizil javob yorlig'i; counter — butun video davomida tepada jonli hisoblagich.
"""
import json, sys, os, subprocess, html
from playwright.sync_api import sync_playwright

spec = json.load(open(sys.argv[1])); base = os.path.abspath(sys.argv[2]); out = os.path.abspath(sys.argv[3])
work = os.path.splitext(base)[0] + "_work"; fr = os.path.splitext(out)[0] + "_frames"; os.makedirs(fr, exist_ok=True)
T = os.path.dirname(os.path.abspath(__file__))
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).strip())
D = [dur(f"{work}/p{i}.mp4") for i in range(len(spec))]
TOTAL = sum(D); FPS = 30
BGS = {"qon":"radial-gradient(circle at 50% 40%,#9f1239 0%,#4c0519 55%,#12000a 100%)",
       "yangiyil":"radial-gradient(circle at 50% 30%,#166534 0%,#052e16 55%,#01130a 100%)",
       "qizil":"radial-gradient(circle at 50% 30%,#dc2626 0%,#7f1d1d 55%,#3b0606 100%)",
       "binafsha":"radial-gradient(circle at 50% 30%,#9333ea 0%,#4c1d95 55%,#1e0533 100%)",
       "quyosh":"linear-gradient(160deg,#f97316 0%,#db2777 55%,#4c1d95 100%)",
       "zumrad":"radial-gradient(circle at 50% 30%,#0d9488 0%,#134e4a 55%,#042f2e 100%)",
       "kosmos":"radial-gradient(circle at 50% 30%,#1e1b4b 0%,#0b0a24 60%,#000 100%)"}
BG = BGS.get(os.environ.get("BG","qon"), BGS["qon"])
PART = os.environ.get("PART","qon")  # zarracha turi: qon (qizil hujayralar) | qor | yulduz
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
LOGO = "file://" + T + "/talaba_uz_profil.png"
cnt = spec[0].get("counter")
scenes = []
for s in spec:
    if s.get("ad"): scenes.append({"ad":1,"text":s["text"]})
    else: scenes.append({"emoji":s["emoji"],"label":html.escape(s["label"]),"text":s["text"],"timer":s.get("timer",0),"tone":s.get("tone",""),"d":D[len(scenes)]})

PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;src:url("%(font)s");font-weight:100 900}
html,body{margin:0;background:#000}
#c{width:1080px;height:1920px;position:relative;overflow:hidden;background:%(bg)s;font-family:M,'Noto Color Emoji',sans-serif;color:#fff;text-align:center}
#pp{position:absolute;inset:0}
.p{position:absolute;border-radius:50%%}
#fl{position:absolute;top:100px;left:0;right:0}
#fl span{background:#ffffff22;border:3px solid #ffffff66;font-weight:800;font-size:40px;padding:12px 34px;border-radius:40px}
#cn{position:absolute;top:195px;left:60px;right:60px;background:#00000077;border:4px solid #facc15;border-radius:30px;padding:16px 10px;font-weight:900;font-size:84px;line-height:1.1;display:%(cnd)s}
#cn small{display:block;font-size:32px;font-weight:700;color:#facc15;letter-spacing:2px}
#st{position:absolute;left:70px;right:70px;top:420px;bottom:430px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.e{font-size:250px;line-height:1.1;font-family:'Noto Color Emoji'}
.l{background:#facc15;color:#1a0510;font-weight:900;font-size:60px;padding:12px 40px;border-radius:24px;margin:40px 0;letter-spacing:3px}
.t{font-weight:900;font-size:90px;line-height:1.18}
.t b{color:#facc15}
.w{display:inline-block;margin:0 .13em}
.l.ok{background:#22c55e;color:#fff}.l.bad{background:#ef4444;color:#fff}
.tm{width:300px;height:300px;border-radius:50%%;display:flex;align-items:center;justify-content:center}
.tm i{width:240px;height:240px;border-radius:50%%;background:#1a0510;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;font-size:160px;color:#facc15}
.logo{width:400px;border-radius:50%%}
#h{position:absolute;bottom:395px;left:0;right:0;font-weight:800;font-size:40px;color:#ffffffaa}
#bn{position:absolute;bottom:290px;left:90px;right:90px;background:#facc15;color:#1a0510;font-weight:900;font-size:40px;padding:16px 20px;border-radius:22px;white-space:nowrap}
#pb{position:absolute;bottom:0;left:0;height:14px;background:#facc15}
</style></head><body><div id="c"><div id="pp"></div>
<div id="fl"><span>🔔 Obuna bo'ling — har kuni yangi</span></div>
<div id="cn"><small>%(cnl)s</small><span id="cv">0</span></div>
<div id="st"></div><div id="h">@talaba__uz</div><div id="bn">%(bnr)s</div><div id="pb"></div></div>
<script>
const S=%(scenes)s, LOGO="%(logo)s", RATE=%(rate)s, TOTAL=%(total)s, PART="%(part)s";
let cur=-1; const P=[];
for(let i=0;i<46;i++){const d=document.createElement('div');d.className='p';const r=PART=='qon'?18+Math.random()*34:6+Math.random()*16;
 d.style.width=d.style.height=r+'px';
 d.style.background=PART=='qon'?'radial-gradient(circle at 40%% 40%%,#fb7185,#be123c 60%%,#881337)':'#fff';
 P.push({d,x:Math.random()*1080,y:Math.random()*1920,v:(PART=='qor'?60:35)+Math.random()*90,a:Math.random()*6,o:.25+Math.random()*.5});document.getElementById('pp').appendChild(d)}
function setScene(i){const s=S[i],st=document.getElementById('st');
 if(s.ad){st.innerHTML='<img class="logo" id="em" src="'+LOGO+'"><div class="t" id="tx" style="margin-top:60px">'+s.text+'</div><div class="l" id="lb" style="font-size:58px;white-space:nowrap">👉 Profilga kiring 🎁</div>';}
 else{st.innerHTML=(s.timer?'<div class="tm" id="em"><i id="tn"></i></div>':'<div class="e" id="em">'+s.emoji+'</div>')+'<div class="l '+s.tone+'" id="lb">'+s.label+'</div><div class="t" id="tx">'+s.text+'</div>';}
 // so'zlarni bo'lish (b ichidagilarni ham)
 const tx=document.getElementById('tx');
 const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType==3){const f=document.createDocumentFragment();c.textContent.split(/(\\s+)/).forEach(w=>{if(!w.trim()){f.appendChild(document.createTextNode(' '));return}const sp=document.createElement('span');sp.className='w';sp.textContent=w;f.appendChild(sp)});c.replaceWith(f)}else walk(c)})};
 walk(tx);}
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
const back=x=>{if(x<=0)return 0;if(x>=1)return 1;const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function setT(i,t,g){ if(i!=cur){setScene(i);cur=i}
 const em=document.getElementById('em'),lb=document.getElementById('lb');
 em.style.transform='scale('+back(t/0.45)+') translateY('+(Math.sin(g*3)*12)+'px) rotate('+(Math.sin(g*2)*4)+'deg)';
 if(S[i].timer){const d=S[i].d,n=S[i].timer,r=Math.max(0,Math.min(1,(d-t)/Math.min(d,n)));document.getElementById('tn').textContent=Math.max(1,Math.ceil(r*n));em.style.background='conic-gradient(#facc15 '+(r*360)+'deg,#ffffff33 0)';em.style.transform='scale('+back(t/0.45)*(1+0.07*Math.max(0,1-((d-t<n?n-(d-t):0)%%1)*5))+')';}
 lb.style.opacity=ease((t-0.15)/0.3); lb.style.transform='translateY('+(-40*(1-ease((t-0.15)/0.3)))+'px)';
 document.querySelectorAll('#tx .w').forEach((w,k)=>{const x=(t-0.3-k*0.09)/0.28;w.style.opacity=ease(x);w.style.transform='scale('+(0.4+0.6*back(x))+') translateY('+(30*(1-ease(x)))+'px)'});
 for(const p of P){let y=PART=='qon'?(p.y-p.v*g)%%1920:(p.y+p.v*g)%%1920;if(y<0)y+=1920;p.d.style.transform='translate('+(p.x+Math.sin(g*1.3+p.a)*40)+'px,'+(y-40)+'px)';p.d.style.opacity=p.o}
 if(RATE){const v=Math.floor(RATE*g);document.getElementById('cv').textContent='+'+v.toLocaleString('ru-RU');
   const beat=(g*1.2)%%1; document.getElementById('cn').style.transform='scale('+(1+0.04*Math.max(0,1-beat*6))+')';}
 document.getElementById('pb').style.width=(1080*g/TOTAL)+'px';
}
</script></body></html>""" % dict(font=FONT, bg=BG, cnd="block" if cnt else "none", cnl=(cnt or {}).get("label",""),
    scenes=json.dumps(scenes, ensure_ascii=False), logo=LOGO, rate=(cnt or {}).get("rate",0), total=TOTAL, part=PART, bnr=os.environ.get("BANNER","📚 Mustaqil ish, slayd 👉 profilda"))
open(f"{fr}/page.html","w").write(PAGE)
starts = [sum(D[:i]) for i in range(len(D))]
N = int(TOTAL * FPS)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://" + fr + "/page.html"); pg.wait_for_timeout(500)
    el = pg.query_selector("#c")
    for k in range(N):
        g = k / FPS; i = max(j for j in range(len(D)) if starts[j] <= g + 1e-9)
        pg.evaluate(f"setT({i},{g-starts[i]:.4f},{g:.4f})")
        pg.screenshot(path=f"{fr}/f{k:05d}.jpg", type="jpeg", quality=97)
    b.close()
subprocess.run(["ffmpeg","-y","-v","error","-framerate",str(FPS),"-i",f"{fr}/f%05d.jpg","-i",base,"-map","0:v","-map","1:a",
    "-c:v","libx264","-preset","slow","-crf","16","-pix_fmt","yuv420p","-c:a","copy","-shortest","-movflags","+faststart",out],check=True)
print(out, dur(out))
