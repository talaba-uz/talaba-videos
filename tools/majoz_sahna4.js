// 2026-12-27: AURA uslubi — KINTSUGI (oltin bilan tuzatilgan kosa) + oxirida ISM sahnasi.
// ki_hook ki_sinish ki_oltin ki_usta ki_odam ki_ism
const KI_CR=[[[0,-40],[-30,-10],[-18,30],[-50,70],[-40,120]],[[-30,-10],[-90,-5],[-130,20]],[[-18,30],[40,50],[70,95],[60,140]],[[40,50],[110,30],[150,45]],[[0,-40],[30,-70]]];
function kiBg(t,warm){sky('#030208',warm?'#1a1206':'#0b0f22','#020104',null,t);fog(1250,.10);}
function kiGlow(x,y,r,a){nur(x,y,r,'255,190,80',a);}
// kosa: (x,y) = tagi markazi; o.gold = oltin chiziq ulushi (0..1), o.split = bo'laklar orasidagi masofa (0..1)
function kosa(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s,s);const sp=o.split||0,gold=o.gold==null?0:o.gold;
 const body=()=>{g.beginPath();g.moveTo(-230,-260);g.bezierCurveTo(-225,-80,-120,0,-60,0);g.lineTo(60,0);g.bezierCurveTo(120,0,225,-80,230,-260);g.closePath();};
 if(sp>0){ // 3 bo'lak — chap, o'ng, past
  const pcs=[[-1,-.4,-.5],[1,-.3,.45],[0,1,.15]];
  for(const [dx,dy,rot] of pcs){g.save();g.translate(dx*140*sp,dy*90*sp+60*sp);g.rotate(rot*sp);
   g.beginPath();if(dx<0){g.rect(-260,-300,250,320);}else if(dx>0){g.rect(10,-300,250,320);}else{g.rect(-60,-120,130,140);}g.clip();
   body();const gr=g.createLinearGradient(-230,0,230,0);gr.addColorStop(0,'#1b1c26');gr.addColorStop(.5,'#3a3d52');gr.addColorStop(1,'#14151d');g.fillStyle=gr;g.fill();
   g.strokeStyle='rgba(170,190,255,.5)';g.lineWidth=4;g.stroke();g.restore();}
  g.restore();return;}
 body();const gr=g.createLinearGradient(-230,0,230,0);gr.addColorStop(0,'#1b1c26');gr.addColorStop(.5,'#3a3d52');gr.addColorStop(1,'#14151d');g.fillStyle=gr;g.fill();
 g.strokeStyle=o.rim||'rgba(170,190,255,.45)';g.lineWidth=4;g.stroke();
 g.fillStyle='#07070c';g.beginPath();g.ellipse(0,-260,230,42,0,0,7);g.fill();g.strokeStyle=o.rim||'rgba(200,210,255,.5)';g.lineWidth=5;g.stroke();
 g.fillStyle='#101018';g.beginPath();g.ellipse(0,4,70,14,0,0,7);g.fill();
 if(gold>0){g.save();body();g.clip();g.translate(0,-140);g.lineCap='round';g.lineJoin='round';
  let tot=0;const segs=[];for(const c of KI_CR)for(let i=1;i<c.length;i++){const L=Math.hypot(c[i][0]-c[i-1][0],c[i][1]-c[i-1][1]);segs.push([c[i-1],c[i],L]);tot+=L;}
  let rem=gold*tot;g.shadowColor='#ffb020';g.shadowBlur=30;g.strokeStyle='#ffd166';g.lineWidth=9;
  for(const [a,b,L] of segs){if(rem<=0)break;const f=Math.min(1,rem/L);rem-=L;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f);g.stroke();}
  g.shadowBlur=0;g.restore();}
 g.restore();}
function stolK(y){g.fillStyle='#0b0805';g.fillRect(-200,y,1480,800);g.strokeStyle='rgba(255,190,110,.35)';g.lineWidth=3;g.beginPath();g.moveTo(-200,y);g.lineTo(1280,y);g.stroke();}
SAHNA.ki_hook=(t,d,p)=>{kiBg(t,1);kiGlow(540,1000,700,.28+.06*Math.sin(t*2));stolK(1180);kosa(540,1180,1.45,{gold:1,rim:'rgba(255,200,120,.6)'});};
SAHNA.ki_sinish=(t,d,p)=>{kiBg(t,0);stolK(1180);const fall=E((p-.05)/.35);
 if(p<.42){kosa(540,1180-520*(1-ease(fall))+0,1.3,{});}
 else{const s=ease(E((p-.42)/.25));kosa(540,1180,1.3,{split:.15+.85*s});
  if(p<.5){g.fillStyle='rgba(255,255,255,'+(.35*(1-(p-.42)/.08))+')';g.fillRect(0,0,1080,1920);}}};
