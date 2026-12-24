// 2026-12-25: FIL USLUBIDAGI yangi majoz sahnalari (qorong'i kinematografik siluet, rim yorug'i).
// sut_*  — Ikki qurbaqa va sut | tv_* — Bo'sh tuvak | dg_* — Duradgorning oxirgi uyi
// --- umumiy ---
function koza(x,y,s,t,o={}){g.save();g.translate(x,y);g.scale(s,s);const top=-380;
 if(o.glow){const gg=g.createRadialGradient(0,top,10,0,top,420);gg.addColorStop(0,'rgba(255,214,110,'+o.glow+')');gg.addColorStop(1,'rgba(255,214,110,0)');g.fillStyle=gg;g.fillRect(-500,top-420,1000,840);}
 g.fillStyle='#120d0b';g.beginPath();g.ellipse(0,top,190,40,0,0,7);g.fill();
 g.fillStyle=o.liq||'#ece6da';g.beginPath();g.ellipse(0,top+8,168,30,0,0,7);g.fill();
 if(o.ripple){g.strokeStyle='rgba(120,110,95,.5)';g.lineWidth=3;for(let i=0;i<3;i++){const r=((t*1.6+i/3)%1);g.globalAlpha=1-r;g.beginPath();g.ellipse(o.rx||0,top+8,20+120*r,4+18*r,0,0,7);g.stroke();}g.globalAlpha=1;}
 if(o.bub){for(let i=0;i<6;i++){const k=(t*.9+i/6)%1;g.fillStyle='rgba(255,255,255,'+(.8-.8*k)+')';g.beginPath();g.arc((o.bx||-60)+12*Math.sin(i*3+t*3),top+8-4*k,4+8*k,0,7);g.fill();}}
 if(o.inner)o.inner(top);
 g.fillStyle='#1a120e';g.beginPath();g.moveTo(-190,top);g.bezierCurveTo(-330,top+160,-300,-30,-120,0);g.lineTo(120,0);g.bezierCurveTo(300,-30,330,top+160,190,top);g.ellipse(0,top,190,40,0,0,Math.PI,false);g.fill();
 g.strokeStyle=o.rim||'rgba(170,190,255,.55)';g.lineWidth=5;g.beginPath();g.ellipse(0,top,190,40,0,0,Math.PI);g.stroke();
 g.beginPath();g.moveTo(-200,top+40);g.bezierCurveTo(-320,top+170,-290,-40,-130,-6);g.stroke();
 g.restore();}
function nightScene(t,moon,tint){sky(tint?tint[0]:'#03050f',tint?tint[1]:'#0c1638',tint?tint[2]:'#05070f',moon,t);fog(1180,.16);ground(1300,'#04050a','rgba(140,160,220,.35)');}
// --- IKKI QURBAQA VA SUT ---
SAHNA.sut_ikki=(t,d,p)=>{nightScene(t,[820,400]);
 koza(540,1310,1.3,t,{liq:'#f2cf5b',glow:.45+.1*Math.sin(t*2),rim:'rgba(255,214,120,.8)',inner:(top)=>{g.fillStyle='#e9b93a';g.fillRect(-90,top-40,180,50);g.fillStyle='rgba(255,240,170,.9)';g.fillRect(-90,top-40,180,8);
  frog(-10,top-40,1.0,{rim:'rgba(255,214,140,.9)'});}});
 koza(170,1330,.55,t,{bub:1,bx:0,rim:'rgba(140,160,220,.4)'});};
SAHNA.sut_tush=(t,d,p)=>{nightScene(t,[260,420]);const k=E(p*1.6);
 koza(540,1310,1.3,t,{ripple:k>.95,inner:(top)=>{}});
 const f=(x0,dx,del)=>{const q=E((p-del)*2.2);if(q>=1){g.save();g.translate(540,1310);g.scale(1.3,1.3);frog(x0+dx,-380+40,.75,{rim:'rgba(170,200,255,.6)'});g.restore();return;}
  frog(540+(x0+dx*q)*1.3,560+q*(1310-1.3*380-560+40),.9,{jump:1,rot:.6-1.2*q,rim:'rgba(170,200,255,.6)'});};
 f(-140,90,0);f(160,-60,.12);};
