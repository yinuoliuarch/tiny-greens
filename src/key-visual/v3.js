const{chromium}=require('playwright');const sc=+process.argv[2]||1;
const fn=sc=>{const W=1600,H=1170,c=mk(W*sc,H*sc),x=c.getContext('2d');x.scale(sc,sc);x.fillStyle=P.paper;x.fillRect(0,0,W,H);x.lineCap='round';x.lineJoin='round';
const r=rng(21),j=a=>(r()-.5)*2*a,G1='#7db35b',G2='#a9cb6a',G3='#6fa98a',R='#e0705c',O='#ec8a4c',Y='#f5c64f',B1='#6c88cc',B2='#a9c2e8',PK='#eea9bd';
// a wax stroke: a bundle of fine lines that press unevenly
const S=(p,col,w,al=.9)=>{const m=Math.round(w*.9),q0=p;for(let k=0;k<m;k++){const t=(k+.5)/m-.5,o=t*w,e=Math.abs(t)*2;x.strokeStyle=pat(x,col);x.globalAlpha=al*(.5+r()*.5)*(1-e*e*.35);x.lineWidth=w/m*(1.25+r()*.9);const px=Math.cos(.9)*o+j(.5),py=Math.sin(.9)*o+j(.5),s0=j(w*.35),n=q0.length;x.beginPath();let a=null;q0.forEach((q,i)=>{const u=i===0?[q[0]+s0,q[1]+s0*.3]:q,b=[u[0]+px,u[1]+o*.9];if(!a){x.moveTo(...b)}else x.quadraticCurveTo(...a,(a[0]+b[0])/2,(a[1]+b[1])/2);a=b});x.lineTo(...a);x.stroke()}x.globalAlpha=1};
const rot=(X,Y,a)=>([u,v])=>[X+u*Math.cos(a)-v*Math.sin(a),Y+u*Math.sin(a)+v*Math.cos(a)];
// one hand going back and forth; shape(t) gives the half length along the way
const zig=(X,Y,len,wid,a,col,w,gap,shape=()=>1,sl=.25)=>{const f=rot(X,Y,a),n=Math.round(wid/gap);let p=[];for(let i=0;i<=n;i++){const v=(i/n-.5)*wid,h=len/2*shape(i/n)*(.88+r()*.24),s=i%2?1:-1;p.push(f([s*h+v*sl,v+j(gap*.3)]));p.push(f([s*h*.3+v*sl,v+gap*.5+j(gap*.3)]))}S(p,col,w)};
const loops=(X,Y,a,b,n,t,col,w)=>{const f=rot(X,Y,t),p=[];for(let i=0;i<=n*14;i++){const q=i/14*6.283,k=.72+.28*Math.sin(i*.13+1);p.push(f([Math.cos(q)*a*k+j(3),Math.sin(q)*b*k+j(3)]))}S(p,col,w)};
const blades=(X,Y,n,h,sp,cols,w)=>{for(let i=0;i<n;i++){const t=i/(n-1)-.5,hh=h*(1-Math.abs(t)*.8)*(.8+r()*.35),b=t*sp*1.5+j(8);S([[X+t*sp,Y+j(5)],[X+t*sp+b*.25,Y-hh*.5],[X+t*sp+b*.8,Y-hh*.85],[X+t*sp+b,Y-hh]],cols[r()*cols.length|0],w*(.8+r()*.4))}};
// light: a loose yellow coil, running off the page
zig(1440,95,290,190,-.28,Y,15,13,t=>Math.sin(Math.PI*(.16+t*.7)));
// soil in the colours of the sun map
zig(120,1040,440,210,-.42,O,16,13,t=>.78+.22*Math.sin(t*3.1));zig(385,1100,270,104,-.42,Y,15,12);
// shade
zig(52,455,200,140,-1.05,B1,15,12,()=>1,.1);zig(1440,1055,360,160,-.28,B1,16,13,t=>.8+.2*Math.sin(t*3.1));zig(1262,1128,170,60,-.28,B2,14,11);
// leaves and shoots
zig(1490,610,210,120,-.95,G1,15,12,t=>Math.sin(Math.PI*(.14+t*.72)));
blades(700,1182,9,120,120,[G1,G2,G3],12);blades(300,178,6,84,74,[G2,G1],11);
// roots, fruit, flowers: only a hint
zig(590,82,52,150,.62,O,12,10,t=>1-t*.8,0);
zig(1118,905,96,84,-.5,R,13,10,t=>Math.sin(Math.PI*(.2+t*.62)));
loops(190,735,22,66,5,.5,PK,8);loops(1290,395,16,62,4,-.35,R,8);
zig(70,105,170,52,-.1,B2,13,10);zig(1000,92,54,26,-.3,G1,12,9);
S([[1120,250],[1112,276],[1120,306]],PK,11);S([[912,1040],[932,1018],[956,1006]],O,11);S([[415,470],[430,455],[450,452]],G2,11);S([[1240,742],[1262,736],[1288,738]],Y,12);S([[440,850],[446,872],[440,892]],B2,11);
// logo
const ps=[...document.querySelectorAll('#fr path')],k=3.7,fx=W/2-33*k,fy=H/2-146,at=q=>[fx+q.x*k,fy+q.y*k],smp=(el,st)=>{const L=el.getTotalLength(),n=Math.round(L/st);return[...Array(n+1)].map((_,i)=>{const q=at(el.getPointAtLength(L*i/n));return[q[0]+j(.8),q[1]+j(.8)]})};
// the logo, drawn with the same crayons: green rubbed in loosely, then the blue line
{const o=document.createElementNS('http://www.w3.org/2000/svg','path');o.setAttribute('d',"M7 41C6 28 17 17 33 14C36 13.5 39 12 41 10C43 7 47 7 49 10.5C55.500 11.500 59.800 15 59.800 18.500C59.800 22.500 53 24.800 47 25.600C45 31 47 37 50 41Z");const pg=smp(o,1.5),a=-.95,ca=Math.cos(a),sa=Math.sin(a),q=pg.map(([X,Y])=>[X*ca+Y*sa,-X*sa+Y*ca]),y0=Math.min(...q.map(t=>t[1])),y1=Math.max(...q.map(t=>t[1])),bk=(u,v)=>[u*ca-v*sa,u*sa+v*ca];let z=[];const rows=[];for(let v=y0+4;v<y1;v+=8.6){const xs=[];for(let i=0,h=q.length-1;i<q.length;h=i++)if((q[i][1]>v)!==(q[h][1]>v))xs.push(q[i][0]+(v-q[i][1])*(q[h][0]-q[i][0])/(q[h][1]-q[i][1]));xs.sort((m,n)=>m-n);for(let i=0;i+1<xs.length;i+=2)if(xs[i+1]-xs[i]>6)rows.push([bk(xs[i]+2+j(3),v+j(1)),bk((xs[i]+xs[i+1])/2,v+j(1)),bk(xs[i+1]-2+j(3),v+j(1))])}
/*F0*/rows.forEach((p,i)=>{/*F1*/S(p,i%5===2?G1:G2,9.5,.8)});/*F2*/ps.forEach(p=>{const q=smp(p,2.4);S(q,P.ink,8.2,1);S(q,P.ink,4.5,.8)});const e=at({x:45,y:12.4});/*F3*/{x.fillStyle=P.ink;x.beginPath();for(let i=0;i<14;i++){const a=i/14*6.283,R=6.3+j(.7);x.lineTo(e[0]+Math.cos(a)*R,e[1]+Math.sin(a)*R)}x.fill();x.globalAlpha=1}/*F4*/}
const s=52;x.font=`500 ${s}px Jost`;x.letterSpacing=s*.17+'px';x.textAlign='center';x.fillStyle=P.ink;x.fillText('TINY GREENS',W/2+s*.085,H/2+108);
return c.toDataURL('image/png')};
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file:///home/user/key/base.html');await p.waitForTimeout(700);const u=await p.evaluate(fn,sc);require('fs').writeFileSync('/home/user/key/v3.png',Buffer.from(u.split(',')[1],'base64'));await b.close()})()
