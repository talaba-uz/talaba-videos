// 2026-12-26: FIL USLUBIDAGI yangi majoz sahnalari (qorong'i kinematografik siluet, rim yorug'i).
// hk_* — Haykaltarosh va tosh (ot) | py_* — To'la piyola | ec_* — Echki va tor uy | m_bilaman, m_oila — zamonaviy
// --- umumiy ---
function quyosh(t,p,x){const tt=ease(E(p*1.3));sky('#1a0f2e','#c2410c','#3b1206',[x||540,1180-130*tt],t);
 const sg=g.createRadialGradient(x||540,1150,20,x||540,1150,700);sg.addColorStop(0,'rgba(255,190,90,.7)');sg.addColorStop(1,'rgba(255,120,50,0)');g.fillStyle=sg;g.fillRect(-200,300,1480,1300);ground(1300,'#0a0503','rgba(255,170,90,.6)');}
function shom(sunx){kun('#2b2147','#a0567a','#f2a07b',[sunx||220,900,80,'255,200,150',.5]);hill(1180,'#6a3b5a',30,200,1);}
function nur(x,y,r,rgb,a){const lg=g.createRadialGradient(x,y,10,x,y,r);lg.addColorStop(0,'rgba('+rgb+','+a+')');lg.addColorStop(1,'rgba('+rgb+',0)');g.fillStyle=lg;g.fillRect(x-r,y-r,2*r,2*r);}
function sanoq(arr,p,y){g.font='800 64px M';g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle='rgba(255,255,255,.85)';g.fillText(arr[Math.min(arr.length-1,Math.floor(p*arr.length))],540,y||440);}
// --- OT (haykal) --- (x,y)=tuyoq tagi, o'ngga qaragan, ~430*s baland
function ot(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const c=o.col||'#0b0a10';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';g.lineJoin='round';
 if(o.glow){g.shadowColor=o.glow;g.shadowBlur=40;}
 const L=(pts,w)=>{g.lineWidth=w;g.beginPath();g.moveTo(pts[0][0],pts[0][1]);for(const q of pts.slice(1))g.lineTo(q[0],q[1]);g.stroke();};
 g.beginPath();g.ellipse(0,-235,150,72,0,0,7);g.fill();
 g.beginPath();g.moveTo(80,-280);g.lineTo(150,-400);g.quadraticCurveTo(175,-430,205,-405);g.lineTo(165,-230);g.closePath();g.fill();
 g.save();g.translate(205,-390);g.rotate(.62);g.beginPath();g.ellipse(36,0,66,30,0,0,7);g.fill();g.restore();
 g.beginPath();g.moveTo(170,-418);g.lineTo(178,-462);g.lineTo(192,-414);g.fill();
 const r=o.rear||0;
 L([[110,-200],[140-40*r,-110-60*r],[130+20*r,-10-120*r]],22);
 L([[80,-200],[95,-105],[92,-8]],22);
 L([[-110,-205],[-140,-110],[-118,-8]],24);L([[-80,-200],[-92,-105],[-75,-8]],22);
 g.lineWidth=18;g.beginPath();g.moveTo(-145,-260);g.bezierCurveTo(-200,-240,-205,-160,-190,-110+6*Math.sin((o.t||0)*2));g.stroke();
 g.lineWidth=10;for(let i=0;i<5;i++){g.beginPath();g.moveTo(150-i*16+12,-420+i*30);g.lineTo(130-i*16-6,-405+i*30+8);g.stroke();}
 g.shadowBlur=0;
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,-235,150,72,0,Math.PI*1.08,Math.PI*1.9);g.stroke();g.beginPath();g.moveTo(80,-282);g.lineTo(150,-402);g.quadraticCurveTo(175,-432,205,-407);g.stroke();}
 if(o.eye){g.fillStyle=o.eye;g.beginPath();g.arc(218,-402,5,0,7);g.fill();}
 g.restore();}