SAHNA.sut_chok=(t,d,p)=>{nightScene(t,null,['#04030a','#120e24','#04030a']);
 koza(540,1310,1.3,t,{ripple:1,rx:70,bub:p>.4,bx:-80,inner:(top)=>{frog(70,top+40,.75,{rim:'rgba(170,200,255,.6)'});
  const sk=E(p*1.5);if(sk<1){g.save();g.beginPath();g.rect(-200,top-300,400,300+8);g.clip();frog(-90,top+40+70*sk,.75,{tired:1,rim:'rgba(170,200,255,'+(.5-.5*sk)+')'});g.restore();}}});};
SAHNA.sut_tep=(t,d,p)=>{nightScene(t,[800,380]);const th=E(p);
 koza(540,1310,1.3,t,{ripple:1,liq:'rgb('+(236+8*th|0)+','+(230-10*th|0)+','+(218-90*th|0)+')',inner:(top)=>{const b=Math.sin(t*9)*6;frog(0,top+38+b,.8,{rim:'rgba(255,214,140,.75)'});}});
 for(let i=0;i<8;i++){const k=(t*2+i/8)%1;g.fillStyle='rgba(255,250,235,'+(.7-.7*k)+')';g.beginPath();g.arc(540+Math.cos(i*.8)*(120+120*k),1310-1.3*380-10-40*k*Math.abs(Math.sin(i)),5,0,7);g.fill();}
 g.font='800 64px M';g.textAlign='center';g.fillStyle='rgba(255,255,255,.85)';g.fillText(['1 DAQIQA','10 DAQIQA','1 SOAT'][Math.min(2,Math.floor(p*3))],540,440);};
SAHNA.sut_yog=(t,d,p)=>{nightScene(t,[820,380]);const q=E((p-.35)*2);
 koza(540,1310,1.3,t,{liq:'#f2cf5b',glow:.35+.3*q,rim:'rgba(255,214,120,.8)',inner:(top)=>{g.fillStyle='#e9b93a';g.fillRect(-100,top-30,200,40);if(q<=0)frog(0,top-30,.8,{rim:'rgba(255,214,140,.9)'});}});
 if(q>0){const x=540+330*q,y=1310-1.3*410-Math.sin(Math.PI*q)*380+ q*250;frog(x,y,1.0,{jump:q<1,rot:-.5+.5*q,rim:'rgba(255,214,140,.9)'});}};
SAHNA.sut_tong=(t,d,p)=>{const tt=ease(E(p*1.3));sky('#1a0f2e','#c2410c','#3b1206',[540,1180-120*tt],t);
 const sg=g.createRadialGradient(540,1150,20,540,1150,700);sg.addColorStop(0,'rgba(255,190,90,.7)');sg.addColorStop(1,'rgba(255,120,50,0)');g.fillStyle=sg;g.fillRect(-200,300,1480,1300);
 ground(1300,'#0a0503','rgba(255,170,90,.6)');koza(330,1310,.8,t,{liq:'#f2cf5b',rim:'rgba(255,190,110,.8)'});frog(700,1305,1.3,{rim:'rgba(255,190,110,.95)'});};
// --- BO'SH TUVAK ---
function tuvak(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);
 if(o.flower){const fc=o.flower;g.strokeStyle='#1e3b22';g.lineWidth=8;g.beginPath();g.moveTo(0,-90);g.quadraticCurveTo(10*Math.sin((o.t||0)*1.5),-200,0,-260);g.stroke();
  g.fillStyle='#2f5f36';g.beginPath();g.ellipse(-30,-160,34,12,.5,0,7);g.ellipse(30,-190,34,12,-.5,0,7);g.fill();
  for(let i=0;i<6;i++){const a=i*Math.PI/3+(o.t||0)*.3;g.fillStyle=fc;g.beginPath();g.ellipse(Math.cos(a)*30,-260+Math.sin(a)*30,28,16,a,0,7);g.fill();}g.fillStyle='#fde68a';g.beginPath();g.arc(0,-260,16,0,7);g.fill();}
 g.fillStyle=o.col||'#7a3b22';g.beginPath();g.moveTo(-70,-100);g.lineTo(70,-100);g.lineTo(50,0);g.lineTo(-50,0);g.fill();g.fillRect(-80,-115,160,22);
 g.fillStyle='#2a1a10';g.beginPath();g.ellipse(0,-112,72,9,0,0,7);g.fill();
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.moveTo(-80,-115);g.lineTo(80,-115);g.moveTo(70,-100);g.lineTo(50,0);g.stroke();}
 g.restore();}
