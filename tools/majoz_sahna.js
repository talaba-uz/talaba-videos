// HAYOT SABOQLARI uchun qo'shimcha sahnalar (tools/majoz.py avtomatik qo'shadi). Eski fil sahnalari o'zgarmagan.
// Uslub: tekis 2D siluetlar; kunduzgi rivoyatlar — iliq pastel osmon, tungi/zamonaviy qismlar — qorong'i kinematografik.
// Yangi sc: q_sakra q_iliq q_issiq | t_uzum t_sakra t_ket t_shom | k_pilla k_qaychi k_yiqil k_uch |
//           b_yer b_kulgi b_fasl b_osdi b_ildiz b_odam | d_qirgoq d_bola d_chol d_ot d_tong |
//           m_kalendar m_tong m_kitob m_yolgiz m_zina
const SAHNA={};
function skyG(st){const gr=g.createLinearGradient(0,0,0,1920);for(const [p,c] of st)gr.addColorStop(p,c);g.fillStyle=gr;g.fillRect(-200,-200,1480,2320);}
function sunG(x,y,r,rgb,ga){const sg=g.createRadialGradient(x,y,r*.4,x,y,r*5);sg.addColorStop(0,'rgba('+rgb+','+ga+')');sg.addColorStop(1,'rgba('+rgb+',0)');g.fillStyle=sg;g.fillRect(x-r*5,y-r*5,r*10,r*10);g.fillStyle='rgba('+rgb+',1)';g.beginPath();g.arc(x,y,r,0,7);g.fill();}
function cloud(x,y,s,col){g.fillStyle=col;g.beginPath();g.ellipse(x,y,110*s,34*s,0,0,7);g.ellipse(x-50*s,y-18*s,50*s,36*s,0,0,7);g.ellipse(x+30*s,y-30*s,62*s,46*s,0,0,7);g.fill();}
function hill(y,col,amp,f,ph){g.fillStyle=col;g.beginPath();g.moveTo(-200,2200);for(let x=-200;x<=1280;x+=30)g.lineTo(x,y+amp*Math.sin(x/f+ph)+amp*.4*Math.sin(x/(f*.37)+ph*2));g.lineTo(1280,2200);g.fill();}
function birds(t,n,col,y0){g.strokeStyle=col;g.lineWidth=4;g.lineCap='round';for(let i=0;i<n;i++){const bx=(i*230+t*60)%1300-100,by=y0+i*37%110+8*Math.sin(t*2+i),w=Math.sin(t*7+i)*10;g.beginPath();g.moveTo(bx-18,by-w);g.quadraticCurveTo(bx-6,by-4,bx,by);g.quadraticCurveTo(bx+6,by-4,bx+18,by-w);g.stroke();}}
function nightSky(t,top,mid,bot,moon){sky(top,mid,bot,moon,t);}
// ODAM siluet: (x,y)=oyoq tagi, ~340*s baland. pose: stand walk sit bend throw jump phone water cane point read reach
function man(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const c=o.col||'#0d0f1a';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';g.lineJoin='round';
 const pose=o.pose||'stand',ph=o.ph||0;
 const L=(pts,w)=>{g.lineWidth=w;g.beginPath();g.moveTo(pts[0][0],pts[0][1]);for(const q of pts.slice(1))g.lineTo(q[0],q[1]);g.stroke();};
 if(pose=='sit'||pose=='read'||pose=='phone'&&o.sit){L([[-8,-150],[60,-150],[64,0]],28);L([[10,-150],[74,-146],[80,0]],28);}
 else if(pose=='jump'){L([[-12,-150],[-34,-80],[-22,-10]],26);L([[12,-150],[34,-80],[22,-10]],26);}
 else{const a=(pose=='walk'||pose=='cane'||pose=='point')&&o.ph!=null?.36*Math.sin(ph):0;const k=pose=='bend'?40:0;
  L([[-10,-150],[-10+75*Math.sin(a)+k*.6,-75],[-10+150*Math.sin(a),-150+150*Math.cos(a)]],26);
  L([[10,-150],[10-75*Math.sin(a)+k,-75],[10-150*Math.sin(a)+k*.3,-150+150*Math.cos(a)]],26);}
 g.save();g.translate(0,-150);const lean=o.lean!=null?o.lean:(pose=='bend'?.95:pose=='cane'?.28:pose=='read'?.12:0);g.rotate(lean);
 g.beginPath();g.moveTo(-34,-118);g.quadraticCurveTo(0,-134,34,-118);g.lineTo(27,0);g.lineTo(-27,0);g.closePath();g.fill();
 g.lineWidth=14;g.beginPath();g.moveTo(0,-140);g.lineTo(0,-118);g.stroke();
 g.save();g.translate(0,-162);g.rotate(o.head||0);g.beginPath();g.arc(0,0,27,0,7);g.fill();
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.arc(0,0,27,-2.2,-.2);g.stroke();}g.restore();
 const sh=[[-30,-112],[30,-112]];let A;
 const sw=(pose=='walk'||pose=='point'||pose=='cane')&&o.ph!=null?.3*Math.sin(ph):0;
 switch(pose){
  case 'throw':A=[[[-40,-60],[-42,-8]],[[60,-150],[78,-215]]];break;
  case 'jump':A=[[[-62,-150],[-84,-212]],[[62,-150],[84,-212]]];break;
  case 'phone':A=[[[-34,-50],[6,-88]],[[34,-50],[14,-90]]];break;
  case 'read':A=[[[-20,-48],[40,-70]],[[30,-46],[62,-74]]];break;
  case 'bend':A=[[[10,-58],[38,-8]],[[22,-58],[52,-6]]];break;
  case 'water':A=[[[-38,-60],[-40,-8]],[[48,-74],[86,-72]]];break;
  case 'cane':A=[[[-38,-60],[-40,-8]],[[46,-64],[66,-24]]];break;
  case 'point':A=[[[-38,-60],[-40,-8]],[[60,-108],[100,-112]]];break;
  case 'reach':A=[[[-38,-60],[-40,-8]],[[34,-180],[38,-250]]];break;
  default:A=[[[-38+60*sw,-60],[-40+100*sw,-8]],[[38-60*sw,-60],[40-100*sw,-8]]];}
 L([sh[0],A[0][0],A[0][1]],19);L([sh[1],A[1][0],A[1][1]],19);
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.moveTo(8,-131);g.quadraticCurveTo(34,-124,30,-60);g.stroke();}
 if(pose=='phone'){const fl=o.glow==null?1:o.glow;g.save();g.translate(10,-96);g.rotate(-.3);g.fillStyle='#0b0d14';g.fillRect(-16,-28,32,56);g.fillStyle='rgba(150,190,255,'+fl+')';g.fillRect(-13,-24,26,48);g.restore();}
 if(pose=='read'){g.save();g.translate(58,-78);g.rotate(-.5);g.fillStyle='#efe6d2';g.fillRect(-34,-26,68,46);g.fillStyle=c;g.fillRect(-2,-26,4,46);g.restore();}
 if(pose=='water'){g.save();g.translate(96,-74);g.fillStyle=c;g.beginPath();g.moveTo(-26,-30);g.lineTo(26,-30);g.lineTo(22,26);g.lineTo(-22,26);g.fill();g.lineWidth=9;g.beginPath();g.moveTo(22,-10);g.lineTo(78,30);g.stroke();g.restore();}
 g.restore();
 if(pose=='cane'){g.strokeStyle=c;g.lineWidth=9;g.beginPath();g.moveTo(96,-176);g.lineTo(120,0);g.stroke();}
 g.restore();}