const TOSHP=[[-250,0],[-280,-140],[-240,-330],[-150,-460],[20,-510],[190,-470],[300,-330],[320,-150],[290,0]];
function toshPath(){g.beginPath();g.moveTo(TOSHP[0][0],TOSHP[0][1]);for(const q of TOSHP.slice(1))g.lineTo(q[0],q[1]);g.closePath();}
// tosh: rev=0 butun tosh, 1=to'liq ot; hid=ichidagi ot ko'rinishi (porlash)
function tosh(x,y,s,t,o={}){const rev=o.rev||0;g.save();g.translate(x,y);g.scale(s,s);
 if(rev>0){g.fillStyle='#16141c';g.beginPath();g.moveTo(-250,0);g.lineTo(-230,-40);g.lineTo(260,-50);g.lineTo(290,0);g.fill();
  ot(0,-40,1,{col:o.stone||'#2c2833',rim:o.rim||'rgba(255,214,150,.8)',t:t,rear:o.rear||0});}
 if(rev<1){g.save();g.globalAlpha=1-rev;const gr=g.createLinearGradient(-280,-500,300,0);gr.addColorStop(0,'#2a2731');gr.addColorStop(1,'#0e0d12');g.fillStyle=gr;toshPath();g.fill();
  g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=5;for(const [a,b,c2,d2] of [[-180,-300,-60,-260],[40,-420,150,-380],[-100,-120,60,-150],[150,-230,260,-200]]){g.beginPath();g.moveTo(a,b);g.lineTo(c2,d2);g.stroke();}
  g.strokeStyle=o.rim||'rgba(170,190,255,.55)';g.lineWidth=5;g.beginPath();g.moveTo(-280,-140);g.lineTo(-240,-330);g.lineTo(-150,-460);g.lineTo(20,-510);g.lineTo(190,-470);g.stroke();g.restore();}
 if(o.hid){g.save();toshPath();g.clip();g.globalAlpha=o.hid;ot(0,-40,1,{col:'rgba(255,200,120,.55)',glow:'rgba(255,190,90,1)',t:t});g.restore();}
 g.restore();}
function chips(x,y,t,n,col){for(let i=0;i<n;i++){const k=(t*1.7+i/n)%1;const a=-.4-i*.37%1.6;g.fillStyle=col||'rgba(200,190,175,'+(1-k)+')';g.save();g.translate(x+Math.cos(a)*260*k,y+Math.sin(a)*200*k+330*k*k);g.rotate(i+t*5);g.fillRect(-6,-4,12,8);g.restore();}}
SAHNA.hk_hook=(t,d,p)=>{nightScene(t,[820,380],['#04030a','#151026','#04030a']);nur(560,1050,520,'255,190,90',.12+.06*Math.sin(t*2));
 tosh(600,1300,1.2,t,{hid:.45+.25*Math.sin(t*2.2)+.2*p});man(170,1305,1.0,{pose:'cane',head:-.15,rim:'rgba(255,200,130,.75)'});};
SAHNA.hk_tosh=(t,d,p)=>{shom(860);ground(1300,'#120a12','rgba(255,170,120,.4)');tosh(540,1300,1.05,t,{rim:'rgba(255,190,140,.6)'});
 const X=[110,230,850,970,330];for(let i=0;i<5;i++)man(X[i],1310,.62+.05*(i%2),{pose:i==1?'point':'stand',flip:X[i]>540,head:i%2?.2:-.1,col:'#120a12',rim:'rgba(255,190,140,.55)'});};
SAHNA.hk_ur=(t,d,p)=>{const day=p<.5;if(day)shom(220);else nightScene(t,[820,380],['#04030a','#151026','#04030a']);ground(1300,day?'#120a12':'#04050a',day?'rgba(255,170,120,.4)':'rgba(140,160,220,.35)');
 nur(600,1050,480,'255,190,90',.18);tosh(640,1300,1.05,t,{rev:.12+.3*p,stone:'#3a3540',rim:day?'rgba(255,190,140,.6)':'rgba(170,190,255,.55)'});
 const sw=Math.abs(Math.sin(t*4));man(230,1305,1.0,{pose:'throw',col:day?'#120a12':'#0d0f1a',rim:day?'rgba(255,190,140,.7)':'rgba(170,190,255,.7)'});bolg(270,1305-150-175,-.6+1.2*sw);
 chips(340,1050,t,10);sanoq(['1 KUN','100 KUN','200 KUN','1 YIL'],p);};
SAHNA.hk_chiq=(t,d,p)=>{quyosh(t,p,760);const r=.45+.55*ease(E(p*1.4));nur(540,1050,560,'255,214,140',.25*r);
 tosh(540,1300,1.2,t,{rev:r,stone:'#2a2028',rim:'rgba(255,200,120,.95)',rear:ease(E((p-.5)*2))});chips(540,1000,t,8*(1-r),'rgba(255,220,170,.6)');};