function tojx(x,y,s,glow){g.save();g.translate(x,y);g.scale(s,s);if(glow){g.shadowColor='rgba(255,210,90,1)';g.shadowBlur=40*glow;}
 g.fillStyle='#f5c542';g.beginPath();g.moveTo(-60,0);g.lineTo(-60,-50);g.lineTo(-30,-20);g.lineTo(0,-70);g.lineTo(30,-20);g.lineTo(60,-50);g.lineTo(60,0);g.closePath();g.fill();
 g.fillStyle='#ef4444';g.beginPath();g.arc(0,-28,8,0,7);g.fill();g.restore();}
function podshoh(x,y,s,o={}){man(x,y,s,Object.assign({col:'#0b0912'},o));g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);
 g.fillStyle=o.col||'#0b0912';g.beginPath();g.moveTo(-50,-270);g.lineTo(50,-270);g.lineTo(85,-10);g.lineTo(-85,-10);g.fill(); // to'n
 g.restore();tojx(x,y-345*s,.62*s,.6);}
function saroy(t,col,rim){g.fillStyle=col;const cren=(x,w,y)=>{for(let k=0;k<w;k+=36)g.fillRect(x-w/2+k,y-26,22,26);};
 const b=(x,w,h)=>{g.fillRect(x-w/2,1300-h,w,h);cren(x,w,1300-h);};
 b(540,560,380);b(150,150,560);b(930,150,560);b(330,200,300);b(750,200,300);
 g.fillStyle='rgba(255,200,120,.22)';g.beginPath();g.roundRect(470,1080,140,220,[70,70,0,0]);g.fill();
 g.fillStyle=rim||'rgba(255,200,120,.75)';for(const [wx,wy] of [[420,1020],[660,1020],[150,860],[930,860],[150,1060],[930,1060],[330,1110],[750,1110]]){g.beginPath();g.roundRect(wx-14,wy-28,28,56,[14,14,0,0]);g.fill();}}
