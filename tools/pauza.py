"""PAUZA O'YINI — 8 s halqa (loop): zaryadka shnuri laptop atrofida uchadi va FAQAT bir lahzada portga ulanadi.
Tomoshabin aynan o'sha lahzada pauza qilishi kerak. Ekranda reklama yo'q (reklama — tavsifda).
Usage: python3 tools/pauza.py out.mp4 [seed]
"""
import sys, os, subprocess, shutil
from playwright.sync_api import sync_playwright
OUT = os.path.abspath(sys.argv[1]); SEED = sys.argv[2] if len(sys.argv) > 2 else "7"
T = os.path.dirname(os.path.abspath(__file__))
FR = os.path.splitext(OUT)[0] + "_frames"; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
DUR, FPS = 8.0, 30
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
HTML = r"""<html><head><style>
@font-face{font-family:M;src:url('%s')}
body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#140d2b;font-family:M}
canvas{position:absolute;left:0;top:0}
</style></head><body><canvas id=c width=1080 height=1920></canvas><script>
const c=document.getElementById('c'),g=c.getContext('2d');const D=%f;
const PX=815,PY=1093;            // laptop port (shnur uchi shu yerga kirishi kerak)
const T0=5.2;                    // ulanadigan yagona lahza
function plug(t){let d=t-T0;const H=0.065;d=Math.sign(d)*Math.max(0,Math.abs(d)-H);const u=d/(D-2*H)*2*Math.PI;
 const x=PX+220*Math.sin(3*u)-260*(1-Math.cos(u))/2+30*Math.sin(5*u)*Math.abs(Math.sin(u/2));
 const y=PY-650*Math.abs(Math.sin(u/2))+50*Math.sin(2*u)*Math.abs(Math.sin(u/2));
 return [x,y];}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r);}
function txt(s,x,y,sz,col,w=800,al='center'){g.font=w+' '+sz+'px M';g.textAlign=al;g.fillStyle=col;g.fillText(s,x,y);}
let stars=[];let r=%s;function rnd(){r=(r*9301+49297)%%233280;return r/233280;}
for(let i=0;i<70;i++)stars.push([rnd()*1080,rnd()*1300,rnd()*2.5+0.5,rnd()*6]);
function draw(t){
 const [x,y]=plug(t);const on=Math.hypot(x-PX,y-PY)<14;
 // fon: tungi xona
 let bg=g.createLinearGradient(0,0,0,1920);bg.addColorStop(0,'#1b1040');bg.addColorStop(.6,'#2a1655');bg.addColorStop(1,'#0e0a22');g.fillStyle=bg;g.fillRect(0,0,1080,1920);
 for(const s of stars){g.globalAlpha=.35+.35*Math.sin(t*2*Math.PI/D*3+s[3]);g.fillStyle='#fff';g.beginPath();g.arc(s[0],s[1],s[2],0,7);g.fill();}g.globalAlpha=1;
 // deraza + oy
 rr(790,330,200,240,14);g.fillStyle='#0b1a3a';g.fill();g.lineWidth=10;g.strokeStyle='#3b2a6e';g.stroke();
 g.fillStyle='#fef3c7';g.beginPath();g.arc(930,390,26,0,7);g.fill();g.fillStyle='#0b1a3a';g.beginPath();g.arc(918,382,24,0,7);g.fill();
 g.strokeStyle='#3b2a6e';g.lineWidth=8;g.beginPath();g.moveTo(890,330);g.lineTo(890,570);g.moveTo(790,450);g.lineTo(990,450);g.stroke();
 // soat (deadline)
 g.fillStyle='#f8fafc';g.beginPath();g.arc(170,450,78,0,7);g.fill();g.lineWidth=9;g.strokeStyle='#ef4444';g.stroke();
 g.strokeStyle='#1e1b4b';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(170,450);g.lineTo(170,395);g.stroke();
 const a=t/D*2*Math.PI*4-Math.PI/2;g.lineWidth=4;g.strokeStyle='#ef4444';g.beginPath();g.moveTo(170,450);g.lineTo(170+62*Math.cos(a),450+62*Math.sin(a));g.stroke();
 txt('23:59',170,575,34,'#fca5a5',800);
 // stol
 g.fillStyle='#4a2c1a';rr(0,1180,1080,80,0);g.fill();g.fillStyle='#2e1b10';g.fillRect(0,1260,1080,660);
 // lampa nuri
 let lg=g.createRadialGradient(540,1020,40,540,1020,520);lg.addColorStop(0,on?'rgba(74,222,128,.35)':'rgba(251,191,36,.18)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,500,1080,900);
 // laptop
 rr(250,700,580,380,26);g.fillStyle='#cbd5e1';g.fill();
 rr(272,722,536,336,14);g.fillStyle=on?'#052e16':'#0f172a';g.fill();
 // ekran ichi
 rr(296,746,488,52,10);g.fillStyle='#1d4ed8';g.fill();txt('📄 Mustaqil_ish.docx',540,783,28,'#fff',700);
 for(let i=0;i<4;i++){g.fillStyle='#334155';rr(310,822+i*34,i==3?260:460,14,7);g.fill();}
 if(on){txt('⚡ ZARYADLANMOQDA',510,1012,32,'#4ade80',900);}
 else{const bl=(Math.floor(t*3)%%2)==0;txt('⚠️ SAQLANMAGAN!',540,1012,38,bl?'#f87171':'#fecaca',900);}
 g.fillStyle='#94a3b8';g.beginPath();g.moveTo(200,1080);g.lineTo(880,1080);g.lineTo(930,1150);g.lineTo(150,1150);g.closePath();g.fill();
 g.fillStyle='#64748b';rr(470,1100,140,26,8);g.fill();
 // port (o'ng tomonda, yuqoridan kiradi)
 g.fillStyle='#111827';rr(PX-24,PY-6,48,16,4);g.fill();
 // batareya belgisi
 rr(690,742,76,34,6);g.strokeStyle=on?'#4ade80':'#f87171';g.lineWidth=4;g.stroke();g.fillStyle=on?'#4ade80':'#ef4444';g.fillRect(695,747,on?66:6,24);g.fillRect(766,752,6,14);
 // talaba (xavotirli)
 g.font='150px serif';g.textAlign='center';g.fillText(on?'🤩':'😰',150,1170);
 // shnur
 const ax=1080,ay=150;g.strokeStyle='#fbbf24';g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(ax,ay);g.bezierCurveTo(ax-120,ay+260,x+40,y-380,x,y-70);g.stroke();
 g.strokeStyle='#f59e0b';g.lineWidth=6;g.stroke();
 // vilka (shtekker)
 g.save();g.translate(x,y);
 rr(-46,-120,92,90,20);g.fillStyle='#fbbf24';g.fill();g.lineWidth=5;g.strokeStyle='#b45309';g.stroke();
 txt('⚡',0,-60,44,'#b45309',900);
 g.fillStyle='#e5e7eb';rr(-18,-32,36,34,5);g.fill();g.strokeStyle='#6b7280';g.lineWidth=3;g.stroke();
 g.restore();
 if(on){g.globalAlpha=.9;for(let k=0;k<10;k++){const an=k/10*7;g.strokeStyle='#fde047';g.lineWidth=6;g.beginPath();g.moveTo(PX+40*Math.cos(an),PY+40*Math.sin(an));g.lineTo(PX+90*Math.cos(an),PY+90*Math.sin(an));g.stroke();}g.globalAlpha=1;}
 // sarlavha
 g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=18;
 g.font='900 74px M';g.textAlign='center';const s1='Mustaqil ishni ',s2='qutqaring';const w1=g.measureText(s1).width,w2=g.measureText(s2).width;const sx=540-(w1+w2)/2;
 g.textAlign='left';g.fillStyle='#fff';g.fillText(s1,sx,150);g.fillStyle='#facc15';g.fillText(s2,sx+w1,150);
 txt('Zaryadka ulanganda pauza qiling ⏸️',540,222,40,'#e9d5ff',700);g.shadowBlur=0;
 // pastki holat
 rr(250,1390,580,86,22);g.fillStyle=on?'#14532d':'#1f2937';g.fill();g.lineWidth=4;g.strokeStyle=on?'#4ade80':'#6b7280';g.stroke();
 txt(on?'BATAREYA: ⚡ ULANDI':'BATAREYA: 1%%',540,1448,40,on?'#bbf7d0':'#fca5a5',900);
 txt('Uddaladingizmi? Skrinshotni izohga tashlang 👇',540,1580,36,'#e2e8f0',700);
 txt('Do\'stingiz uddalay oladimi? 📩',540,1645,36,'#facc15',800);
 txt('@talaba__uz',540,1850,26,'rgba(255,255,255,.45)',700);
}
window.draw=draw;window.ready=Promise.all([document.fonts.load('900 74px M'),document.fonts.load('700 40px M'),document.fonts.load('800 36px M')]);
</script></body></html>""" % (FONT, DUR, SEED)
open(FR + "/page.html", "w").write(HTML)
N = int(DUR * FPS)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + FR + "/page.html"); pg.evaluate("window.ready"); pg.wait_for_timeout(600)
    for k in range(N):
        pg.evaluate(f"draw({k / FPS:.5f})")
        pg.screenshot(path=f"{FR}/f{k:05d}.jpg", type="jpeg", quality=95)
    b.close()
wav = FR + "/m.wav"
subprocess.run(["python3", T + "/music.py", str(DUR), wav, SEED, "quiz"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", FR + "/f%05d.jpg", "-i", wav,
                "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT)