function statue(x,y,s,t,rim,rear){tosh(x,y,s,t,{rev:1,stone:'#26202a',rim:rim,rear:rear||0});}
SAHNA.hk_bola=(t,d,p)=>{shom(820);ground(1300,'#120a12','rgba(255,170,120,.45)');statue(560,1300,.95,t,'rgba(255,200,140,.8)',.3);
 man(180,1305,.95,{pose:'cane',col:'#120a12',rim:'rgba(255,190,140,.7)'});man(930,1305,.6,{pose:'point',flip:1,col:'#120a12',rim:'rgba(255,190,140,.7)',head:-.2});
 g.save();g.translate(880,980);g.fillStyle='rgba(255,255,255,.92)';g.beginPath();g.arc(0,0,58,0,7);g.fill();g.beginPath();g.moveTo(10,50);g.lineTo(30,95);g.lineTo(30,45);g.fill();g.fillStyle='#1a1420';g.font='900 80px M';g.textAlign='center';g.textBaseline='middle';g.fillText('?',0,4);g.restore();};
SAHNA.hk_usta=(t,d,p)=>{sky('#05040a','#17101e','#05040a',null,t);nur(560,1000,620,'255,190,110',.3);ground(1300,'#07050a','rgba(255,190,130,.35)');
 statue(660,1300,1.15,t,'rgba(255,200,130,.9)',.3);for(let i=0;i<22;i++){g.fillStyle='#3a3540';g.save();g.translate(80+(i*97)%900,1300+((i*31)%40));g.rotate(i);g.fillRect(-10,-6,20,12);g.restore();}
 man(230,1305,1.25,{pose:'stand',head:.12,rim:'rgba(255,200,130,.85)'});bolg(185,1305-60,.1);};
SAHNA.hk_tong=(t,d,p)=>{quyosh(t,p,780);nur(540,1050,520,'255,214,140',.3);statue(560,1300,1.15,t,'rgba(255,200,120,.95)',.6+.1*Math.sin(t));man(170,1305,1.0,{pose:'stand',head:-.2,col:'#0a0503',rim:'rgba(255,190,110,.9)'});};
SAHNA.hk_tong2=(t,d,p)=>{nightScene(t,[820,380],['#04030a','#151026','#04030a']);nur(560,1050,520,'255,190,90',.2);statue(600,1300,1.2,t,'rgba(255,200,130,.9)',.6);man(170,1305,1.0,{pose:'cane',head:-.15,rim:'rgba(255,200,130,.75)'});};
// --- TO'LA PIYOLA ---
function piyola(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);const w=110,h=70;
 if(o.glow){nur(0,-40,260,'255,214,140',o.glow);}
 g.fillStyle=o.col||'#e9e4da';g.beginPath();g.moveTo(-w,-h);g.bezierCurveTo(-w,-10,-50,0,-34,0);g.lineTo(34,0);g.bezierCurveTo(50,0,w,-10,w,-h);g.closePath();g.fill();
 g.strokeStyle='#2b5aa8';g.lineWidth=7;g.beginPath();g.moveTo(-w+6,-h+16);g.bezierCurveTo(-60,-h+26,60,-h+26,w-6,-h+16);g.stroke();
 g.fillStyle='#1a1410';g.beginPath();g.ellipse(0,-h,w,16,0,0,7);g.fill();
 const f=o.fill||0;if(f>0){g.fillStyle='#b8621f';g.beginPath();g.ellipse(0,-h+(1-f)*30,w*(.8+.2*f)-4,13*(.8+.2*f),0,0,7);g.fill();}
 if(o.over){g.fillStyle='#b8621f';const k=o.over;for(const sx of [-1,1]){g.beginPath();g.moveTo(sx*(w-4),-h);g.quadraticCurveTo(sx*(w+6),-h/2,sx*(w-20),-6);g.lineTo(sx*(w-34),-6);g.quadraticCurveTo(sx*(w-6),-h/2,sx*(w-14),-h);g.fill();}
  g.globalAlpha=.9;g.beginPath();g.ellipse(0,4,w+40+170*k,10+14*k,0,0,7);g.fill();g.globalAlpha=1;}
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,-h,w,16,0,Math.PI,0);g.stroke();}
 g.restore();}