// QURBAQA
function frog(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);g.rotate(o.rot||0);const c=o.col||'#07110b';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';
 g.beginPath();g.ellipse(0,-45,80,48,-.15,0,7);g.fill();g.beginPath();g.ellipse(62,-80,50,34,-.2,0,7);g.fill();
 g.beginPath();g.arc(46,-112,18,0,7);g.arc(82,-114,18,0,7);g.fill();
 if(o.jump){g.lineWidth=22;g.beginPath();g.moveTo(-55,-30);g.lineTo(-130,15);g.lineTo(-210,0);g.stroke();g.lineWidth=15;g.beginPath();g.moveTo(50,-35);g.lineTo(100,25);g.stroke();}
 else{g.beginPath();g.ellipse(-42,-26,50,30,.3,0,7);g.fill();g.lineWidth=15;g.beginPath();g.moveTo(45,-30);g.lineTo(56,2);g.stroke();}
 const ey=o.tired?.35:1;g.fillStyle=o.eye||'rgba(255,236,180,.95)';g.beginPath();g.ellipse(50,-116,5.5,5.5*ey,0,0,7);g.ellipse(86,-118,5.5,5.5*ey,0,0,7);g.fill();
 if(o.rim){g.strokeStyle=o.rim;g.lineWidth=4/s;g.beginPath();g.ellipse(0,-45,80,48,-.15,Math.PI*1.1,Math.PI*1.85);g.stroke();g.beginPath();g.arc(82,-114,18,Math.PI*1.1,Math.PI*1.9);g.stroke();}
 g.restore();}
function qozon(x,y,s,h,t,inner){g.save();g.translate(x,y);g.scale(s,s);
 const og=g.createRadialGradient(0,-60,10,0,-60,520);og.addColorStop(0,'rgba(255,140,40,'+(.22+.38*h)+')');og.addColorStop(1,'rgba(255,100,30,0)');g.fillStyle=og;g.fillRect(-600,-600,1200,800);
 for(let i=0;i<9;i++){const fx=-150+i*37,fh=(50+150*h)*(.7+.3*Math.sin(t*12+i*1.7));const fg=g.createLinearGradient(0,-fh,0,0);fg.addColorStop(0,'rgba(255,220,120,0)');fg.addColorStop(.4,'rgba(255,160,40,.95)');fg.addColorStop(1,'rgba(255,80,20,1)');g.fillStyle=fg;g.beginPath();g.moveTo(fx-22,0);g.quadraticCurveTo(fx-10,-fh*.5,fx+4*Math.sin(t*9+i),-fh);g.quadraticCurveTo(fx+10,-fh*.5,fx+22,0);g.fill();}
 g.fillStyle='#0b0908';for(const sx of [-175,0,175]){g.beginPath();g.ellipse(sx,-8,58,32,0,0,7);g.fill();}
 const top=-340;g.fillStyle='#100c0b';g.beginPath();g.ellipse(0,top,232,48,0,0,7);g.fill();
 const hh=Math.min(1,h);const wr=Math.round(50+200*hh),wg=Math.round(110-40*hh),wb=Math.round(160-130*hh);
 g.fillStyle='rgb('+wr+','+wg+','+wb+')';g.beginPath();g.ellipse(0,top+6,208,38,0,0,7);g.fill();
 g.fillStyle='rgba(255,230,200,.8)';for(let i=0;i<Math.floor(h*30);i++){const px=((i*97)%340)-170,py=top+6+(((i*53)%46)-23)*.7,ph=(t*(1.5+h*2)+i*.37)%1;g.globalAlpha=1-ph;g.beginPath();g.arc(px,py,3+7*ph,0,7);g.fill();}g.globalAlpha=1;
 if(inner)inner(top);
 g.fillStyle='#17110f';g.beginPath();g.moveTo(-232,top);g.bezierCurveTo(-255,top+250,-150,-42,0,-42);g.bezierCurveTo(150,-42,255,top+250,232,top);g.ellipse(0,top,232,48,0,0,Math.PI,false);g.fill();
 g.strokeStyle='rgba(255,170,90,'+(.35+.4*h)+')';g.lineWidth=5;g.beginPath();g.ellipse(0,top,232,48,0,0,Math.PI);g.stroke();
 g.beginPath();g.moveTo(-238,top+60);g.bezierCurveTo(-240,top+200,-170,-60,-60,-46);g.stroke();
 for(let k=0;k<7;k++){const sx=-150+k*50,a=(.015+.4*h*h)*(.6+.4*Math.sin(t+k));g.strokeStyle='rgba(235,235,245,'+a+')';g.lineWidth=16+10*h;g.beginPath();const ro=(t*60+k*40)%120;for(let j=0;j<8;j++){const yy=top-20-j*60-ro,xx=sx+22*Math.sin(j*.9+t*1.5+k);j?g.lineTo(xx,yy):g.moveTo(xx,yy);}g.stroke();}
 g.restore();}
