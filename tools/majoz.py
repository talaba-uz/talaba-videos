"""MAJOZ (ibratli rivoyat) videosi — qorong'i kinematografik siluet sahnalar + KATTA HARFLI so'zma-so'z yozuvlar (kalit so'z qizil).
Ekranda reklama yo'q. Usage: python3 tools/majoz.py scenes.json base.mp4 out.mp4
 - base.mp4 = make_video.py natijasi (ovoz + musiqa; sahna uzunliklari base_work/p{i}.mp4 dan).
 - Har sahnada "sc" (rasm turi) va "cap" (yozuv bo'laklari, *qizil*) bo'ladi. Bo'laklar ovoz davomida so'z uzunligiga qarab taqsimlanadi.
 - sc: fil, qoziq, bola_tortadi, bola_yotadi, yillar, imtihon, telefon, eshik, ozod, yubor + tools/majoz_sahna.js dagi yangi sahnalar
 - ENV: ACCENT=qizil|sariq (kalit so'z rangi), SERIYA="HAYOT SABOQLARI" QISM="1/5" (boshida katta, keyin tepada kichik),
        COVER=muqova.jpg COVER_AT="i:t" COVER_TITLE="QURBAQA VA|ILIQ SUV" (muqova kadri), PREVIEW="0:1.5,3:2"
"""
import json, sys, os, subprocess
from playwright.sync_api import sync_playwright
spec = json.load(open(sys.argv[1])); base = os.path.abspath(sys.argv[2]); out = os.path.abspath(sys.argv[3])
work = os.path.splitext(base)[0] + "_work"; fr = os.path.splitext(out)[0] + "_frames"; os.makedirs(fr, exist_ok=True)
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())
D = [dur(f"{work}/p{i}.mp4") for i in range(len(spec))]
FPS = 30; TOTAL = sum(D)
FONT = "file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
SC = [{"sc": s["sc"], "cap": s["cap"], "d": D[i], "big": s.get("big", ""), "sub": s.get("sub", "")} for i, s in enumerate(spec)]
PAGE = r"""<html><head><style>@font-face{font-family:M;src:url('%s')}body{margin:0;background:#000}</style></head>
<body><canvas id=c width=1080 height=1920></canvas><script>
const S=%s;/*EXTRA*/const c=document.getElementById('c'),g=c.getContext('2d');
let seed=7;const R=()=>{seed=(seed*16807)%%2147483647;return seed/2147483647};
const stars=[...Array(120)].map(()=>[R()*1080,R()*1100,R()*2+.4,R()*6]);
const dust=[...Array(70)].map(()=>[R()*1080,R()*1920,R()*3+1,R()*.6+.2,R()*6]);
const E=x=>x<0?0:x>1?1:x, ease=x=>x*x*(3-2*x);
function sky(top,mid,bot,moon,t){const gr=g.createLinearGradient(0,0,0,1920);gr.addColorStop(0,top);gr.addColorStop(.55,mid);gr.addColorStop(1,bot);g.fillStyle=gr;g.fillRect(-200,-200,1480,2320);
 for(const s of stars){g.globalAlpha=(.25+.3*Math.sin(t*1.5+s[3]))*(moon?1:.4);g.fillStyle='#fff';g.beginPath();g.arc(s[0],s[1],s[2],0,7);g.fill();}g.globalAlpha=1;
 if(moon){const mg=g.createRadialGradient(moon[0],moon[1],10,moon[0],moon[1],260);mg.addColorStop(0,'rgba(220,230,255,.55)');mg.addColorStop(1,'rgba(220,230,255,0)');g.fillStyle=mg;g.fillRect(moon[0]-300,moon[1]-300,600,600);
  g.fillStyle='#e8eeff';g.beginPath();g.arc(moon[0],moon[1],62,0,7);g.fill();}}
function ground(y,col,rim){g.fillStyle=col;g.beginPath();g.moveTo(-200,y);for(let x=-200;x<=1280;x+=40)g.lineTo(x,y+18*Math.sin(x/170)+10*Math.sin(x/53));g.lineTo(1280,2200);g.lineTo(-200,2200);g.fill();
 if(rim){g.strokeStyle=rim;g.lineWidth=3;g.beginPath();g.moveTo(-200,y);for(let x=-200;x<=1280;x+=40)g.lineTo(x,y+18*Math.sin(x/170)+10*Math.sin(x/53));g.stroke();}}
function fog(y,a){const f=g.createLinearGradient(0,y-220,0,y+220);f.addColorStop(0,'rgba(150,170,210,0)');f.addColorStop(.5,'rgba(150,170,210,'+a+')');f.addColorStop(1,'rgba(150,170,210,0)');g.fillStyle=f;g.fillRect(-200,y-220,1480,440);}
// FIL siluet: (x,y) = oyoq tagi markazi, s = o'lcham, baby = bolasi, pull = tortish (0..1), lie = yotgan
function fil(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const col=o.col||'#06070c';const rim=o.rim||'rgba(170,190,255,.55)';
 if(o.lie){g.translate(0,60);g.rotate(0.0);g.scale(1,.72);}
 const lean=(o.pull||0)*-0.12;g.rotate(lean);
 g.fillStyle=col;g.strokeStyle=rim;g.lineWidth=3/s;
 const hb=o.baby?1.25:1;
 const P=()=>{g.beginPath();
  g.ellipse(0,-230,170,120,0,0,7);                    // tana
  g.moveTo(170+40*hb,-260);g.arc(130+40*hb-20,-270,78*hb,0,7);   // bosh
  g.moveTo(0,0);
  for(const lx of [-120,-60,60,115]){g.rect(lx-24,-190,48,190);}   // oyoqlar
  g.fill();};
 P();
 // xartum
 g.lineCap='round';g.strokeStyle=col;g.lineWidth=34*hb;g.beginPath();const hx=150+40*hb-20;g.moveTo(hx+40*hb,-250);
 g.bezierCurveTo(hx+95*hb,-200,hx+70*hb,-90,hx+(o.lie?120:95)*hb,o.lie?-60:-40);g.stroke();
 // quloq
 g.fillStyle=col;g.beginPath();g.ellipse(hx-30*hb,-255,52*hb,70*hb,-.2,0,7);g.fill();
 // dum
 g.strokeStyle=col;g.lineWidth=7;g.beginPath();g.moveTo(-168,-250);g.quadraticCurveTo(-200,-200,-190,-150);g.stroke();
 // qirra yorug'i (rim light) — tana ustida
 g.strokeStyle=rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,-230,170,120,0,Math.PI*1.05,Math.PI*1.95);g.stroke();
 g.beginPath();g.arc(hx,-270,78*hb,Math.PI*1.15,Math.PI*1.9);g.stroke();
 if(!o.baby){g.strokeStyle='rgba(235,230,215,.85)';g.lineWidth=9;g.beginPath();g.moveTo(hx+30,-215);g.quadraticCurveTo(hx+75,-190,hx+85,-215);g.stroke();}
 // ko'z
 g.fillStyle=o.eye||'rgba(200,210,255,.7)';g.beginPath();g.arc(hx+18*hb,-290,5*hb,0,7);g.fill();
 g.restore();}
function qoziq(x,y,s){g.fillStyle='#2a1a10';g.beginPath();g.moveTo(x-11*s,y);g.lineTo(x+11*s,y);g.lineTo(x+8*s,y-70*s);g.lineTo(x-8*s,y-70*s);g.fill();
 g.strokeStyle='rgba(255,210,150,.35)';g.lineWidth=2;g.stroke();}
function arqon(x1,y1,x2,y2,sag,w,glow){g.save();if(glow){g.shadowColor='rgba(255,170,80,.9)';g.shadowBlur=18;}g.strokeStyle='#d9a25e';g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo((x1+x2)/2,(y1+y2)/2+sag,x2,y2);g.stroke();g.restore();}
function odam(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#05060a';
 // o'tirgan odam: bosh, yelka, qo'l
 g.beginPath();g.arc(0,-330,62,0,7);g.fill();
 g.beginPath();g.moveTo(-120,-150);g.quadraticCurveTo(-110,-260,0,-265);g.quadraticCurveTo(110,-260,120,-150);g.lineTo(130,120);g.lineTo(-130,120);g.fill();
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4;g.beginPath();g.arc(0,-330,62,-1.9,-.2);g.stroke();g.beginPath();g.moveTo(10,-265);g.quadraticCurveTo(110,-260,120,-150);g.stroke();}
 g.restore();}
function cap(t,sc){const ch=sc.cap;const L=ch.map(s=>s.replace(/\*/g,'').length+4);const tot=L.reduce((a,b)=>a+b,0);const vd=Math.max(.8,sc.d-.45);
 let acc=0,k=0;for(let i=0;i<ch.length;i++){if(t>=acc/tot*vd)k=i;acc+=L[i];}
 let st=0;for(let i=0;i<k;i++)st+=L[i];const t0=st/tot*vd;const p=E((t-t0)/.18);
 const parts=ch[k].split('*');g.font='900 70px M';let W=0;const ws=parts.map(x=>g.measureText(x).width);W=ws.reduce((a,b)=>a+b,0);
 let sz=70;if(W>960){sz=70*960/W;g.font='900 '+sz+'px M';W=960;}
 g.save();g.translate(540,1480);const sc2=.82+.18*ease(p);g.scale(sc2,sc2);g.globalAlpha=p;g.textBaseline='middle';
 let x=-W/2;g.font='900 '+sz+'px M';for(let i=0;i<parts.length;i++){const w=g.measureText(parts[i]).width;g.lineWidth=10;g.strokeStyle='rgba(0,0,0,.85)';g.lineJoin='round';g.strokeText(parts[i],x,0);
  g.fillStyle=i%%2?AC:'#ffffff';g.fillText(parts[i],x,0);x+=w;}g.restore();}
function scene(n,t,d){const p=t/d;
 g.save();const z=1.0+.08*ease(p);g.translate(540,960);g.scale(z,z);g.translate(-540,-960);
 if(typeof SAHNA!='undefined'&&SAHNA[n])SAHNA[n](t,d,p);
 if(n=='fil'||n=='yillar'||n=='qoziq'){sky('#03050f','#0c1638','#05070f',[800,420],t);fog(1180,.18);ground(1200,'#04050a','rgba(140,160,220,.35)');
  if(n=='qoziq'){g.restore();g.save();const z2=1.0+.12*ease(p);g.translate(540,1150);g.scale(z2,z2);g.translate(-540,-1150);
   sky('#03050f','#0c1638','#05070f',null,t);ground(1250,'#05060b','rgba(140,160,220,.35)');
   fil(150,1262,2.2,{});qoziq(800,1262,2.2);arqon(-20,1235,800,1205,40,9,true);}
  else{const big=n=='yillar'?1.35:1.15;fil(420,1225,big,{});qoziq(860,1212,1.2);arqon(420-120*big+10,1225-25,860,1185,30,5,true);}
  }
 if(n=='bola_tortadi'){sky('#140a06','#3a1a0c','#0b0604',[260,470],t);fog(1160,.12);ground(1200,'#070405','rgba(255,170,110,.35)');
  const pl=.5+.5*Math.sin(t*5);const xx=420+18*pl;fil(xx,1225,.7,{baby:1,pull:pl,rim:'rgba(255,190,130,.6)',flip:1});qoziq(860,1212,1.2);
  arqon(xx+80,1200,860,1185,2,5,true);
  for(const s of dust){const yy=1200-((t*40*s[3]+s[4]*40)%%120);g.fillStyle='rgba(200,150,110,'+(.15*s[3])+')';g.beginPath();g.arc(xx+70+(s[0]%%120)-60,yy,s[2],0,7);g.fill();}}
 if(n=='bola_yotadi'){sky('#05030a','#171028','#050308',[760,380],t);fog(1180,.15);ground(1200,'#050307','rgba(170,150,220,.3)');
  fil(470,1225,.7,{baby:1,lie:1,flip:1,eye:'rgba(150,170,255,.35)'});qoziq(860,1212,1.2);arqon(530,1205,860,1185,25,5,true);}
 if(n=='imtihon'){sky('#020308','#0b1022','#020308',null,t);
  const lg=g.createRadialGradient(560,1180,20,560,1180,520);lg.addColorStop(0,'rgba(255,214,150,.35)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,600,1080,1100);
  g.fillStyle='#0a0705';g.fillRect(-100,1250,1300,800);
  g.save();g.translate(620,1190);g.rotate(-.08);g.fillStyle='#e8e2d4';g.fillRect(-170,-120,340,230);g.fillStyle='#9a9384';for(let i=0;i<5;i++)g.fillRect(-140,-90+i*34,i==4?140:250,8);
  g.strokeStyle='#ef4444';g.lineWidth=8;g.beginPath();g.arc(105,40,52,0,7);g.stroke();g.fillStyle='#ef4444';g.font='900 74px M';g.textAlign='center';g.textBaseline='middle';g.fillText('2',105,44);g.restore();
  odam(330,1250,1.25,{rim:'rgba(255,200,140,.55)'});}
 if(n=='telefon'){sky('#010207','#050a1a','#010207',null,t);
  g.fillStyle='#08101f';g.fillRect(620,260,330,480);g.strokeStyle='#121a2c';g.lineWidth=14;g.strokeRect(620,260,330,480);
  for(const s of stars.slice(0,25)){g.fillStyle='rgba(255,255,255,.4)';g.beginPath();g.arc(630+s[0]%%310,270+s[1]%%460,s[2]*.7,0,7);g.fill();}
  const fl=.85+.15*Math.sin(t*9)*Math.sin(t*3.1);const lg=g.createRadialGradient(470,1060,10,470,1060,420);lg.addColorStop(0,'rgba(110,150,255,'+(.45*fl)+')');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,600,1080,900);
  odam(400,1300,1.3,{rim:'rgba(140,170,255,.75)'});
  g.save();g.translate(520,1090);g.rotate(-.25);g.fillStyle='#0b0d14';g.fillRect(-48,-90,96,180);g.fillStyle='rgba(150,180,255,'+fl+')';g.fillRect(-40,-80,80,160);g.restore();
  g.font='700 110px monospace';g.textAlign='center';g.fillStyle='rgba(239,68,68,.9)';g.shadowColor='#ef4444';g.shadowBlur=25;g.fillText('03:'+String(12+Math.floor(t/2)).padStart(2,'0'),790,1330);g.shadowBlur=0;}
 if(n=='eshik'){sky('#020308','#070b18','#020308',null,t);
  const op=ease(E(p*1.3));const lg=g.createRadialGradient(540,1000,30,540,1000,700);lg.addColorStop(0,'rgba(255,220,160,'+(.25+.35*op)+')');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(-200,0,1480,1920);
  g.fillStyle='#fff3d6';g.fillRect(400,620,280,600*1);g.fillStyle='#0a0806';g.fillRect(400+280*op*.85,620,280*(1-op*.85),600);
  g.fillStyle='#05060a';g.fillRect(-200,1220,1480,800);
  g.save();g.translate(540,1225);g.scale(1.05,1.05);g.fillStyle='#030305';g.beginPath();g.arc(0,-430,44,0,7);g.fill();g.beginPath();g.moveTo(-70,-260);g.quadraticCurveTo(-68,-375,0,-378);g.quadraticCurveTo(68,-375,70,-260);g.lineTo(56,-150);g.lineTo(-56,-150);g.fill();g.beginPath();g.roundRect(-50,-165,42,165,14);g.roundRect(8,-165,42,165,14);g.fill();g.restore();
  arqon(540,1060,250,1260,60,5,false);g.strokeStyle='rgba(0,0,0,.6)';}
 if(n=='ozod'){const tt=ease(E(p*1.4));sky('#1a0f2e','#c2410c','#3b1206',[540,1150-120*tt],t);
  const sg=g.createRadialGradient(540,1150,20,540,1150,700);sg.addColorStop(0,'rgba(255,190,90,.75)');sg.addColorStop(1,'rgba(255,120,50,0)');g.fillStyle=sg;g.fillRect(-200,300,1480,1300);
  ground(1200,'#0a0503','rgba(255,170,90,.6)');fil(330+160*tt,1225,1.15,{rim:'rgba(255,190,110,.9)'});qoziq(860,1212,1.2);
  arqon(860,1185,800,1214,10,5,false);arqon(330+160*tt-130,1200,330+160*tt-60,1230,8,5,false);}
 if(n=='yubor'){sky('#020308','#0b1022','#020308',[540,700],t);fog(1180,.2);ground(1200,'#04050a','rgba(140,160,220,.35)');fil(540,1225,1.0,{});}
 g.restore();
 // vinyetka + plyonka donachalari
 const v=g.createRadialGradient(540,960,500,540,960,1150);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.75)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
 for(const s of dust){const yy=(s[1]-t*25*s[3])%%1920;g.fillStyle='rgba(255,255,255,'+(.06+.05*Math.sin(t+s[4]))+')';g.beginPath();g.arc(s[0],yy<0?yy+1920:yy,s[2]*.8,0,7);g.fill();}}
function setT(i,t,gt){window.CUR=S[i];g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,1080,1920);
 scene(S[i].sc,t,S[i].d);
 if(t<.35){g.globalAlpha=1-t/.35;g.fillStyle='#000';g.fillRect(0,0,1080,1920);g.globalAlpha=1;}
 if(S[i].d-t<.25&&i<S.length-1){g.globalAlpha=1-(S[i].d-t)/.25;g.fillStyle='#000';g.fillRect(0,0,1080,1920);g.globalAlpha=1;}
 if(SER){const bg=g.createLinearGradient(0,1330,0,1640);bg.addColorStop(0,'rgba(0,0,0,0)');bg.addColorStop(.5,'rgba(0,0,0,.38)');bg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=bg;g.fillRect(0,1330,1080,310);}
 cap(t,S[i]);
 g.font='700 28px M';g.textAlign='left';g.fillStyle='rgba(255,255,255,.55)';g.textBaseline='alphabetic';g.fillText('@talaba__uz',70,150);
 if(SER){const a=i==0?1-E((t-2.6)/.4):0;if(a>0){g.save();g.globalAlpha=a;g.fillStyle='rgba(0,0,0,.55)';g.beginPath();g.roundRect(170,300,740,300,40);g.fill();
   g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fff';g.font='900 64px M';g.fillText(SER,540,380);g.fillStyle=AC;g.font='900 150px M';g.fillText(QISM,540,510);g.restore();}
  if(a<1){g.save();g.globalAlpha=1-a;g.textAlign='right';g.textBaseline='alphabetic';g.font='800 30px M';g.fillStyle='rgba(255,255,255,.75)';g.fillText(SER+'  ',1010-g.measureText(QISM).width-6,150);g.fillStyle=AC;g.font='900 34px M';g.fillText(QISM,1010,150);g.restore();}}}
function cover(i,t,title){window.CUR=S[i];g.setTransform(1,0,0,1,0,0);g.fillStyle='#000';g.fillRect(0,0,1080,1920);scene(S[i].sc,t,S[i].d);
 g.fillStyle='rgba(0,0,0,.35)';g.fillRect(0,0,1080,1920);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
 const T=(s,y,sz,col)=>{g.font='900 '+sz+'px M';let w=g.measureText(s).width;if(w>980){sz=sz*980/w;g.font='900 '+sz+'px M';}g.lineWidth=14;g.strokeStyle='rgba(0,0,0,.9)';g.strokeText(s,540,y);g.fillStyle=col;g.fillText(s,540,y);};
 g.fillStyle=AC;g.beginPath();g.roundRect(240,330,600,90,45);g.fill();g.font='900 52px M';g.fillStyle='#111';g.fillText(SER,540,377);
 T(QISM.replace('/',' / '),620,230,AC);T(title[0],1060,96,'#fff');if(title[1])T(title[1],1180,96,'#fff');
 g.font='700 34px M';g.fillStyle='rgba(255,255,255,.8)';g.fillText('@talaba__uz',540,1700);}
window.cover=cover;
window.setT=setT;window.ready=Promise.all([document.fonts.load('900 70px M'),document.fonts.load('700 28px M')]);
</script></body></html>""" % (FONT, json.dumps(SC, ensure_ascii=False))
_acc = {"qizil": "#ef4444", "sariq": "#facc15"}.get(os.environ.get("ACCENT", "qizil"), os.environ.get("ACCENT", "#ef4444"))
import glob as _g
_js = "\n".join(open(f).read() for f in sorted(_g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "majoz_sahna*.js"))))
PAGE = PAGE.replace("/*EXTRA*/", "const AC=%s,SER=%s,QISM=%s,ISM=%s;" % (json.dumps(_acc), json.dumps(os.environ.get("SERIYA", "")), json.dumps(os.environ.get("QISM", "")), json.dumps(os.environ.get("ISM", ""))))
PAGE = PAGE.replace("window.setT=setT;", _js + "\nwindow.setT=setT;")
open(fr + "/page.html", "w").write(PAGE)
starts = [sum(D[:i]) for i in range(len(D))]
ONLY = os.environ.get("PREVIEW")  # "i:t,i:t" — faqat shu kadrlar (tekshirish)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + fr + "/page.html"); pg.evaluate("window.ready"); pg.wait_for_timeout(500)
    if os.environ.get("COVER"):  # COVER=out.jpg COVER_AT="i:t" COVER_TITLE="1-qator|2-qator"
        i, t = os.environ.get("COVER_AT", "0:1.5").split(":"); pg.evaluate("cover(%s,%s,%s)" % (i, t, json.dumps(os.environ.get("COVER_TITLE", "").split("|"))))
        pg.screenshot(path=os.environ["COVER"], type="jpeg", quality=90); b.close(); sys.exit(0)
    if ONLY:
        for k, it in enumerate(ONLY.split(",")):
            i, t = it.split(":"); pg.evaluate(f"setT({i},{t},0)"); pg.screenshot(path=f"{fr}/prev{k}.jpg", type="jpeg", quality=80)
        b.close(); sys.exit(0)
    N = int(TOTAL * FPS)
    for k in range(N):
        gt = k / FPS; i = max(j for j in range(len(D)) if starts[j] <= gt + 1e-9)
        pg.evaluate(f"setT({i},{gt - starts[i]:.4f},{gt:.4f})")
        pg.screenshot(path=f"{fr}/f{k:05d}.jpg", type="jpeg", quality=95)
    b.close()
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{fr}/f%05d.jpg", "-i", base, "-map", "0:v", "-map", "1:a",
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "-movflags", "+faststart", out], check=True)
print(out, dur(out))
