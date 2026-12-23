"""SHAXSIY VIDEO TABRIK (namuna) — kinematografik Yangi yil animatsiyasi, ism zarhal yozuvda.
Usage: NAME=Malika python3 tools/tabrik.py scenes.json base.mp4 out.mp4
 - base.mp4 = make_video.py natijasi (ovoz + musiqa); sahna uzunliklari base_work/p{i}.mp4 dan.
 - sc: intro (sovg'a qutisi ochiladi) | ism (ism harfma-harf zarhal) | sanoq (3-2-1 → 2027 + mushaklar) | tilak (osmon chiroqlari) | archa (bezatilgan archa)
 - 2026-12-23: yangi sahnalar yulduz (uchib tushgan yulduz) | soat (soat millari 12 ga → 2027 + mushaklar); sahnada "cap" (yozuv) va tilak uchun "words" berilsa o'shalar chiqadi; TAILMUSIC (standart shchedryk).
 - Oxiriga ENDSEC soniya OVOZSIZ buyurtma kartasi (faqat musiqa) qo'shiladi. PREVIEW="i:t,..." — faqat kadrlar.
"""
import json, sys, os, subprocess
from playwright.sync_api import sync_playwright
spec = json.load(open(sys.argv[1])); base = os.path.abspath(sys.argv[2]); out = os.path.abspath(sys.argv[3])
work = os.path.splitext(base)[0] + "_work"; fr = os.path.splitext(out)[0] + "_frames"; os.makedirs(fr, exist_ok=True)
T = os.path.dirname(os.path.abspath(__file__))
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())
D = [dur(f"{work}/p{i}.mp4") for i in range(len(spec))]
END = float(os.environ.get("ENDSEC", "3.5")); NAME = os.environ.get("NAME", "Malika")
SC = [{"sc": s["sc"], "d": D[i], "cap": s.get("cap"), "words": s.get("words")} for i, s in enumerate(spec)] + [{"sc": "end", "d": END}]
D = D + [END]; FPS = 30; TOTAL = sum(D)
PAGE = r"""<html><head><style>
@font-face{font-family:M;src:url('file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf')}
@font-face{font-family:GV;src:url('file://%s/fonts/GreatVibes.woff2')}
body{margin:0;background:#000}</style></head><body><canvas id=c width=1080 height=1920></canvas><script>
const S=%s,NAME=%s;const c=document.getElementById('c'),g=c.getContext('2d');
let sd=11;const R=()=>{sd=(sd*16807)%%2147483647;return sd/2147483647};
const E=x=>x<0?0:x>1?1:x,ease=x=>x*x*(3-2*x),back=x=>{x=E(x);const s=1.7;return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const stars=[...Array(140)].map(()=>[R()*1080,R()*1250,R()*2+.3,R()*6]);
const snow=[...Array(160)].map(()=>[R()*1080,R()*1920,R()*4+1,R()*.8+.3,R()*6]);
const bokeh=[...Array(18)].map(()=>[R()*1080,R()*1500+200,R()*60+30,['#fbbf24','#f472b6','#60a5fa','#34d399'][Math.floor(R()*4)],R()*6]);
const pines=[...Array(16)].map((_,i)=>[i*75-20+R()*30,R()*60+150]);
const win=[...Array(7)].map(()=>[R()*1000+40,R()]);
function bgN(t,warm){const gr=g.createLinearGradient(0,0,0,1920);gr.addColorStop(0,'#060a24');gr.addColorStop(.45,warm?'#2a1450':'#141a52');gr.addColorStop(.8,'#3b1a4f');gr.addColorStop(1,'#1a0f2e');g.fillStyle=gr;g.fillRect(0,0,1080,1920);
 for(const s of stars){g.globalAlpha=.3+.4*Math.abs(Math.sin(t*1.3+s[3]));g.fillStyle='#fff';g.beginPath();g.arc(s[0],s[1],s[2],0,7);g.fill();}g.globalAlpha=1;
 for(const b of bokeh){const a=.06+.05*Math.sin(t*1.1+b[4]);const rg=g.createRadialGradient(b[0],b[1],0,b[0],b[1],b[2]);rg.addColorStop(0,b[3]);rg.addColorStop(1,'rgba(0,0,0,0)');g.globalAlpha=a;g.fillStyle=rg;g.beginPath();g.arc(b[0],b[1],b[2],0,7);g.fill();}g.globalAlpha=1;}
function village(t){ // qishloq: qor tepaliklar, archalar, issiq derazalar
 g.fillStyle='#1b2350';g.beginPath();g.moveTo(0,1560);for(let x=0;x<=1080;x+=30)g.lineTo(x,1540+30*Math.sin(x/160));g.lineTo(1080,1920);g.lineTo(0,1920);g.fill();
 for(const p of pines){const x=p[0],h=p[1],y=1555+30*Math.sin(x/160);g.fillStyle='#0b1233';g.beginPath();g.moveTo(x,y-h);g.lineTo(x-h*.32,y);g.lineTo(x+h*.32,y);g.fill();}
 for(const w of win){const x=w[0],y=1600+30*Math.sin(x/160);g.fillStyle='#0d1438';g.fillRect(x-40,y-50,80,60);g.beginPath();g.moveTo(x-50,y-50);g.lineTo(x,y-90);g.lineTo(x+50,y-50);g.fill();
  g.fillStyle='rgba(255,196,110,'+(.75+.2*Math.sin(t*3+w[1]*9))+')';g.fillRect(x-14,y-34,28,24);}
 const sg=g.createLinearGradient(0,1680,0,1920);sg.addColorStop(0,'#dbe7ff');sg.addColorStop(1,'#9fb4e8');g.fillStyle=sg;g.beginPath();g.moveTo(0,1720);for(let x=0;x<=1080;x+=30)g.lineTo(x,1700+25*Math.sin(x/220+1));g.lineTo(1080,1920);g.lineTo(0,1920);g.fill();}
function snowF(t){for(const s of snow){const y=(s[1]+t*60*s[3])%%1990-40,x=s[0]+25*Math.sin(t*.8+s[4]);g.globalAlpha=.35+.45*s[3];g.fillStyle='#fff';g.beginPath();g.arc(x,y,s[2]*s[3],0,7);g.fill();}g.globalAlpha=1;}
function glowText(txt,x,y,font,fill,glow,blur){g.font=font;g.textAlign='center';g.textBaseline='middle';g.shadowColor=glow;g.shadowBlur=blur;g.fillStyle=fill;g.fillText(txt,x,y);g.shadowBlur=0;}
function gold(y0,y1){const gr=g.createLinearGradient(0,y0,0,y1);gr.addColorStop(0,'#fff7d1');gr.addColorStop(.45,'#fcd34d');gr.addColorStop(1,'#b45309');return gr;}
function cap(txt,t,y){const p=E(t/.35);g.globalAlpha=p;g.font='900 54px M';g.textAlign='center';g.textBaseline='middle';g.lineWidth=10;g.strokeStyle='rgba(0,0,0,.55)';g.strokeText(txt,540,y);g.fillStyle='#fff';g.fillText(txt,540,y);g.globalAlpha=1;}
function sparkle(x,y,r,a){g.save();g.translate(x,y);g.globalAlpha=a;g.fillStyle='#fff7d1';g.beginPath();for(let i=0;i<8;i++){const an=i*Math.PI/4,rr=i%%2?r*.25:r;g.lineTo(Math.cos(an)*rr,Math.sin(an)*rr);}g.closePath();g.fill();g.restore();g.globalAlpha=1;}
function firework(cx,cy,t0,t,col,n){const k=t-t0;if(k<0||k>1.8)return;const r=ease(E(k/1.1))*260;const a=1-E((k-.6)/1.2);
 for(let i=0;i<n;i++){const an=i/n*Math.PI*2;const x=cx+Math.cos(an)*r,y=cy+Math.sin(an)*r+60*k*k;g.globalAlpha=a;g.fillStyle=col;g.beginPath();g.arc(x,y,5,0,7);g.fill();
  g.strokeStyle=col;g.lineWidth=2;g.beginPath();g.moveTo(cx+Math.cos(an)*r*.7,cy+Math.sin(an)*r*.7+40*k*k);g.lineTo(x,y);g.stroke();}g.globalAlpha=1;}
function gift(x,y,s,open,t){g.save();g.translate(x,y);g.scale(s,s);
 if(open>0){const lg=g.createRadialGradient(0,-120,10,0,-300,520);lg.addColorStop(0,'rgba(255,236,170,'+(.9*open)+')');lg.addColorStop(1,'rgba(255,236,170,0)');g.fillStyle=lg;g.beginPath();g.moveTo(-150,-110);g.lineTo(150,-110);g.lineTo(420,-900);g.lineTo(-420,-900);g.fill();}
 const bx=g.createLinearGradient(-170,0,170,0);bx.addColorStop(0,'#9f1239');bx.addColorStop(.5,'#e11d48');bx.addColorStop(1,'#881337');g.fillStyle=bx;g.beginPath();g.roundRect(-160,-110,320,250,18);g.fill();
 g.fillStyle='#fcd34d';g.fillRect(-26,-110,52,250);
 g.save();g.translate(0,-110-140*open);g.rotate(-.5*open);g.fillStyle='#be123c';g.beginPath();g.roundRect(-180,-60,360,70,16);g.fill();g.fillStyle='#fcd34d';g.fillRect(-26,-60,52,70);
 g.strokeStyle='#fcd34d';g.lineWidth=22;g.beginPath();g.ellipse(-55,-85,60,32,-.4,0,7);g.stroke();g.beginPath();g.ellipse(55,-85,60,32,.4,0,7);g.stroke();g.restore();
 g.restore();}
function lantern(x,y,s,word,a,t){g.save();g.translate(x+12*Math.sin(t*1.3+x),y);g.scale(s,s);g.globalAlpha=a;
 const lg=g.createRadialGradient(0,0,10,0,0,190);lg.addColorStop(0,'rgba(255,170,60,.55)');lg.addColorStop(1,'rgba(255,120,30,0)');g.fillStyle=lg;g.beginPath();g.arc(0,0,190,0,7);g.fill();
 const bd=g.createLinearGradient(0,-110,0,110);bd.addColorStop(0,'#fde68a');bd.addColorStop(1,'#f97316');g.fillStyle=bd;g.beginPath();g.moveTo(-70,-110);g.lineTo(70,-110);g.lineTo(90,100);g.lineTo(-90,100);g.closePath();g.fill();
 g.fillStyle='#7c2d12';g.fillRect(-90,96,180,10);
 if(word){g.font='900 '+(word.length>6?25:34)+'px M';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#7c2d12';g.fillText(word,0,0);}g.restore();g.globalAlpha=1;}
function tree(x,y,s,t){g.save();g.translate(x,y);g.scale(s,s);
 const lv=[[0,-560,120,150],[0,-450,190,170],[0,-320,260,190],[0,-170,330,200]];
 for(const l of lv){const gr=g.createLinearGradient(0,l[1],0,l[1]+l[3]);gr.addColorStop(0,'#166534');gr.addColorStop(1,'#052e16');g.fillStyle=gr;g.beginPath();g.moveTo(0,l[1]);g.lineTo(-l[2],l[1]+l[3]);g.lineTo(l[2],l[1]+l[3]);g.closePath();g.fill();}
 g.fillStyle='#4a2c1a';g.fillRect(-35,30,70,70);
 const cols=['#fbbf24','#f472b6','#60a5fa','#34d399','#f87171'];
 for(let row=0;row<4;row++){const l=lv[row];for(let i=0;i<9;i++){const f=(i+.5)/9;const yy=l[1]+l[3]*.85;const xx=-l[2]*.9+f*l[2]*1.8;const yb=yy-Math.abs(xx)*.08;const on=.5+.5*Math.sin(t*4+i*1.7+row);
  g.shadowColor=cols[(i+row)%%5];g.shadowBlur=20*on;g.fillStyle=cols[(i+row)%%5];g.globalAlpha=.5+.5*on;g.beginPath();g.arc(xx,yb,9,0,7);g.fill();}}
 g.shadowBlur=0;g.globalAlpha=1;
 const sp=1+.12*Math.sin(t*3);g.save();g.translate(0,-570);g.scale(sp,sp);g.shadowColor='#fde68a';g.shadowBlur=50;g.fillStyle='#fcd34d';g.beginPath();for(let i=0;i<10;i++){const an=-Math.PI/2+i*Math.PI/5,r=i%%2?22:55;g.lineTo(Math.cos(an)*r,Math.sin(an)*r);}g.closePath();g.fill();g.restore();g.shadowBlur=0;
 g.restore();}
function scene(n,t,d,gt,ci){const p=t/d;const CP=(def)=>(S[ci]&&S[ci].cap)||def;
 if(n=='yulduz'){bgN(gt,0);village(gt);snowF(gt);
  const k=ease(E(t/1.6)),sx=980-440*k,sy=160+640*k;
  for(let j=0;j<26;j++){const q=Math.max(0,k-j*.018),x=980-440*q,y=160+640*q;g.globalAlpha=(1-j/26)*.8*(1-E((t-2.2)/.6));g.fillStyle=gold(y-20,y+20);g.beginPath();g.arc(x,y,12*(1-j/26)+2,0,7);g.fill();}
  g.globalAlpha=1;const pl=1+.15*Math.sin(t*5);g.save();g.translate(sx,sy);g.scale(pl*(1+E((t-1.6)/.4)),pl*(1+E((t-1.6)/.4)));g.shadowColor='#fde68a';g.shadowBlur=70;g.fillStyle='#fcd34d';g.beginPath();
  for(let i=0;i<10;i++){const an=-Math.PI/2+i*Math.PI/5,r=i%%2?26:66;g.lineTo(Math.cos(an)*r,Math.sin(an)*r);}g.closePath();g.fill();g.restore();g.shadowBlur=0;
  for(let i=0;i<16;i++){const an=i/16*7+t*.8,rr=150+30*Math.sin(t*3+i);sparkle(sx+Math.cos(an)*rr,sy+Math.sin(an)*rr,12,E((t-1.6)/.5));}
  cap(CP('BU YULDUZ — SIZGA ⭐'),t-1.4,1300);}
 if(n=='soat'){bgN(gt,1);village(gt);const cx=540,cy=800,R0=290,cd=d*.55;
  if(t<cd+.25){const k=E(t/cd),fl=E((t-cd)/.25);g.save();g.globalAlpha=1-fl;
   const rg=g.createRadialGradient(cx,cy,10,cx,cy,R0);rg.addColorStop(0,'#1e2a6e');rg.addColorStop(1,'#0b1033');g.fillStyle=rg;g.beginPath();g.arc(cx,cy,R0,0,7);g.fill();
   g.lineWidth=18;g.strokeStyle=gold(cy-R0,cy+R0);g.shadowColor='rgba(252,211,77,.7)';g.shadowBlur=30;g.beginPath();g.arc(cx,cy,R0,0,7);g.stroke();g.shadowBlur=0;
   for(let i=0;i<12;i++){const an=i/12*Math.PI*2;g.strokeStyle='#fde68a';g.lineWidth=i%%3?5:12;g.beginPath();g.moveTo(cx+Math.sin(an)*(R0-30),cy-Math.cos(an)*(R0-30));g.lineTo(cx+Math.sin(an)*(R0-(i%%3?55:75)),cy-Math.cos(an)*(R0-(i%%3?55:75)));g.stroke();}
   const ma=(-30+30*ease(k))*Math.PI/180, ha=(-2.5+2.5*k)*Math.PI/180;g.lineCap='round';
   g.strokeStyle='#fff7d1';g.lineWidth=16;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.sin(ha)*160,cy-Math.cos(ha)*160);g.stroke();
   g.lineWidth=9;g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+Math.sin(ma)*240,cy-Math.cos(ma)*240);g.stroke();
   g.fillStyle='#fcd34d';g.beginPath();g.arc(cx,cy,18,0,7);g.fill();g.restore();
   if(fl>0){g.globalAlpha=Math.sin(fl*Math.PI);g.fillStyle='#fff7d1';g.fillRect(0,0,1080,1920);g.globalAlpha=1;}
   cap(CP('2027 ESHIK QOQYAPTI 🎆'),t-.3,1300);}
  else{const k=t-cd;const s2=back(k/.6);g.save();g.translate(540,800);g.scale(s2,s2);g.shadowColor='rgba(252,211,77,.9)';g.shadowBlur=60;g.font='900 300px M';g.textAlign='center';g.textBaseline='middle';g.fillStyle=gold(-150,150);g.fillText('2027',0,0);g.restore();g.shadowBlur=0;
   const fw=[[260,420,0,'#f472b6'],[820,380,.3,'#fbbf24'],[540,280,.6,'#60a5fa'],[200,620,.9,'#34d399'],[880,640,1.2,'#f87171'],[540,430,1.6,'#fde68a'],[300,340,2.0,'#a78bfa'],[800,520,2.4,'#fbbf24']];
   for(const f of fw)firework(f[0],f[1],cd+f[2],t,f[3],34);
   cap(CP('2027 ESHIK QOQYAPTI 🎆'),0.5,1300);}
  snowF(gt);}
 if(n=='intro'){bgN(gt,0);village(gt);snowF(gt);
  const drop=back(t/.7);const open=ease(E((t-1.3)/.8));gift(540,700+460*drop,1.15,open,t);
  for(let i=0;i<14;i++){const a=E((t-1.5)/.4)*(1-E((t-3)/1.5));const an=i/14*7+t;sparkle(540+Math.cos(an)*(150+40*Math.sin(t*3+i)),900+Math.sin(an)*(80+260*E(t-1.4)),14,a);}
  cap(CP('FAQAT BITTA ODAM UCHUN 🎁'),t-.4,1370);}
 if(n=='ism'){bgN(gt,1);village(gt);snowF(gt);
  glowText('Aziz',540,560,'400 120px GV','#fde68a','rgba(253,230,138,.8)',25);
  const L=NAME.length,k=E(t/1.6)*L;g.font='400 300px GV';g.textAlign='left';g.textBaseline='middle';const W=g.measureText(NAME).width;let x=540-W/2;
  for(let i=0;i<L;i++){const ch=NAME[i],w=g.measureText(ch).width;const a=E(k-i);if(a>0){g.save();g.globalAlpha=a;g.shadowColor='rgba(252,211,77,.9)';g.shadowBlur=40;g.fillStyle=gold(700,980);g.translate(0,30*(1-ease(a)));g.fillText(ch,x,840);g.restore();
    if(a<1)for(let j=0;j<5;j++)sparkle(x+w*R(),760+R()*160,10+R()*12,1-a);}x+=w;}
  g.globalAlpha=1;for(let j=0;j<10;j++){const an=gt*1.2+j*.63;sparkle(540+Math.cos(an)*(W/2+40),840+Math.sin(an*1.3)*150,8+6*Math.sin(gt*5+j),.6*E((t-1.6)/.5));}
  cap(CP('YANGI YILINGIZ MUBORAK! 🎄'),t-1.2,1120);}
 if(n=='sanoq'){bgN(gt,0);village(gt);
  const cd=d*.42;if(t<cd){const i=Math.min(2,Math.floor(t/(cd/3)));const lt=(t-i*cd/3)/(cd/3);const sc=1.6-.6*ease(E(lt/.3));g.save();g.translate(540,820);g.scale(sc,sc);g.globalAlpha=1-E((lt-.8)/.2);
    glowText(String(3-i),0,0,'900 420px M','#fff','rgba(147,197,253,.9)',60);g.restore();g.globalAlpha=1;}
  else{const k=t-cd;const s=back(k/.6);g.save();g.translate(540,820);g.scale(s,s);g.shadowColor='rgba(252,211,77,.9)';g.shadowBlur=60;g.font='900 300px M';g.textAlign='center';g.textBaseline='middle';g.fillStyle=gold(-150,150);g.fillText('2027',0,0);g.restore();g.shadowBlur=0;
   const fw=[[260,420,0,'#f472b6'],[820,380,.35,'#fbbf24'],[540,300,.7,'#60a5fa'],[200,620,1.1,'#34d399'],[880,640,1.4,'#f87171'],[540,420,1.9,'#fde68a'],[300,360,2.4,'#a78bfa'],[800,500,2.8,'#fbbf24']];
   for(const f of fw)firework(f[0],f[1],cd+f[2],t,f[3],34);
   cap(CP('FAQAT QUVONCH OLIB KELSIN ✨'),k-.5,1120);}
  snowF(gt);}
 if(n=='tilak'){bgN(gt,1);village(gt);
  const W=(S[ci]&&S[ci].words)||["SOG'LIK",'BAXT','OMAD'];const pos=[[290,0],[540,.35],[790,.7]];
  for(let i=0;i<3;i++){const tt=t-pos[i][1]*d*.5;const y=1450-ease(E(tt/(d*.75)))*900-60*Math.sin(i);lantern(pos[i][0],y,1.15,W[i],E(tt/.4),gt);}
  for(let i=0;i<8;i++){const y=1700-((t*70+i*230)%%1500);lantern(80+i*130,y,.35,'',.55,gt+i);}
  snowF(gt);cap(CP('BARCHA ORZULARINGIZ USHALSIN'),t-d*.55,1280);}
 if(n=='archa'){bgN(gt,0);for(let i=0;i<4;i++)firework(200+i*230,300+(i%%2)*120,i*.6+(gt%%3),gt%%3+i*.6,['#fbbf24','#f472b6','#60a5fa','#34d399'][i],28);
  village(gt);tree(540,1430,1.25,gt);for(let i=0;i<3;i++)gift(330+i*210,1530,.33,0,0);snowF(gt);
  glowText('Yangi yilingiz muborak,',540,300,'400 96px GV','#fde68a','rgba(253,230,138,.7)',20);
  g.save();g.globalAlpha=E(t/.6);g.shadowColor='rgba(252,211,77,.9)';g.shadowBlur=40;g.font='400 200px GV';g.textAlign='center';g.textBaseline='middle';g.fillStyle=gold(380,560);g.fillText(NAME+'!',540,470);g.restore();g.shadowBlur=0;}
 if(n=='end'){bgN(gt,1);snowF(gt);
  const a=E(t/.4);g.globalAlpha=a;
  glowText('Siz ham',540,560,'400 130px GV','#fde68a','rgba(253,230,138,.7)',20);
  g.font='900 70px M';g.textAlign='center';g.fillStyle='#fff';g.fillText('YAQININGIZNI',540,720);g.fillStyle=gold(760,840);g.fillText('ISMI BILAN',540,805);g.fillStyle='#fff';g.fillText('TABRIKLANG 🎁',540,890);
  g.fillStyle='#facc15';g.beginPath();g.roundRect(120,1000,840,120,60);g.fill();g.fillStyle='#1e1b4b';g.font='900 44px M';g.fillText('🤖 Profildagi havola → bot',540,1062);
  g.fillStyle='#e0e7ff';g.font='700 40px M';g.fillText('⏳ 31-dekabrgacha ulguring!',540,1210);g.globalAlpha=1;}
 // umumiy: NAMUNA belgisi, vinyetka
 const v=g.createRadialGradient(540,960,520,540,960,1200);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.55)');g.fillStyle=v;g.fillRect(0,0,1080,1920);
 if(n!='end'){g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.roundRect(60,90,270,64,32);g.fill();g.font='800 30px M';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#fde68a';g.fillText('✨ NAMUNA',195,123);}
 g.font='700 28px M';g.textAlign='right';g.fillStyle='rgba(255,255,255,.5)';g.fillText('@talaba__uz',1020,123);}
function setT(i,t,gt){g.setTransform(1,0,0,1,0,0);scene(S[i].sc,t,S[i].d,gt,i);
 if(t<.3){g.globalAlpha=1-t/.3;g.fillStyle='#000';g.fillRect(0,0,1080,1920);g.globalAlpha=1;}}
window.setT=setT;window.ready=Promise.all([document.fonts.load('900 70px M'),document.fonts.load('400 120px GV'),document.fonts.load('700 28px M')]);
</script></body></html>""" % (T, json.dumps(SC), json.dumps(NAME))
open(fr + "/page.html", "w").write(PAGE)
starts = [sum(D[:i]) for i in range(len(D))]
ONLY = os.environ.get("PREVIEW")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto("file://" + fr + "/page.html"); pg.evaluate("window.ready"); pg.wait_for_timeout(600)
    if ONLY:
        for k, it in enumerate(ONLY.split(",")):
            i, t = it.split(":"); i = int(i); pg.evaluate(f"setT({i},{t},{starts[i] + float(t)})"); pg.screenshot(path=f"{fr}/prev{k}.jpg", type="jpeg", quality=80)
        b.close(); sys.exit(0)
    for k in range(int(TOTAL * FPS)):
        gt = k / FPS; i = max(j for j in range(len(D)) if starts[j] <= gt + 1e-9)
        pg.evaluate(f"setT({i},{gt - starts[i]:.4f},{gt:.4f})")
        pg.screenshot(path=f"{fr}/f{k:05d}.jpg", type="jpeg", quality=95)
    b.close()
# audio: base (ovoz+musiqa) + ENDSEC soniya musiqa (ovozsiz), yumshoq so'nish
m = fr + "/tail.wav"; subprocess.run(["python3", T + "/music.py", str(END + .5), m, "9", os.environ.get("TAILMUSIC", "shchedryk")], check=True, stdout=subprocess.DEVNULL)
fc = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo[a0];[2:a]atrim=0:{END},afade=in:st=0:d=0.3,afade=out:st={END-1.2}:d=1.2,volume=0.8,aresample=44100,aformat=channel_layouts=stereo[a1];"
      f"[a0][a1]concat=n=2:v=0:a=1[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{fr}/f%05d.jpg", "-i", base, "-i", m, "-filter_complex", fc,
                "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "-movflags", "+faststart", out], check=True)
print(out, dur(out))