SAHNA.q_sakra=(t,d,p)=>{sky('#04060f','#0e1530','#05060b',[820,380],t);ground(1300,'#04050a','rgba(140,160,220,.3)');
 qozon(540,1310,1.25,1,t);const k=(t%1.6)/1.6,jx=540+k*380,jy=1310-1.25*340-30-Math.sin(k*Math.PI)*420+k*260;frog(jx,jy,1.0,{jump:1,rot:-.5+k*.6,rim:'rgba(255,190,120,.8)'});};
SAHNA.q_iliq=(t,d,p)=>{sky('#03050d','#0b1530','#04050a',[260,420],t);ground(1300,'#04050a','rgba(140,160,220,.3)');
 const h=.12+.18*p;qozon(540,1310,1.25,h,t,(top)=>{frog(-20,top+40,1.0,{rim:'rgba(170,200,255,.6)'});});};
SAHNA.q_issiq=(t,d,p)=>{sky('#0a0406','#2a0c0a','#060303',null,t);ground(1300,'#050303','rgba(255,140,90,.35)');
 const h=.55+.4*p;qozon(540,1310,1.25,h,t,(top)=>{frog(-20,top+52,1.0,{tired:1,rim:'rgba(255,170,110,.7)'});});};
// TULKI
function tulki(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const c=o.col||'#2a1626';g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';const ph=o.ph||0;
 if(o.jump){g.translate(0,-o.jump*300);g.rotate(-.6*o.jump);}
 if(o.sit){g.translate(0,-20);g.rotate(-.55);}
 g.beginPath();g.moveTo(-70,-82);g.bezierCurveTo(-150,-95,-205,-40,-236,-68+10*Math.sin(ph));g.bezierCurveTo(-195,-5,-125,-28,-62,-55);g.fill();
 g.beginPath();g.ellipse(0,-76,92,38,0,0,7);g.fill();
 g.lineWidth=15;const lg=(x0,a)=>{g.beginPath();g.moveTo(x0,-58);g.lineTo(x0+62*Math.sin(a),-58+62*Math.cos(a));g.stroke();};
 if(o.jump){lg(-62,1.2);lg(-44,1.0);lg(58,-1.0);lg(72,-.75);}else if(o.sit){lg(-60,.2);lg(-40,.4);lg(60,-.9);lg(72,-.7);}else{const a=o.walk?.4*Math.sin(ph):0;lg(-62,a);lg(-46,-a);lg(56,-a);lg(72,a);}
 g.save();g.translate(84,-104);g.rotate(o.nose||0);g.fillStyle=c;g.beginPath();g.arc(0,0,31,0,7);g.fill();
 g.beginPath();g.moveTo(8,-20);g.lineTo(74,8);g.lineTo(12,24);g.fill();
 g.beginPath();g.moveTo(-22,-14);g.lineTo(-16,-66);g.lineTo(4,-24);g.fill();g.beginPath();g.moveTo(0,-22);g.lineTo(16,-68);g.lineTo(24,-16);g.fill();
 g.fillStyle='rgba(255,240,220,.9)';g.beginPath();g.arc(18,-6,4.5,0,7);g.fill();g.restore();
 g.fillStyle='rgba(255,246,236,.92)';g.beginPath();g.ellipse(-230,-64+10*Math.sin(ph),15,10,-.3,0,7);g.fill();
 g.restore();}