SAHNA.tv_toj=(t,d,p)=>{nightScene(t,[540,360],['#05030c','#1a1030','#05030c']);saroy(t,'#07060c','rgba(255,200,120,.55)');
 const lg=g.createRadialGradient(540,1000,10,540,1000,520);lg.addColorStop(0,'rgba(255,214,140,.35)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,400,1080,1200);
 man(540,1300,.95,{pose:'water',col:'#050408',rim:'rgba(255,214,140,.8)'});tuvak(540+96*.95+10,1300-74*.95+30,.6,{col:'#5a2c1a',rim:'rgba(255,214,140,.8)'});
 const dn=ease(E(p*1.4));tojx(540,1300-345*.95-200*(1-dn)-10,.55,.6+.4*Math.sin(t*3));};
SAHNA.tv_saroy=(t,d,p)=>{nightScene(t,[860,330]);saroy(t,'#151124');const gl=g.createRadialGradient(540,1050,10,540,1050,360);gl.addColorStop(0,'rgba(255,200,120,.45)');gl.addColorStop(1,'rgba(255,200,120,0)');g.fillStyle=gl;g.fillRect(100,600,880,800);podshoh(540,1250,1.05,{pose:'point',flip:0,rim:'rgba(255,214,140,.9)'});
 for(let i=0;i<6;i++)man(170+i*150,1330,.55,{pose:'reach',col:'#030306'});
 for(let i=0;i<14;i++){const k=(t*.7+i/14)%1;g.fillStyle='rgba(255,214,120,'+(1-k)+')';g.beginPath();g.arc(560+i*40%300-150+40*Math.sin(i),900+k*400,6,0,7);g.fill();}};
SAHNA.tv_ek=(t,d,p)=>{xona(t);const lg=g.createRadialGradient(560,1150,10,560,1150,480);lg.addColorStop(0,'rgba(140,170,255,.3)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,600,1080,1000);
 man(380,1305,1.0,{pose:'water',rim:'rgba(140,170,255,.7)'});tuvak(560,1305,1.0,{col:'#4a2616',rim:'rgba(140,170,255,.7)'});
 g.fillStyle='rgba(120,170,255,.85)';for(let i=0;i<8;i++){const k=(t*1.5+i/8)%1;g.beginPath();g.arc(480+60*k,1230-20*k+80*k*k,4,0,7);g.fill();}
 const m=Math.min(2,Math.floor(p*3));g.font='900 110px M';g.textAlign='center';g.fillStyle=AC;g.shadowColor=AC;g.shadowBlur=20;g.fillText((m+1)+' OY',780,520);g.shadowBlur=0;};
SAHNA.tv_gullar=(t,d,p)=>{kun('#9ec5e8','#f9d7c4','#fdecd8',[800,420,70,'255,240,210',.5]);
 g.fillStyle='#c9a98f';g.fillRect(-200,900,1480,30);for(let i=0;i<7;i++)g.fillRect(i*170+20,700,36,220);g.fillStyle='#d9bba0';g.fillRect(-200,930,1480,400);g.fillStyle='#8a6a58';g.fillRect(-200,1300,1480,700);
 const C=['#f472b6','#facc15','#fb923c','#c084fc','#f87171'];for(let i=0;i<5;i++){man(110+i*150,1300,.75,{pose:'stand',col:'#2a2230'});tuvak(110+i*150+30,1300-80,.55,{flower:C[i],t:t+i});}
 man(900,1300,.75,{pose:'stand',head:.45,col:'#1a1420'});tuvak(930,1300-80,.55,{col:'#6b3a22'});};
SAHNA.tv_tanla=(t,d,p)=>{nightScene(t,null,['#05030c','#140c26','#05030c']);saroy(t,'#151124','rgba(255,200,120,.35)');
 const lb=ease(E(p*1.5));g.fillStyle='rgba(255,224,160,'+(.25*lb)+')';g.beginPath();g.moveTo(700,0);g.lineTo(860,0);g.lineTo(1010,1310);g.lineTo(650,1310);g.fill();
 podshoh(330,1310,1.1,{pose:'point',rim:'rgba(255,214,140,.95)'});man(820,1310,.8,{pose:'water',flip:1,col:'#050408',rim:'rgba(255,224,160,.9)'});tuvak(820-96*.8-10,1310-74*.8+30,.5,{col:'#5a2c1a',rim:'rgba(255,224,160,.9)'});};
SAHNA.tv_urug=(t,d,p)=>{sky('#0a0406','#2a0c0a','#060303',null,t);ground(1300,'#050303','rgba(255,140,90,.35)');
 qozon(540,1310,1.25,.85,t,(top)=>{g.fillStyle='#6f6455';g.beginPath();g.ellipse(0,top+6,208,38,0,0,7);g.fill();g.fillStyle='#e8d3a6';for(let i=0;i<22;i++){const a=i*2.4+t*.8,r=20+((i*37)%150);g.beginPath();g.ellipse(Math.cos(a)*r,top+6+Math.sin(a)*r*.18,9,5,a,0,7);g.fill();}});};
SAHNA.tv_bola=(t,d,p)=>{const tt=ease(E(p*1.3));sky('#1a0f2e','#c2410c','#3b1206',[540,1180-120*tt],t);
 const sg=g.createRadialGradient(540,1150,20,540,1150,700);sg.addColorStop(0,'rgba(255,190,90,.7)');sg.addColorStop(1,'rgba(255,120,50,0)');g.fillStyle=sg;g.fillRect(-200,300,1480,1300);ground(1300,'#0a0503','rgba(255,170,90,.6)');
 man(540,1300,1.2,{pose:'water',col:'#0a0503',rim:'rgba(255,190,110,.9)'});tuvak(540+96*1.2+12,1300-74*1.2+36,.75,{col:'#3a1a0e',rim:'rgba(255,190,110,.9)'});tojx(540,1300-345*1.2-12,.7,.5+.5*tt);};
// --- DURADGORNING OXIRGI UYI ---
function uy(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);const c=o.col||'#0b0a10';const cr=o.crooked||0;
 if(o.frame){g.strokeStyle=c;g.lineWidth=14;for(const bx of [-150,-50,50,150]){g.beginPath();g.moveTo(bx,0);g.lineTo(bx,-260);g.stroke();}g.beginPath();g.moveTo(-170,-260);g.lineTo(170,-260);g.moveTo(-180,-250);g.lineTo(0,-400*Math.min(1,o.frame));g.lineTo(180,-250);g.stroke();
  if(o.rim){g.strokeStyle=o.rim;g.lineWidth=3;g.beginPath();g.moveTo(-180,-250);g.lineTo(0,-400*Math.min(1,o.frame));g.stroke();}g.restore();return;}
 g.rotate(cr*.05);g.fillStyle=c;g.beginPath();g.moveTo(-170,0);g.lineTo(-170+cr*20,-260);g.lineTo(170,-260-cr*25);g.lineTo(170,0);g.fill();
 g.beginPath();g.moveTo(-200+cr*20,-250);g.lineTo(cr*30,-420+cr*30);g.lineTo(200,-260-cr*25);g.fill();
 if(cr){g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=4;for(let i=0;i<6;i++){g.beginPath();g.moveTo(-160,-30-i*40);g.lineTo(160,-30-i*40-cr*(i%2?14:-8));g.stroke();}
  g.fillStyle='#000';g.fillRect(40,-150,70,20);}
 const wl=o.light==null?.8:o.light;g.fillStyle='rgba(255,210,140,'+wl+')';g.save();g.translate(-80,-170);g.rotate(cr*.12);g.fillRect(-35,-35,70,70);g.restore();
 g.fillStyle=cr?'#1a1410':'#2a1a10';g.fillRect(50,-150,70,150);
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4;g.beginPath();g.moveTo(-200+cr*20,-250);g.lineTo(cr*30,-420+cr*30);g.lineTo(200,-260-cr*25);g.stroke();}
 g.restore();}
