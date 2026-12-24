// Piezas propias del T01E05
// el Peñón visto desde el este, esquemático
const PEN=new Path2D('M-900 200L-560 190Q-470 150 -430 40Q-405 -90 -372 -236L-330 -262Q-250 -232 -190 -196L-120 -214Q-40 -176 20 -190L96 -168Q170 -130 250 -108Q330 -60 390 -6Q460 70 560 110L700 150L900 200Z');
function penon(x,y,s,c=INK,o={}){g.save();g.globalAlpha*=o.a??1;g.translate(x,y);g.scale(s,s);g.fillStyle=c;g.fill(PEN);g.clip(PEN);g.strokeStyle=o.l||'rgba(255,255,255,.13)';g.lineWidth=6;for(let i=0;i<9;i++){g.beginPath();for(let u=-520;u<700;u+=20)g.lineTo(u,-190+i*52+u*.12+noise(u/90,i+3)*16);g.stroke()}(o.cu||[]).forEach(([a,b,r])=>{g.fillStyle='#0b1130';g.beginPath();g.moveTo(a-r,b+r);g.quadraticCurveTo(a-r,b-r*1.5,a,b-r*1.6);g.quadraticCurveTo(a+r,b-r*1.5,a+r,b+r);g.fill()});g.restore()}
// fuego con resplandor
function fuego(x,y,s,k,t,o={}){if(k<=0)return;const f=1+Math.sin(t*9+x)*.04+Math.sin(t*14.3+x)*.03;g.save();g.globalAlpha*=cl(k);const r=s*(o.r||2.6),q=g.createRadialGradient(x,y,4,x,y,r);q.addColorStop(0,'rgba(255,190,110,.62)');q.addColorStop(1,'rgba(217,85,43,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r);g.save();g.translate(x,y+s*.4);g.scale(1,f*k);ic('flame',0,-s*.48,s,o.c||'#ff8f4a');ic('flame',0,-s*.28,s*.55,'#ffe0a0');g.restore();g.strokeStyle='#3a1a12';g.lineWidth=s*.09;g.lineCap='round';g.beginPath();g.moveTo(x-s*.42,y+s*.45);g.lineTo(x+s*.4,y+s*.34);g.moveTo(x-s*.38,y+s*.34);g.lineTo(x+s*.42,y+s*.46);g.stroke();g.restore()}
// brasa que late; k = cuánto brilla
function brasa(x,y,s,k,t){const l=k*(.8+.2*Math.sin(t*2.3));g.save();g.translate(x,y);const q=g.createRadialGradient(0,0,4,0,0,s*4);q.addColorStop(0,`rgba(255,130,60,${.55*l})`);q.addColorStop(1,'rgba(217,85,43,0)');g.fillStyle=q;g.fillRect(-s*4,-s*4,s*8,s*8);for(let i=0;i<9;i++){const a=rnd(i+2)*6.3,d=rnd(i+8)*s*.8;carbon(Math.cos(a)*d*1.5,Math.sin(a)*d*.5,s*.012*(.8+rnd(i)*.6),i,l*(.5+rnd(i+5)*.5))}g.restore()}
// trozo de carbón; v = rescoldo
const CB=[0,1,2].map(i=>poli(9,i+21,40,30));
function carbon(x,y,s,i=0,v=0,o={}){g.save();g.globalAlpha*=o.a??1;g.translate(x,y);g.rotate(rnd(i+4)*6);g.scale(s,s);if(o.glow){g.shadowColor='#ffb395';g.shadowBlur=o.glow}g.fillStyle=o.c||'#17131c';g.fill(CB[i%3]);g.shadowBlur=0;g.strokeStyle=o.st||'rgba(255,220,190,.4)';g.lineWidth=2.5;g.stroke(CB[i%3]);g.save();g.clip(CB[i%3]);g.strokeStyle=v>0?`rgba(255,120,50,${v})`:'rgba(255,255,255,.16)';g.lineWidth=v>0?7:3;for(let j=-2;j<3;j++){g.beginPath();g.moveTo(-50,j*15);g.lineTo(50,j*15+(rnd(i+j+9)-.5)*20);g.stroke()}g.restore();g.restore()}
// corte alargado de Gorham: entrada a la derecha, fondo a la izquierda (esquema)
const GOR=new Path2D('M2300 90L1720 96Q1560 130 1450 196Q1270 250 1130 226Q960 300 800 330Q560 330 400 420Q250 470 210 580Q200 660 260 716L700 742Q1100 770 1450 800L1700 830L2300 850Z'),FON=[440,690],ENT=[1500,770];
function gorham(t,o={}){const z=o.z||1;g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-(o.cx??960),-(o.cy??540));rect(RO,-600,-500,3200,2100);for(let i=0;i<14;i++){g.strokeStyle=i%2?'rgba(60,20,10,.28)':'rgba(255,215,180,.16)';g.lineWidth=7;g.beginPath();for(let x=-600;x<=2500;x+=30)g.lineTo(x,-220+i*112+noise(x/260,i+20)*34);g.stroke()}
g.save();g.clip(GOR);const q=g.createLinearGradient(200,0,1900,0);q.addColorStop(0,'#1b0f1a');q.addColorStop(.55,'#4a2430');q.addColorStop(.82,'#e79a72');q.addColorStop(1,'#ffd9b8');g.fillStyle=q;g.fillRect(-600,-500,3200,2100);g.fillStyle='#fff3e0';g.beginPath();g.arc(1800,330,64,0,7);g.fill();g.fillStyle='#2b4bb0';g.fillRect(1640,700,900,300);g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=4;for(let i=0;i<5;i++){const x=1680+((i*97+t*14)%420);g.beginPath();g.moveTo(x,720+i*22);g.quadraticCurveTo(x+30,712+i*22,x+60,720+i*22);g.stroke()}g.fillStyle='#8a4a2a';g.beginPath();g.moveTo(1400,800);g.lineTo(1660,770);g.lineTo(1790,880);g.lineTo(1300,880);g.fill();g.restore();
// suelo con capas: nivel III arriba, nivel IV debajo
if(o.niv){g.save();g.beginPath();g.moveTo(210,700);g.lineTo(760,728);g.lineTo(760,880);g.lineTo(210,860);g.closePath();g.clip();rect('#c98a55',200,690,600,60);rect('#8f4a22',200,752,600,140);g.restore()}
g.strokeStyle='rgba(255,232,218,.55)';g.lineWidth=5;g.stroke(GOR);if(o.f)o.f();g.restore()}
const enG=(x,y,o)=>[(x-(o.cx??960))*(o.z||1)+W/2,(y-(o.cy??540))*(o.z||1)+H/2];
// foca recortada
const FOC=new Path2D('M-230 40Q-262 10 -300 -6Q-282 34 -300 70Q-262 62 -226 64Q-120 100 20 84Q34 116 92 118Q88 92 74 74Q150 50 176 -8Q196 -20 226 -26Q232 -50 210 -66Q176 -100 132 -76Q96 -52 60 -24Q-80 -34 -230 40Z');
function foca(x,y,s,c=EN,o={}){g.save();g.globalAlpha*=o.a??1;g.translate(x,y);g.scale(s,s);g.fillStyle=c;g.fill(FOC);g.fillStyle=o.ojo||INK;g.beginPath();g.arc(182,-58,7,0,7);g.fill();g.restore()}
// grabado de trece líneas (esquema): ocho profundas y cinco finas
const GRB=[[-250,-70,250,-96,17],[-240,70,246,34,17],[-150,-170,-120,170,13],[-66,-176,-30,176,13],[20,-180,60,170,13],[108,-170,150,160,12],[-256,-4,230,-22,11],[190,-150,216,140,10],[-200,120,-160,164,4],[-184,112,-140,158,4],[-168,104,-122,150,4],[78,96,112,150,4],[92,90,128,142,4]];
function grabado(x,y,s,k,o={}){g.save();g.globalAlpha*=o.a??1;g.translate(x,y);g.scale(s,s);g.lineCap='round';GRB.forEach(([a,b,c,d,w],i)=>{const u=cl(k*13-i);if(u<=0)return;const X=lerp(a,c,u),Y=lerp(b,d,u);g.strokeStyle='rgba(255,235,215,.55)';g.lineWidth=w;g.beginPath();g.moveTo(a+3,b+4);g.lineTo(X+3,Y+4);g.stroke();g.strokeStyle=o.c||'#4a1c10';g.lineWidth=w;g.beginPath();g.moveTo(a,b);g.lineTo(X,Y);g.stroke()});g.restore()}
const roca=(s=3)=>{rect('#b9825e');capas([['#ad7450',180,40,300],['#b9825e',420,50,280],['#a86d49',700,44,260],['#9b5f3e',930,30]],s);piedras(0,H,110,s)};
// reglas de 45.000 a 20.000 años
const RX=m=>lerp(1790,130,(m-20)/25);
function regla2(y,s,k,c=W1){g.save();g.globalAlpha*=cl(k*3);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(RX(45),y,(RX(20)-RX(45))*k,10);for(let m=45;m>=20;m-=5){const a=p(k,(45-m)/28,(45-m)/28+.1);if(a>0){g.save();g.globalAlpha*=a;g.fillStyle=c;g.fillRect(RX(m)-3,y-18,6,46);txt(m+'.000',RX(m),y+78,38,EB,{sans:1,al:'center'});g.restore()}}txt(s,130,y+160,46,c,SW);g.restore()}
function ficha(m,y,s,k,c=CL){if(k<=0)return;const x=RX(m);g.save();g.globalAlpha*=cl(k*2);g.fillStyle=c;g.beginPath();g.moveTo(x,y-6);g.lineTo(x-26,y-52);g.lineTo(x+26,y-52);g.fill();txt(s,x,y-72,72,W1,{al:'center'});g.restore()}
// mapa del sur con yacimientos
const YAC={gor:[-5.34,36.12,'Gorham'],zaf:[-4.13,36.95,'Zafarraya'],ant:[-1.5,38.06,'Cueva Antón'],oli:[-8.61,39.51,'Oliveira'],baj:[-4.5,36.62,'Bajondillo'],sid:[-5.33,43.38,'El Sidrón']};
const EBR=[[-4.1,42.98],[-3.4,42.75],[-2.45,42.47],[-1.65,42.05],[-.88,41.65],[-.1,41.25],[.4,41.1],[.52,40.81],[.87,40.72]];
const punt=(pr,n,k,t,o={})=>{if(k<=0)return;const[x,y]=pr(YAC[n]);punto(x,y,k,t,o.c||W1);if(o.t!==0){g.font='700 42px Archivo';const w=g.measureText(YAC[n][2]).width+80;tag(YAC[n][2],o.i?x-w-24:x+32,y+(o.dy||0),k,o.tc||W1,o.tf||INK,42)}};
function ebro(pr,k){if(k<=0)return;g.save();g.strokeStyle='#8fb4ff';g.lineWidth=13;g.lineCap=g.lineJoin='round';g.setLineDash([1400*k,3000]);g.beginPath();EBR.forEach(c=>g.lineTo(...pr(c)));g.stroke();g.restore()}
// población como puntos: n visibles
const pobl=(x0,y0,w,h,n,c,s=9,t=0)=>{for(let i=0;i<n;i++){g.fillStyle=c;g.beginPath();g.arc(x0+rnd(i+x0)*w+Math.sin(t+i)*5,y0+rnd(i+y0+7)*h+Math.cos(t*.8+i)*5,s,0,7);g.fill()}};
// libro o carta: hoja con renglones y sello
function hoja(x,y,s,o={}){g.save();g.globalAlpha*=o.a??1;g.translate(x,y);g.rotate(o.r||0);g.scale(s,s);g.fillStyle='rgba(20,8,8,.3)';g.fillRect(-186,-246,400,520);g.fillStyle='#fffaf5';g.fillRect(-200,-260,400,520);if(o.ti)txt(o.ti,-168,-196,o.tz||44,INK);g.fillStyle='#d9d3d0';for(let i=0;i<8;i++)g.fillRect(-168,-150+i*46,[336,310,336,290,330,336,300,180][i],14);g.restore()}