function uzum(x,y,s,t,glow){g.save();g.translate(x,y);g.scale(s,s);
 g.strokeStyle='#3a2318';g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(700,-420);g.bezierCurveTo(350,-300,150,-200,0,-130);g.stroke();
 g.lineWidth=7;g.beginPath();g.moveTo(260,-250);g.bezierCurveTo(300,-180,250,-150,280,-110);g.stroke();
 g.fillStyle='#3d6b3f';for(const [lx,ly,r] of [[120,-190,48],[330,-300,56],[480,-350,50],[220,-235,40],[600,-410,46]]){g.beginPath();g.ellipse(lx,ly,r,r*.8,.6,0,7);g.fill();}
 if(glow){const gg=g.createRadialGradient(0,0,10,0,0,300);gg.addColorStop(0,'rgba(255,220,130,'+glow+')');gg.addColorStop(1,'rgba(255,220,130,0)');g.fillStyle=gg;g.fillRect(-300,-300,600,600);}
 g.strokeStyle='#3a2318';g.lineWidth=6;g.beginPath();g.moveTo(0,-130);g.lineTo(0,-75);g.stroke();
 const rows=[5,4,4,3,2,1];let yy=-70;for(let r=0;r<rows.length;r++){for(let i=0;i<rows[r];i++){const xx=(i-(rows[r]-1)/2)*30+Math.sin(t*1.2)*3;const gr=g.createRadialGradient(xx-6,yy-6,2,xx,yy,18);gr.addColorStop(0,'#c4b5fd');gr.addColorStop(.5,'#7c3aed');gr.addColorStop(1,'#3b0a6b');g.fillStyle=gr;g.beginPath();g.arc(xx,yy,17,0,7);g.fill();}yy+=26;}
 g.restore();}
function kun(top,mid,bot,sun){skyG([[0,top],[.55,mid],[1,bot]]);if(sun)sunG(sun[0],sun[1],sun[2],sun[3],sun[4]);}
SAHNA.t_uzum=(t,d,p)=>{kun('#f9c5a8','#fde3c8','#f6efe4',[260,520,70,'255,240,210',.5]);cloud(780,360,1.1,'rgba(255,255,255,.7)');cloud(200,240,.8,'rgba(255,255,255,.6)');
 hill(1150,'#e7b9a0',40,200,1);hill(1230,'#c98f80',30,150,2);hill(1300,'#3a2230',14,180,0);
 uzum(720,640,1.4,t,.25);tulki(330,1305,1.25,{nose:-.45,ph:t*2});};
SAHNA.t_sakra=(t,d,p)=>{kun('#f8b9a0','#fcd9bd','#f6efe4',[260,520,70,'255,240,210',.5]);cloud(800,330,1,'rgba(255,255,255,.7)');
 hill(1150,'#e7b9a0',40,200,1);hill(1230,'#c98f80',30,150,2);hill(1300,'#3a2230',14,180,0);
 uzum(720,640,1.4,t,.2);const k=(t%1.3)/1.3,j=Math.sin(Math.PI*E(k*1.25));tulki(440,1305,1.25,{jump:j,nose:-.5,ph:t*3});};
SAHNA.t_ket=(t,d,p)=>{kun('#f4a98f','#f9cfb4','#f3e6da',[230,640,70,'255,230,200',.45]);cloud(780,300,1,'rgba(255,255,255,.6)');
 hill(1150,'#e0a995',40,200,1);hill(1230,'#bf8378',30,150,2);hill(1300,'#3a2230',14,180,0);
 uzum(720,640,1.4,t,.12);tulki(560-260*p,1305,1.2,{flip:1,walk:1,ph:t*6,nose:-.35});};
SAHNA.t_shom=(t,d,p)=>{kun('#2b2147','#a0567a','#f2a07b',[540,1180,95,'255,200,150',.55]);
 hill(1180,'#6a3b5a',30,200,1);hill(1260,'#3b2140',20,150,2);hill(1300,'#1a0f1e',12,180,0);
 uzum(740,600,1.4,t,.45);tulki(330,1305,1.2,{nose:-.4,col:'#140a14'});};
// KAPALAK
function shox(y,t){g.strokeStyle='#3a2a22';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(-100,y);g.quadraticCurveTo(500,y-50,1180,y+30);g.stroke();
 g.fillStyle='#5b8a5e';for(const [lx,ly] of [[160,y-30],[820,y-12],[960,y+2],[320,y-48]]){g.beginPath();g.ellipse(lx,ly-20,60,26,-.5,0,7);g.fill();}}
function pilla(x,y,s,crack,t){g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle='#efe6cf';g.lineWidth=3;g.beginPath();g.moveTo(0,0);g.lineTo(0,40);g.stroke();
 g.rotate(Math.sin(t*1.3)*.04+(crack?Math.sin(t*9)*.03*crack:0));
 const gr=g.createLinearGradient(-55,0,55,0);gr.addColorStop(0,'#b9a37a');gr.addColorStop(.5,'#f4e9cc');gr.addColorStop(1,'#9b8761');g.fillStyle=gr;g.beginPath();g.ellipse(0,155,55,118,0,0,7);g.fill();
 g.strokeStyle='rgba(120,100,70,.35)';g.lineWidth=2;for(let i=1;i<7;i++){g.beginPath();g.ellipse(0,40+i*32,52*Math.sin(Math.PI*i/7.5)+4,10,0,0,Math.PI);g.stroke();}
 if(crack>0){g.strokeStyle='#4a3a28';g.lineWidth=5;g.beginPath();g.moveTo(-14,262);g.lineTo(6,232);g.lineTo(-10,205);g.lineTo(8,182);g.stroke();
  g.fillStyle='#f59e0b';g.beginPath();g.moveTo(4,240);g.lineTo(34+8*Math.sin(t*10),222);g.lineTo(12,212);g.fill();}
 g.restore();}