function choynak(x,y,s,ang,o={}){g.save();g.translate(x,y);g.scale(s,s);g.rotate(ang);const c=o.col||'#0d0b10';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';
 g.beginPath();g.ellipse(0,0,120,95,0,0,7);g.fill();g.fillRect(-70,-110,140,30);g.beginPath();g.ellipse(0,-118,30,16,0,0,7);g.fill();
 g.lineWidth=26;g.beginPath();g.moveTo(100,20);g.quadraticCurveTo(170,10,205,-70);g.stroke();
 g.lineWidth=18;g.beginPath();g.moveTo(-105,-50);g.bezierCurveTo(-200,-60,-200,60,-100,45);g.stroke();
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,0,120,95,0,Math.PI*1.05,Math.PI*1.9);g.stroke();g.beginPath();g.moveTo(110,4);g.quadraticCurveTo(168,-4,200,-76);g.stroke();}
 g.restore();}
function oqim(x1,y1,x2,y2,t){g.strokeStyle='#c56b24';g.lineCap='round';g.lineWidth=12;g.beginPath();g.moveTo(x1,y1);g.quadraticCurveTo(x1+20,y1+(y2-y1)*.3,x2+3*Math.sin(t*20),y2);g.stroke();
 g.strokeStyle='rgba(255,210,150,.5)';g.lineWidth=3;g.beginPath();g.moveTo(x1-3,y1);g.quadraticCurveTo(x1+17,y1+(y2-y1)*.3,x2-3,y2);g.stroke();}
function bug(x,y,t,a){g.strokeStyle='rgba(255,255,255,'+(a||.25)+')';g.lineWidth=8;g.lineCap='round';for(let i=0;i<3;i++){g.beginPath();for(let j=0;j<8;j++){const yy=y-j*26-(t*40%26),xx=x+(i-1)*36+12*Math.sin(j*.8+t*2+i);j?g.lineTo(xx,yy):g.moveTo(xx,yy);}g.stroke();}}
function choyxona(t){sky('#05040a','#160f1c','#05040a',null,t);nur(540,640,700,'255,190,110',.22);
 g.strokeStyle='#0a080c';g.lineWidth=6;g.beginPath();g.moveTo(540,0);g.lineTo(540,520);g.stroke();g.fillStyle='#0a080c';g.beginPath();g.moveTo(490,520);g.lineTo(590,520);g.lineTo(570,600);g.lineTo(510,600);g.fill();
 g.fillStyle='rgba(255,214,150,.95)';g.beginPath();g.arc(540,585,16,0,7);g.fill();g.fillStyle='#07060a';g.fillRect(-200,1300,1480,700);}
function xontaxta(x,y,w){g.fillStyle='#120c0a';g.fillRect(x-w/2,y-80,w,22);g.fillRect(x-w/2+20,y-58,18,58);g.fillRect(x+w/2-38,y-58,18,58);g.strokeStyle='rgba(255,200,140,.45)';g.lineWidth=3;g.beginPath();g.moveTo(x-w/2,y-80);g.lineTo(x+w/2,y-80);g.stroke();}
function kursi(x,y,s){g.fillStyle='#0d0a0c';g.fillRect(x-10*s,y-150*s,110*s,26*s);g.fillRect(x-4*s,y-124*s,16*s,124*s);g.fillRect(x+80*s,y-124*s,16*s,124*s);}
function soqol(x,y,s,flip){g.fillStyle='#0d0f1a';g.beginPath();const f=flip?-1:1;g.moveTo(x+f*8*s,y);g.lineTo(x+f*34*s,y+4*s);g.lineTo(x+f*16*s,y+58*s);g.fill();}
SAHNA.py_tok=(t,d,p)=>{sky('#05040a','#170f16','#05040a',null,t);nur(560,1100,620,'255,190,110',.3);
 g.fillStyle='#1c120c';g.fillRect(-200,1290,1480,700);g.strokeStyle='rgba(255,200,140,.4)';g.lineWidth=3;g.beginPath();g.moveTo(-200,1290);g.lineTo(1280,1290);g.stroke();
 piyola(600,1300,2.2,{fill:1,over:.25+.75*ease(p),rim:'rgba(255,214,150,.8)'});choynak(290,820,1.5,.75,{rim:'rgba(255,214,150,.8)'});oqim(587,953,600,1300-2.2*70,t);
 for(let i=0;i<6;i++){const k=(t*1.3+i/6)%1;g.fillStyle='rgba(197,107,36,'+(1-k)+')';g.beginPath();g.arc(600+(i%2?1:-1)*(240+40*k),1290+30*k,6,0,7);g.fill();}bug(600,1060,t,.15);};