SAHNA.ki_oltin=(t,d,p)=>{kiBg(t,1);kiGlow(540,1000,650,.12+.25*p);stolK(1180);
 const j=ease(E(p/.4));if(j<1)kosa(540,1180,1.3,{split:1-j});else kosa(540,1180,1.3,{gold:E((p-.4)/.55),rim:'rgba(255,200,120,.55)'});};
SAHNA.ki_usta=(t,d,p)=>{kiBg(t,1);kiGlow(600,900,600,.3);stolK(1250);
 man(330,1250,1.35,{pose:'stand',head:.25,lean:.2,rim:'rgba(255,200,130,.75)'});kosa(640,1250,.95,{gold:1,rim:'rgba(255,200,120,.6)'});};
SAHNA.ki_odam=(t,d,p)=>{kiBg(t,0);fog(1200,.16);ground(1300,'#04050a','rgba(140,160,220,.3)');kiGlow(540,1000,560,.15+.2*p);
 man(540,1305,2.0,{pose:'stand',rim:'rgba(170,190,255,.6)'});
 g.save();g.translate(540,1305);g.scale(2,2);g.lineCap='round';g.shadowColor='#ffb020';g.shadowBlur=22;g.strokeStyle='#ffd166';g.lineWidth=3;
 const cr=[[[0,-290],[-10,-250],[8,-215],[-6,-180]],[[8,-215],[22,-200]],[[-10,-120],[-4,-80],[-14,-40]]];const gp=E((p-.1)/.6);
 for(const c of cr){g.beginPath();g.moveTo(c[0][0],c[0][1]);const n=Math.max(1,Math.ceil((c.length-1)*gp));for(let i=1;i<=n&&i<c.length;i++)g.lineTo(c[i][0],c[i][1]);if(gp>0)g.stroke();}
 g.restore();};
SAHNA.ki_ism=(t,d,p)=>{kiBg(t,1);kiGlow(540,820,700,.3+.05*Math.sin(t*2));
 const nm=(typeof ISM!='undefined'&&ISM)||'';const a=ease(E(p/.25));g.save();g.globalAlpha=a;g.textAlign='center';g.textBaseline='middle';
 let sz=190;g.font='900 '+sz+'px M';const w=g.measureText(nm).width;if(w>960){sz=sz*960/w;g.font='900 '+sz+'px M';}
 g.shadowColor='#ffb020';g.shadowBlur=50;g.fillStyle='#ffd166';g.fillText(nm,540,760);g.shadowBlur=0;
 g.strokeStyle='rgba(30,18,4,.9)';g.lineWidth=5;g.beginPath();g.moveTo(540-w/2*.7,700);g.lineTo(540-60,770);g.lineTo(540+40,735);g.lineTo(540+w/2*.6,810);g.stroke();
 g.strokeStyle='#ffd166';g.lineWidth=3;g.stroke();g.restore();
 kosa(540,1230,.75,{gold:1,rim:'rgba(255,200,120,.6)'});};
// AURA (2026-12-27 v2): qorong'i fon, markazda ulkan porlovchi "big" (raqam/so'z), ostida kichik "sub", pastda siluet.
SAHNA.au=(t,d,p)=>{const C=window.CUR||{};sky('#020205','#0a0a12','#020205',null,t);
 nur(540,820,650,'255,190,80',.16+.05*Math.sin(t*2.2));
 g.fillStyle='#030304';g.fillRect(-200,1330,1480,700);g.strokeStyle='rgba(255,200,120,.25)';g.lineWidth=2;g.beginPath();g.moveTo(-200,1330);g.lineTo(1280,1330);g.stroke();
 man(540,1330,1.25,{pose:'stand',rim:'rgba(255,200,130,.65)'});
 const big=C.big||'';if(big){const a=ease(E(t/.35));const sc=1.25-.25*a;g.save();g.globalAlpha=a;g.translate(540,640);g.scale(sc,sc);g.textAlign='center';g.textBaseline='middle';
  let sz=260;g.font='900 '+sz+'px M';const w=g.measureText(big).width;if(w>940){sz=sz*940/w;g.font='900 '+sz+'px M';}
  g.shadowColor='#ffb020';g.shadowBlur=60;g.fillStyle='#ffd166';g.fillText(big,0,0);g.shadowBlur=0;
  if(C.sub){g.font='800 46px M';g.fillStyle='rgba(255,255,255,.8)';g.fillText(C.sub,0,sz*.62+20);}g.restore();}};