function kapalak(x,y,s,f,o={}){g.save();g.translate(x,y);g.scale(s,s);g.rotate(o.rot||0);const fx=Math.max(.12,Math.abs(Math.cos(f)));
 for(const sd of [-1,1]){g.save();g.scale(sd*fx,1);
  if(o.small){g.fillStyle='#7d6555';g.beginPath();g.moveTo(6,-12);g.lineTo(38,-34);g.lineTo(30,-16);g.lineTo(46,-6);g.lineTo(28,6);g.lineTo(36,22);g.lineTo(6,12);g.fill();}
  else{const gr=g.createLinearGradient(0,-120,0,110);gr.addColorStop(0,o.c1||'#f59e0b');gr.addColorStop(1,o.c2||'#ec4899');g.fillStyle=gr;
   g.beginPath();g.ellipse(72,-55,82,62,-.5,0,7);g.fill();g.beginPath();g.ellipse(56,46,54,48,.5,0,7);g.fill();
   g.strokeStyle='rgba(50,20,35,.7)';g.lineWidth=5;g.beginPath();g.ellipse(72,-55,82,62,-.5,0,7);g.stroke();g.beginPath();g.ellipse(56,46,54,48,.5,0,7);g.stroke();
   g.fillStyle='rgba(255,255,255,.6)';g.beginPath();g.arc(98,-74,13,0,7);g.arc(64,52,9,0,7);g.fill();}
  g.restore();}
 g.fillStyle='#1d1018';g.beginPath();g.ellipse(0,0,o.small?16:10,o.small?44:62,0,0,7);g.fill();
 g.strokeStyle='#1d1018';g.lineWidth=4;g.beginPath();g.moveTo(-4,-58);g.quadraticCurveTo(-20,-100,-34,-108);g.moveTo(4,-58);g.quadraticCurveTo(20,-100,34,-108);g.stroke();
 g.restore();}
function bahor(sat){kun(sat?'#bfdcf5':'#c9c7d6',sat?'#f8d9e6':'#dcd6dc',sat?'#fdf1df':'#e9e4df',sat?[820,420,75,'255,244,214',.55]:null);}
SAHNA.k_pilla=(t,d,p)=>{bahor(1);cloud(250,330,1,'rgba(255,255,255,.75)');hill(1250,'#a7c4a0',30,200,1);hill(1310,'#2c3b2e',14,170,0);shox(640,t);pilla(560,640,1.6,.3+p,t);};
SAHNA.k_qaychi=(t,d,p)=>{bahor(1);cloud(250,330,1,'rgba(255,255,255,.75)');hill(1250,'#a7c4a0',30,200,1);hill(1310,'#2c3b2e',14,170,0);shox(640,t);pilla(560,640,1.6,1,t);
 const ax=1180-430*ease(E(p*1.6)),op=.5+.5*Math.sin(t*6);g.save();g.translate(ax,980);g.strokeStyle='#241a26';g.lineWidth=70;g.lineCap='round';g.beginPath();g.moveTo(0,0);g.lineTo(500,260);g.stroke();
 g.fillStyle='#241a26';g.beginPath();g.ellipse(-20,-10,62,46,.4,0,7);g.fill();
 g.strokeStyle='#d7dde6';g.lineWidth=12;g.beginPath();g.moveTo(-60,-20);g.lineTo(-200,-60-40*op);g.moveTo(-60,-20);g.lineTo(-205,-40+30*op);g.stroke();g.restore();};
SAHNA.k_yiqil=(t,d,p)=>{bahor(0);hill(1250,'#9aa09a',24,200,1);hill(1310,'#2d302d',12,170,0);
 g.fillStyle='rgba(185,163,122,.8)';g.beginPath();g.ellipse(720,1300,70,26,.2,0,7);g.fill();
 kapalak(540,1230,2.6,Math.sin(t*2)*.5+.9,{small:1,rot:.15});};
SAHNA.k_uch=(t,d,p)=>{kun('#7dd3fc','#fbcfe8','#fff1d6',[540,1150-150*p,90,'255,236,190',.6]);cloud(220,380,1.1,'rgba(255,255,255,.8)');cloud(860,520,.9,'rgba(255,255,255,.7)');
 hill(1200,'#b6d7a8',36,200,1);hill(1260,'#7fae7a',26,150,2);hill(1320,'#22352a',12,170,0);
 for(let i=0;i<14;i++){const fx=60+i*75,fy=1300+12*Math.sin(i);g.fillStyle=['#f472b6','#facc15','#fb923c','#c084fc'][i%4];g.beginPath();g.arc(fx,fy-40,12,0,7);g.fill();g.strokeStyle='#22352a';g.lineWidth=5;g.beginPath();g.moveTo(fx,fy-28);g.lineTo(fx,fy);g.stroke();}
 kapalak(540+120*Math.sin(t*.8),900-240*ease(p)+30*Math.sin(t*2),1.5,t*9,{rot:.1*Math.sin(t)});
 kapalak(230+40*Math.sin(t),620+20*Math.sin(t*2.3),.55,t*11+1,{c1:'#a78bfa',c2:'#f472b6'});kapalak(850,700+20*Math.sin(t*1.7),.45,t*10+2,{c1:'#fde047',c2:'#fb923c'});};
// BAMBUK
function bambuk(x,y,h,w,t){g.save();g.translate(x,y);g.rotate(Math.sin(t*1.1+x*.01)*.012*Math.min(1,h/400));
 g.fillStyle='#2e5a3a';g.fillRect(-w/2,-h,w,h);g.fillStyle='rgba(255,255,255,.14)';g.fillRect(-w/2+3,-h,w*.28,h);
 g.strokeStyle='#1c3b25';g.lineWidth=5;for(let yy=80;yy<h;yy+=80){g.beginPath();g.moveTo(-w/2-3,-yy);g.lineTo(w/2+3,-yy);g.stroke();}
 g.fillStyle='#3f7d4b';for(let yy=240;yy<h;yy+=160){const sd=(yy/160)%2?1:-1;g.save();g.translate(0,-yy);g.rotate(sd*-.6);g.beginPath();g.ellipse(sd*48,0,52,11,0,0,7);g.fill();g.beginPath();g.ellipse(sd*40,16,40,9,sd*.35,0,7);g.fill();g.restore();}
 g.restore();}