SAHNA.py_keldi=(t,d,p)=>{choyxona(t);xontaxta(540,1300,360);piyola(500,1220,.45,{fill:.8});piyola(590,1220,.45,{fill:.8});choynak(540,1180,.32,0);
 kursi(180,1305,1.0);man(170,1305,1.0,{pose:'sit',rim:'rgba(255,200,140,.7)'});soqol(200,1305-312,1.0);
 kursi(900,1305,1.0);man(910,1305,1.0,{pose:'sit',flip:1,rim:'rgba(255,200,140,.7)'});};
SAHNA.py_gap=(t,d,p)=>{SAHNA.py_keldi(t,d,p);const W=['📚','🎓','✒️','📜','💡','📖'];for(let i=0;i<6;i++){const k=(t*.45+i/6)%1;const x=820-150*Math.sin(i*1.7)-60*k,y=760-520*k;g.globalAlpha=Math.min(1,(1-k)*2.5);
  g.fillStyle='rgba(255,255,255,.93)';g.beginPath();g.roundRect(x-70,y-48,140,96,30);g.fill();g.font='54px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.fillText(W[i],x,y+2);}g.globalAlpha=1;};
SAHNA.py_quy=(t,d,p)=>{choyxona(t);xontaxta(600,1300,420);const f=E(p*2.2);piyola(620,1220,.9,{fill:Math.min(1,f),over:E((p-.45)*1.8),rim:'rgba(255,214,150,.8)'});
 man(260,1305,1.15,{pose:'point',rim:'rgba(255,200,140,.75)'});soqol(294,1305-358,1.15);choynak(457,1004,.55,.8,{rim:'rgba(255,200,140,.6)'});oqim(563,1058,620,1220-63,t);};
SAHNA.py_bosh=(t,d,p)=>{sky('#03030a','#0e0c1a','#03030a',null,t);const a=ease(E(p*1.5));g.fillStyle='rgba(255,230,180,'+(.12+.12*a)+')';g.beginPath();g.moveTo(470,0);g.lineTo(610,0);g.lineTo(800,1300);g.lineTo(280,1300);g.fill();
 g.fillStyle='#120c0a';g.fillRect(-200,1290,1480,700);g.strokeStyle='rgba(255,200,140,.4)';g.lineWidth=3;g.beginPath();g.moveTo(-200,1290);g.lineTo(1280,1290);g.stroke();
 piyola(540,1300,2.3,{glow:.35+.15*a,rim:'rgba(255,230,180,.9)'});};
SAHNA.m_bilaman=(t,d,p)=>{xona(t);nur(420,1150,420,'110,150,255',.32);g.fillStyle='#0c0a10';g.fillRect(150,1180,460,26);g.fillRect(180,1206,20,100);g.fillRect(560,1206,20,100);
 man(320,1305,1.05,{pose:'phone',sit:1,rim:'rgba(140,170,255,.7)'});man(820,1305,1.12,{pose:'point',flip:1,rim:'rgba(255,200,140,.5)'});
 const k=Math.floor(p*2),b=ease(E((p-k/2)*6));g.save();g.translate(390,760);g.scale(b,b);g.fillStyle='rgba(255,255,255,.95)';g.beginPath();g.roundRect(-200,-70,400,140,40);g.fill();g.beginPath();g.moveTo(-40,60);g.lineTo(-70,120);g.lineTo(10,60);g.fill();
 g.fillStyle=AC;g.font='900 72px M';g.textAlign='center';g.textBaseline='middle';g.fillText('BILAMAN',0,4);g.restore();};
// --- ECHKI VA TOR UY ---
function echki(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const c=o.col||'#0b0a10';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';const ph=o.ph||0;
 g.beginPath();g.ellipse(0,-150,105,52,0,0,7);g.fill();
 g.beginPath();g.moveTo(60,-180);g.lineTo(110,-260);g.lineTo(140,-250);g.lineTo(110,-150);g.fill();
 g.save();g.translate(130,-262);g.rotate(o.bleat?.3*Math.abs(Math.sin(ph*3)):0.35);g.beginPath();g.ellipse(26,8,42,20,.35,0,7);g.fill();g.beginPath();g.moveTo(40,24);g.lineTo(52,62);g.lineTo(62,26);g.fill();
 g.lineWidth=11;g.beginPath();g.moveTo(-4,-12);g.quadraticCurveTo(-30,-62,-62,-40);g.stroke();g.lineWidth=9;g.beginPath();g.moveTo(-14,-2);g.lineTo(-42,6);g.stroke();
 g.fillStyle=o.eye||'rgba(255,230,180,.85)';g.beginPath();g.arc(16,-2,4,0,7);g.fill();g.restore();
 g.lineWidth=12;g.beginPath();g.moveTo(-100,-170);g.lineTo(-128,-205);g.stroke();
 const a=o.walk?.35*Math.sin(ph):0;g.lineWidth=15;for(const [lx,s2] of [[-70,1],[-48,-1],[52,-1],[74,1]]){g.beginPath();g.moveTo(lx,-120);g.lineTo(lx+40*Math.sin(a*s2),-60);g.lineTo(lx+60*Math.sin(a*s2)*.5,0);g.stroke();}
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,-150,105,52,0,Math.PI*1.1,Math.PI*1.9);g.stroke();}
 g.restore();}