function bolg(x,y,ang){g.save();g.translate(x,y);g.rotate(ang);g.fillStyle='#0b0a10';g.fillRect(-5,-70,10,70);g.fillRect(-22,-86,44,20);g.restore();}
SAHNA.dg_uy=(t,d,p)=>{nightScene(t,[820,380],['#04030a','#151026','#04030a']);
 for(let i=0;i<30;i++){const x=(i*137)%1080,y=(i*311+t*900)%1920;g.strokeStyle='rgba(200,210,255,.35)';g.lineWidth=2;g.beginPath();g.moveTo(x,y);g.lineTo(x-6,y+36);g.stroke();}
 uy(600,1300,1.55,{crooked:1,light:.15,rim:'rgba(160,180,255,.5)'});man(230,1305,1.0,{pose:'cane',head:.35,rim:'rgba(160,180,255,.7)'});};
SAHNA.dg_qur=(t,d,p)=>{kun('#2b2147','#a0567a','#f2a07b',[220,900,80,'255,200,150',.5]);hill(1180,'#6a3b5a',30,200,1);
 uy(160,1300,.6,{col:'#1a0f1e',light:.6});uy(920,1300,.7,{col:'#1a0f1e',light:.6});ground(1300,'#120a12','rgba(255,170,120,.4)');
 uy(620,1300,1.25,{frame:1,col:'#120a12',rim:'rgba(255,190,140,.6)'});const sw=Math.abs(Math.sin(t*4));man(330,1305,1.0,{pose:'throw',col:'#120a12',rim:'rgba(255,190,140,.7)'});bolg(330+78*1.0*0+40,1305-150-215+40,-.6+1.2*sw);
 g.font='800 64px M';g.textAlign='center';g.fillStyle='rgba(255,255,255,.85)';g.fillText('40 YIL',540,440);};