function tuproq(y){const gr=g.createLinearGradient(0,y,0,1920);gr.addColorStop(0,'#3b2a20');gr.addColorStop(1,'#140d09');g.fillStyle=gr;g.fillRect(-200,y,1480,1920);}
function tong(){kun('#a5c8e4','#f6d1c1','#fbe9d6',[780,640,70,'255,236,200',.5]);}
SAHNA.b_yer=(t,d,p)=>{tong();cloud(260,360,1,'rgba(255,255,255,.7)');hill(1200,'#c8b8a8',30,220,1);hill(1310,'#4a3326',10,170,0);
 g.fillStyle='#5a3d2c';g.beginPath();g.ellipse(640,1318,170,26,0,0,7);g.fill();man(380,1315,1.2,{pose:'water'});
 g.fillStyle='rgba(120,180,255,.85)';for(let i=0;i<10;i++){const k=(t*1.5+i/10)%1;g.beginPath();g.arc(560+70*k,1060+250*k*k,5,0,7);g.fill();}};
SAHNA.b_kulgi=(t,d,p)=>{tong();hill(1200,'#c8b8a8',30,220,1);hill(1310,'#4a3326',10,170,0);g.fillStyle='#5a3d2c';g.beginPath();g.ellipse(470,1318,150,24,0,0,7);g.fill();
 man(260,1315,1.1,{pose:'water'});man(780,1315,1.05,{pose:'point',flip:1,head:.15*Math.sin(t*8),col:'#2b2230'});man(920,1315,1.0,{pose:'stand',flip:1,lean:-.08+.06*Math.sin(t*9),col:'#2b2230'});};
SAHNA.b_fasl=(t,d,p)=>{const w=Math.floor(t/1.6)%2;if(w){kun('#cdd6e0','#e7ecf1','#f4f6f8',null);}else{kun('#8a99a8','#b3bec8','#d4dade',null);}
 hill(1200,w?'#e8edf2':'#97a3ad',30,220,1);hill(1310,w?'#f2f5f8':'#3a3530',10,170,0);man(420,1315,1.2,{pose:'water',col:'#1d1d26'});
 for(let i=0;i<70;i++){const x0=(i*157)%1080,sp=w?60:900;const yy=((i*271)+t*sp)%1920;g.fillStyle=g.strokeStyle=w?'rgba(255,255,255,.9)':'rgba(220,230,255,.55)';
  if(w){g.beginPath();g.arc(x0+10*Math.sin(t+i),yy,4+i%4,0,7);g.fill();}else{g.lineWidth=2;g.beginPath();g.moveTo(x0,yy);g.lineTo(x0-8,yy+40);g.stroke();}}};
SAHNA.b_osdi=(t,d,p)=>{tong();cloud(240,330,1,'rgba(255,255,255,.7)');hill(1200,'#c8b8a8',30,220,1);hill(1310,'#2f4a33',10,170,0);
 const gp=ease(E(p*1.15));for(const [bx,mul,w] of [[560,1,30],[640,.85,26],[490,.7,24],[720,.6,22],[610,.5,20]])bambuk(bx,1320,40+1500*gp*mul,w,t);
 man(300,1315,1.0,{pose:'stand',head:-.5*gp});};
function ildizlar(){if(window.ROOTS)return;window.ROOTS=[];let sd=11;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 function br(x,y,a,len,dep,t0){const x2=x+Math.cos(a)*len,y2=y+Math.sin(a)*len;ROOTS.push([x,y,x2,y2,dep,t0]);if(dep<5){const n=dep<2?3:2;for(let i=0;i<n;i++)br(x2,y2,a+(r()-.5)*1.2,len*(.68+r()*.2),dep+1,t0+.15);}}
 for(const sx of [200,370,540,710,880])br(sx,1060,Math.PI/2+(r()-.5)*.9,115,0,0);}
function ildiz(pr,y0){ildizlar();g.lineCap='round';for(const pass of [0,1])for(const [x1,y1,x2,y2,dd,t0] of ROOTS){const q=E((pr-t0)/.15);if(q<=0)continue;
 g.strokeStyle=pass?'rgba(255,226,150,.95)':'rgba(255,190,80,.22)';g.lineWidth=(pass?1:3.2)*Math.max(2,11-dd*1.8);g.beginPath();g.moveTo(x1,y1+y0);g.lineTo(x1+(x2-x1)*q,y1+y0+(y2-y1)*q);g.stroke();}}
SAHNA.b_ildiz=(t,d,p)=>{tong();hill(1000,'#c8b8a8',20,220,1);tuproq(1060);ildiz(.15+.9*p,0);g.fillStyle='#2f4a33';g.fillRect(-200,1040,1480,22);
 g.fillStyle='#3f7d4b';g.beginPath();g.ellipse(540,1036,16,8,0,0,7);g.fill();};
SAHNA.b_odam=(t,d,p)=>{sky('#03050d','#0b1530','#04050a',[820,360],t);tuproq(1060);ildiz(.4+.6*p,0);g.fillStyle='#0d1410';g.fillRect(-200,1040,1480,22);
 man(540,1045,1.1,{pose:'stand',head:-.15,rim:'rgba(255,214,140,.7)'});};