// kesimdagi kulba: ichi ko'rinadi; X0..X1 xona, pol 1300
function kulbaIchi(t,warm,shake){const X0=170,X1=910,Y0=900;g.save();if(shake){g.translate(shake*Math.sin(t*37),shake*Math.cos(t*29));}
 g.fillStyle='#120a08';g.beginPath();g.moveTo(X0-60,Y0);g.lineTo(540,Y0-260);g.lineTo(X1+60,Y0);g.fill();g.fillRect(X0-30,Y0,X1-X0+60,1300-Y0);
 const ig=g.createRadialGradient(540,1050,30,540,1050,520);ig.addColorStop(0,warm||'#6b3c1e');ig.addColorStop(1,'#1e110b');g.fillStyle=ig;g.fillRect(X0,Y0+20,X1-X0,1300-Y0-20);
 g.strokeStyle='rgba(255,200,140,.55)';g.lineWidth=4;g.beginPath();g.moveTo(X0-60,Y0);g.lineTo(540,Y0-260);g.lineTo(X1+60,Y0);g.stroke();
 g.fillStyle='rgba(255,220,160,.95)';g.beginPath();g.arc(540,Y0+60,12,0,7);g.fill();g.restore();}
const OILA=[[250,.8,'stand'],[330,.55,'stand'],[410,.62,'stand'],[480,.5,'stand'],[560,.8,'stand'],[640,.58,'stand'],[720,.5,'stand']];
function oila(t,spread,shake,cols){for(let i=0;i<OILA.length;i++){const [x,s,ps]=OILA[i];const xx=spread?220+i*108:350+i*62;const j=shake?Math.max(0,Math.sin(t*9+i*2))*24*(i%2):0;
  man(xx,1300-j,s,{pose:shake&&i%2?'jump':ps,flip:i%3==0,head:spread?-.1:.25*Math.sin(i),col:'#0b0706',rim:spread?'rgba(255,214,150,.6)':null});}}
function daraxt(x,y,s){g.fillStyle='#120a12';g.fillRect(x-22*s,y-420*s,44*s,420*s);g.beginPath();g.ellipse(x,y-470*s,230*s,150*s,0,0,7);g.ellipse(x-150*s,y-400*s,120*s,90*s,0,0,7);g.ellipse(x+160*s,y-400*s,120*s,90*s,0,0,7);g.fill();}
SAHNA.ec_tor=(t,d,p)=>{nightScene(t,[860,330]);kulbaIchi(t);oila(t,0,0);};
SAHNA.ec_tupolon=(t,d,p)=>{nightScene(t,null,['#0a0406','#24100c','#060303']);kulbaIchi(t,'#7a2e1a',6);g.save();g.translate(6*Math.sin(t*37),6*Math.cos(t*29));oila(t,0,1);
 echki(700,1300,.95,{bleat:1,ph:t,flip:Math.sin(t*1.3)>0});const bl=Math.abs(Math.sin(t*3));g.font='900 '+(70+30*bl)+'px M';g.textAlign='center';g.textBaseline='middle';g.lineWidth=10;g.strokeStyle='#000';g.strokeText("MAA!",820,700);g.fillStyle=AC;g.fillText("MAA!",820,700);
 for(let i=0;i<5;i++){const k=(t*.9+i/5)%1;g.save();g.translate(260+i*130,1000-260*Math.sin(Math.PI*k));g.rotate(t*4+i);g.fillStyle=['#d9c3a0','#8a5a3a','#c9b37a','#6b4a3a','#e0d0b0'][i];g.fillRect(-18,-12,36,24);g.restore();}g.restore();};