SAHNA.dg_xojayin=(t,d,p)=>{kun('#2b2147','#a0567a','#f2a07b',[540,1100,90,'255,200,150',.5]);hill(1180,'#6a3b5a',30,200,1);ground(1300,'#120a12','rgba(255,170,120,.4)');
 man(330,1305,1.1,{pose:'cane',head:.2,col:'#120a12',rim:'rgba(255,190,140,.7)'});man(760,1305,1.15,{pose:'point',flip:1,col:'#120a12',rim:'rgba(255,190,140,.7)'});
 g.save();g.translate(540,640);g.fillStyle='rgba(255,255,255,.92)';g.beginPath();g.roundRect(-190,-70,380,140,40);g.fill();g.beginPath();g.moveTo(90,60);g.lineTo(140,120);g.lineTo(130,60);g.fill();
 g.fillStyle='#1a1420';g.font='900 64px M';g.textAlign='center';g.textBaseline='middle';g.fillText('OXIRGISI',0,4);g.restore();};
SAHNA.dg_chala=(t,d,p)=>{nightScene(t,null,['#05040a','#14101e','#05040a']);
 const lg=g.createRadialGradient(540,1050,10,540,1050,520);lg.addColorStop(0,'rgba(255,200,130,.25)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,500,1080,1000);
 g.save();g.translate(540,1000);for(let i=0;i<5;i++){g.save();g.translate(0,-150+i*70);g.rotate((i%2?.06:-.05)+.02*Math.sin(t+i));g.fillStyle=['#5a4030','#4a3426','#6a4a36','#3f2c20','#5a4030'][i];g.fillRect(-300,-28,600,56);
  g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=3;g.beginPath();g.moveTo(-280,-10);g.lineTo(280,4);g.stroke();
  g.strokeStyle='#b8bcc6';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(-220+i*90,0);g.lineTo(-210+i*90,-34);g.lineTo(-180+i*90,-48);g.stroke();g.restore();}
 g.restore();ground(1300,'#05040a','rgba(160,170,220,.3)');man(870,1305,.9,{pose:'stand',head:.25,flip:1,rim:'rgba(255,200,140,.6)'});};
SAHNA.dg_kalit=(t,d,p)=>{kun('#1d1534','#7a3e63','#d9876a',[540,1240,90,'255,200,150',.4]);ground(1300,'#100810','rgba(255,170,120,.45)');
 uy(540,1300,.75,{crooked:1,col:'#160c16',light:.3});man(250,1305,1.05,{pose:'stand',col:'#100810',rim:'rgba(255,190,140,.7)'});man(830,1305,1.1,{pose:'reach',flip:1,col:'#100810',rim:'rgba(255,190,140,.7)'});
 const q=ease(E(p*1.6));g.save();g.translate(540,620+30*Math.sin(t*2));g.rotate(-.4+.1*Math.sin(t*1.5));g.scale(.7+.3*q,.7+.3*q);g.shadowColor='rgba(255,210,90,1)';g.shadowBlur=50;g.strokeStyle='#f5c542';g.lineWidth=22;
 g.beginPath();g.arc(-120,0,60,0,7);g.stroke();g.fillStyle='#f5c542';g.fillRect(-62,-11,240,22);g.fillRect(130,0,22,50);g.fillRect(170,0,18,36);g.restore();};
SAHNA.dg_tong=(t,d,p)=>{const tt=ease(E(p*1.3));sky('#1a0f2e','#c2410c','#3b1206',[760,1180-140*tt],t);
 const sg=g.createRadialGradient(760,1150,20,760,1150,700);sg.addColorStop(0,'rgba(255,190,90,.7)');sg.addColorStop(1,'rgba(255,120,50,0)');g.fillStyle=sg;g.fillRect(-200,300,1480,1300);ground(1300,'#0a0503','rgba(255,170,90,.6)');
 uy(560,1300,1.3,{col:'#0a0503',light:.9,rim:'rgba(255,190,110,.9)'});man(200,1305,1.0,{pose:'stand',col:'#0a0503',rim:'rgba(255,190,110,.9)'});};