// DENGIZ YULDUZI
function yulduz(x,y,s,rot,col){g.save();g.translate(x,y);g.rotate(rot);g.scale(s,s);g.fillStyle=col;g.strokeStyle=col;g.lineJoin='round';g.lineWidth=12;g.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?16:42;i?g.lineTo(Math.cos(a)*r,Math.sin(a)*r):g.moveTo(Math.cos(a)*r,Math.sin(a)*r);}g.closePath();g.stroke();g.fill();g.restore();}
function qirgoq(t,pal,sunY){kun(pal[0],pal[1],pal[2],[540,sunY,85,pal[3],.6]);
 const sg=g.createLinearGradient(0,1000,0,1160);sg.addColorStop(0,pal[4]);sg.addColorStop(1,pal[5]);g.fillStyle=sg;g.fillRect(-200,1000,1480,170);
 g.strokeStyle='rgba(255,240,220,.55)';g.lineWidth=4;for(let i=0;i<9;i++){const yy=1015+i*16,xo=Math.sin(t*1.2+i)*40;g.beginPath();g.moveTo(540-200+xo-i*20,yy);g.lineTo(540+200+xo+i*20,yy);g.stroke();}
 const fy=1165+6*Math.sin(t*1.4);g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.moveTo(-200,fy);for(let x=-200;x<=1280;x+=40)g.lineTo(x,fy+8*Math.sin(x/60+t*2));g.lineTo(1280,fy+30);g.lineTo(-200,fy+30);g.fill();
 const sd=g.createLinearGradient(0,1180,0,1920);sd.addColorStop(0,pal[6]);sd.addColorStop(1,pal[7]);g.fillStyle=sd;g.fillRect(-200,1185,1480,800);}
const PAL1=['#9ec5e8','#f9c9b6','#fde4c8','255,236,200','#7fb2d6','#a9cde3','#efcfa6','#c89a72'];
const PAL2=['#4c3a73','#e98a8a','#f9c98f','255,214,160','#8a6aa0','#d79a9a','#e7b98e','#8f6248'];
function yulduzlar(n,t){let sd=5;const r=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};for(let i=0;i<n;i++){const yy=1215+Math.pow(r(),1.3)*640,ss=.35+(yy-1200)/640*.6;const xx=r()*1080;yulduz(xx,yy,ss,r()*6,['#e2735a','#d9603f','#ef8f6a'][i%3]);}}
SAHNA.d_qirgoq=(t,d,p)=>{qirgoq(t,PAL1,960);yulduzlar(38,t);birds(t,4,'rgba(60,60,80,.6)',420);};
SAHNA.d_bola=(t,d,p)=>{qirgoq(t,PAL1,940);yulduzlar(32,t);const k=(t%2)/2,ph=k<.5?'bend':'throw';man(470,1330,.95,{pose:ph,col:'#1a1626'});
 if(k>=.5){const q=(k-.5)*2;yulduz(560+380*q,1050-260*Math.sin(Math.PI*q)+60*q,.6,t*6,'#e2735a');}};
SAHNA.d_chol=(t,d,p)=>{qirgoq(t,PAL1,920);yulduzlar(32,t);man(330,1330,.92,{pose:'bend',col:'#1a1626'});man(900-120*ease(E(p*1.4)),1335,1.15,{pose:'cane',flip:1,ph:p<.7?t*5:0,col:'#241c2c'});};
SAHNA.d_ot=(t,d,p)=>{qirgoq(t,PAL2,1040);const q=E((p-.45)/.45);if(q<=0){man(470,1500,1.6,{pose:'reach',col:'#120c18'});yulduz(470+60,1500-410*1.6+40,1.1,Math.sin(t)*.2,'#ef7d5a');}
 else{man(470,1500,1.6,{pose:'throw',col:'#120c18'});const sx=600+300*q,sy=880-280*Math.sin(Math.PI*q)+260*q;if(q<1)yulduz(sx,sy,1.1-.6*q,t*7,'#ef7d5a');}
 if(q>.95){const r=(p-.9)*900;g.strokeStyle='rgba(255,255,255,'+Math.max(0,.8-r/300)+')';g.lineWidth=5;g.beginPath();g.ellipse(900,1140,20+r*.5,6+r*.12,0,0,7);g.stroke();}};
SAHNA.d_tong=(t,d,p)=>{qirgoq(t,PAL2,1020-120*p);for(let i=0;i<8;i++){const xx=150+i*110,yy=1060+((i*37)%70);g.globalAlpha=.35+.25*Math.sin(t*2+i);g.fillStyle='rgba(255,220,170,1)';g.beginPath();g.arc(xx,yy,22,0,7);g.fill();g.globalAlpha=1;}
 man(440,1360,1.0,{pose:'stand',col:'#120c18'});man(620,1360,.75,{pose:'stand',flip:1,col:'#120c18'});};
// ZAMONAVIY HAYOT
function xona(t){sky('#020308','#070b1a','#020308',null,t);g.fillStyle='#08101f';g.fillRect(130,260,300,440);g.strokeStyle='#121a2c';g.lineWidth=14;g.strokeRect(130,260,300,440);
 for(const s of stars.slice(0,22)){g.fillStyle='rgba(255,255,255,.4)';g.beginPath();g.arc(140+s[0]%280,270+s[1]%420,s[2]*.7,0,7);g.fill();}
 g.fillStyle='#07060a';g.fillRect(-200,1300,1480,800);}