SAHNA.ec_shikoyat=(t,d,p)=>{shom(820);ground(1300,'#120a12','rgba(255,170,120,.4)');daraxt(190,1300,1.0);kursi(340,1305,.95);man(330,1305,.95,{pose:'sit',col:'#120a12',rim:'rgba(255,190,140,.7)'});soqol(358,1305-296,.95,0);
 man(760,1305,1.1,{pose:Math.sin(t*2.5)>0?'point':'stand',flip:1,head:.25,col:'#120a12',rim:'rgba(255,190,140,.7)'});};
SAHNA.ec_echki=(t,d,p)=>{shom(220);ground(1300,'#120a12','rgba(255,170,120,.4)');uy(850,1300,.95,{col:'#160c16',light:.5,rim:'rgba(255,190,140,.5)'});
 const k=ease(E(p*1.2)),mx=150+380*k;man(mx,1305,1.0,{pose:'walk',ph:k<1?t*6:0,col:'#120a12',rim:'rgba(255,190,140,.7)'});echki(mx-200,1305,.85,{walk:k<1,ph:t*6,col:'#120a12',rim:'rgba(255,190,140,.6)'});
 g.strokeStyle='#c8a070';g.lineWidth=4;g.beginPath();g.moveTo(mx-40,1305-210);g.quadraticCurveTo(mx-90,1305-130,mx-200+130*.85,1305-250*.85);g.stroke();};
SAHNA.ec_chiqar=(t,d,p)=>{nightScene(t,[820,380]);const k=ease(E(p*1.3));nur(800,1150,380,'255,200,130',.35);uy(800,1300,1.05,{col:'#0b0a10',light:.7,rim:'rgba(170,190,255,.5)'});
 g.fillStyle='rgba(255,214,150,.9)';g.fillRect(800+50*1.05,1300-150*1.05,70*1.05,150*1.05);
 man(1000,1305,.95,{pose:'point',flip:1,rim:'rgba(255,214,150,.7)'});echki(760-520*k,1305,.85,{walk:k<1,ph:t*7,flip:1,rim:'rgba(170,190,255,.6)'});};
SAHNA.ec_keng=(t,d,p)=>{quyosh(t,p,900);kulbaIchi(t,'#9a5a2a');g.fillStyle='rgba(255,230,170,.12)';g.beginPath();g.moveTo(900,700);g.lineTo(960,700);g.lineTo(700,1300);g.lineTo(420,1300);g.fill();oila(t,1,0);};
SAHNA.m_oila=(t,d,p)=>{xona(t);nur(540,1000,560,'255,214,150',.35);g.fillStyle='#0c0a08';g.fillRect(260,1170,560,26);g.fillRect(290,1196,20,110);g.fillRect(770,1196,20,110);
 piyola(470,1170,.35,{fill:.8});piyola(610,1170,.35,{fill:.8});
 kursi(200,1305,.95);man(190,1305,.95,{pose:'sit',rim:'rgba(255,214,150,.7)'});kursi(880,1305,.95);man(890,1305,.95,{pose:'sit',flip:1,rim:'rgba(255,214,150,.7)'});
 const e=1-ease(E((p-.5)*2.5));g.globalAlpha=.35+.65*e;man(540,1305,.7,{pose:'stand',rim:'rgba(255,214,150,.6)'});g.globalAlpha=1;
 g.font='70px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5));g.fillText('❤️',540,760);g.globalAlpha=1;};
SAHNA.ec_tong=(t,d,p)=>{quyosh(t,p,760);uy(600,1300,1.15,{col:'#0a0503',light:.9,rim:'rgba(255,190,110,.9)'});
 for(let i=0;i<4;i++)man(250+i*90-(i>1?0:0),1305,[.85,.55,.6,.8][i],{pose:'stand',col:'#0a0503',rim:'rgba(255,190,110,.8)',flip:i>1});
 g.fillStyle='#0a0503';g.fillRect(930,1180,14,125);g.strokeStyle='#c8a070';g.lineWidth=4;g.beginPath();g.moveTo(937,1200);g.quadraticCurveTo(960,1250,985,1230);g.stroke();echki(1010,1305,.6,{col:'#0a0503',rim:'rgba(255,190,110,.8)',flip:1});};