SAHNA.m_kalendar=(t,d,p)=>{xona(t);const lg=g.createRadialGradient(420,1150,10,420,1150,420);lg.addColorStop(0,'rgba(110,150,255,.35)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,700,1080,800);
 g.fillStyle='#0c0a10';g.fillRect(150,1180,560,26);g.fillRect(180,1206,20,100);g.fillRect(660,1206,20,100);
 man(330,1305,1.05,{pose:'phone',sit:1,rim:'rgba(140,170,255,.7)'});
 const cx=760,cy=560,fl=(t*1.4)%1;g.fillStyle='#e9e4da';g.fillRect(cx-150,cy-120,300,300);g.fillStyle=AC;g.fillRect(cx-150,cy-120,300,70);
 g.fillStyle='#1a1a22';g.font='900 64px M';g.textAlign='center';g.textBaseline='middle';g.fillText('ERTAGA',cx,cy+70);
 g.save();g.translate(cx,cy-50);g.rotate(fl*1.6);g.globalAlpha=1-fl;g.fillStyle='#f4f0e8';g.fillRect(-150+fl*80,0+fl*300,300,230);g.fillStyle='#1a1a22';g.fillText('ERTAGA',fl*80,120+fl*300);g.restore();g.globalAlpha=1;};
SAHNA.m_tong=(t,d,p)=>{kun('#6d8fd0','#f7b38f','#fde4c4',[540,1240-160*ease(p),95,'255,230,180',.65]);cloud(230,420,1,'rgba(255,255,255,.55)');birds(t,5,'rgba(40,30,60,.6)',560);
 hill(1250,'#9b7a8f',30,220,1);hill(1310,'#1e1726',14,170,0);const j=Math.max(0,Math.sin(t*2.6))*.5*ease(E(p*2));man(540,1300-140*j,1.2,{pose:j>.05?'jump':'stand'});};
SAHNA.m_kitob=(t,d,p)=>{xona(t);const lg=g.createRadialGradient(640,1130,10,640,1130,520);lg.addColorStop(0,'rgba(255,214,150,.42)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(0,600,1080,1000);
 g.fillStyle='#0c0a08';g.fillRect(230,1170,640,26);g.fillRect(260,1196,20,110);g.fillRect(820,1196,20,110);
 g.strokeStyle='#0c0a08';g.lineWidth=10;g.beginPath();g.moveTo(800,1170);g.lineTo(760,980);g.lineTo(680,940);g.stroke();g.fillStyle='#0c0a08';g.beginPath();g.moveTo(640,920);g.lineTo(720,920);g.lineTo(700,960);g.lineTo(660,960);g.fill();
 g.fillStyle='rgba(255,214,150,.18)';g.beginPath();g.moveTo(660,960);g.lineTo(700,960);g.lineTo(820,1170);g.lineTo(520,1170);g.fill();
 for(let i=0;i<5;i++){g.fillStyle=['#3b2b4a','#4a2b2b','#2b3b4a','#3b3b2b','#2b4a3b'][i];g.fillRect(560+((i*13)%30),1170-30*(i+1),170,28);}
 man(360,1305,1.1,{pose:'read',rim:'rgba(255,200,140,.6)'});};
SAHNA.m_yolgiz=(t,d,p)=>{sky('#03050d','#0b1530','#04050a',[860,330],t);fog(1200,.14);g.fillStyle='#05060b';g.fillRect(-200,1300,1480,700);
 g.strokeStyle='#0a0c14';g.lineWidth=16;g.beginPath();g.moveTo(820,1300);g.lineTo(820,760);g.quadraticCurveTo(820,720,760,720);g.stroke();
 const lg=g.createRadialGradient(760,760,10,760,760,560);lg.addColorStop(0,'rgba(255,214,150,.4)');lg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=lg;g.fillRect(200,300,1000,1100);
 g.fillStyle='#ffe2b0';g.beginPath();g.arc(760,738,14,0,7);g.fill();
 g.fillStyle='#0a0c14';g.fillRect(250,1180,440,20);g.fillRect(250,1120,440,14);g.fillRect(270,1200,16,100);g.fillRect(654,1200,16,100);
 man(400,1300,1.05,{pose:'phone',sit:1,rim:'rgba(255,214,150,.6)'});
 const b=ease(E((p-.3)*3));if(b>0){g.save();g.translate(470,830);g.scale(b,b);g.fillStyle='rgba(255,255,255,.95)';g.beginPath();g.roundRect(-90,-60,180,110,30);g.fill();g.beginPath();g.moveTo(-30,48);g.lineTo(-50,85);g.lineTo(0,48);g.fill();
  g.fillStyle=AC;g.font='70px "Noto Color Emoji"';g.textAlign='center';g.textBaseline='middle';g.fillText('❤️',0,-4);g.restore();}};
SAHNA.m_zina=(t,d,p)=>{sky('#05040c','#1a1235','#05040c',null,t);const lg=g.createRadialGradient(780,380,10,780,380,500);lg.addColorStop(0,'rgba(255,224,160,.75)');lg.addColorStop(1,'rgba(255,224,160,0)');g.fillStyle=lg;g.fillRect(200,0,1100,1000);
 g.fillStyle='#0b0a12';for(let i=0;i<14;i++){g.fillRect(200+i*42,1300-i*66,1100,66);}
 g.strokeStyle='rgba(255,224,160,.35)';g.lineWidth=3;for(let i=0;i<14;i++){g.beginPath();g.moveTo(200+i*42,1300-i*66);g.lineTo(1080,1300-i*66);g.stroke();}
 g.fillStyle='#0b0a12';g.fillRect(-200,1300,1480,700);man(150,1300,.95,{pose:'stand',head:-.35,rim:'rgba(255,224,160,.6)'});};
