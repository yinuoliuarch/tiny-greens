
const W=1600,H=1170,cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),eo=t=>1-(1-t)**3,io=t=>t<.5?4*t**3:1-(2-2*t)**3/2,si=t=>.5-.5*Math.cos(Math.PI*t),M=300;
const gx=(w=W,h=H,f=1)=>{const c=mk(w*f,h*f),x=c.getContext('2d');x.scale(f,f);x.lineCap=x.lineJoin='round';return x};
let x=null,over=null;let r=rng(21);const j=a=>(r()-.5)*2*a,G1='#7db35b',G2='#a9cb6a',G3='#6fa98a',R0='#e0705c',O='#ec8a4c',Y='#f5c64f',B1='#6c88cc',B2='#a9c2e8',PK='#eea9bd';
const S=(p,col,w,al=.9)=>{const pr=over??1;const lim=pr*(p.length-1);const m=Math.round(w*.9),q0=p;for(let k=0;k<m;k++){const t=(k+.5)/m-.5,o=t*w,e=Math.abs(t)*2;x.strokeStyle=pat(x,col);x.globalAlpha=al*(.5+r()*.5)*(1-e*e*.35);x.lineWidth=w/m*(1.25+r()*.9);const px=Math.cos(.9)*o+j(.5),py=Math.sin(.9)*o+j(.5),s0=j(w*.35),n=q0.length;x.beginPath();let a=null;q0.forEach((q,i)=>{if(i>Math.ceil(lim))return;if(i>lim){const z=q0[i-1],f=lim-i+1;q=[z[0]+(q[0]-z[0])*f,z[1]+(q[1]-z[1])*f]}const u=i===0?[q[0]+s0,q[1]+s0*.3]:q,b=[u[0]+px,u[1]+o*.9];if(!a){x.moveTo(...b)}else x.quadraticCurveTo(...a,(a[0]+b[0])/2,(a[1]+b[1])/2);a=b});if(pr>0){x.lineTo(...a);x.stroke()}}x.globalAlpha=1};
const rot=(X,Y,a)=>([u,v])=>[X+u*Math.cos(a)-v*Math.sin(a),Y+u*Math.sin(a)+v*Math.cos(a)];
// one hand going back and forth; shape(t) gives the half length along the way
const zig=(X,Y,len,wid,a,col,w,gap,shape=()=>1,sl=.25)=>{const f=rot(X,Y,a),n=Math.round(wid/gap);let p=[];for(let i=0;i<=n;i++){const v=(i/n-.5)*wid,h=len/2*shape(i/n)*(.88+r()*.24),s=i%2?1:-1;p.push(f([s*h+v*sl,v+j(gap*.3)]));p.push(f([s*h*.3+v*sl,v+gap*.5+j(gap*.3)]))}S(p,col,w)};
const loops=(X,Y,a,b,n,t,col,w)=>{const f=rot(X,Y,t),p=[];for(let i=0;i<=n*14;i++){const q=i/14*6.283,k=.72+.28*Math.sin(i*.13+1);p.push(f([Math.cos(q)*a*k+j(3),Math.sin(q)*b*k+j(3)]))}S(p,col,w)};
const blades=(X,Y,n,h,sp,cols,w)=>{for(let i=0;i<n;i++){const t=i/(n-1)-.5,hh=h*(1-Math.abs(t)*.8)*(.8+r()*.35),b=t*sp*1.5+j(8);S([[X+t*sp,Y+j(5)],[X+t*sp+b*.25,Y-hh*.5],[X+t*sp+b*.8,Y-hh*.85],[X+t*sp+b,Y-hh]],cols[r()*cols.length|0],w*(.8+r()*.4))}};

// every scribble on its own sheet, with room around it, so it can travel
const CALLS=[()=>zig(1440,95,290,190,-.28,Y,15,13,t=>Math.sin(Math.PI*(.16+t*.7))),()=>zig(120,1040,440,210,-.42,O,16,13,t=>.78+.22*Math.sin(t*3.1)),()=>zig(385,1100,270,104,-.42,Y,15,12),()=>zig(52,455,200,140,-1.05,B1,15,12,()=>1,.1),()=>zig(1440,1055,360,160,-.28,B1,16,13,t=>.8+.2*Math.sin(t*3.1)),()=>zig(1262,1128,170,60,-.28,B2,14,11),()=>zig(1490,610,210,120,-.95,G1,15,12,t=>Math.sin(Math.PI*(.14+t*.72))),()=>blades(700,1182,9,120,120,[G1,G2,G3],12),()=>blades(300,178,6,84,74,[G2,G1],11),()=>zig(590,82,52,150,.62,O,12,10,t=>1-t*.8,0),()=>zig(1118,905,96,84,-.5,R0,13,10,t=>Math.sin(Math.PI*(.2+t*.62))),()=>loops(190,735,22,66,5,.5,PK,8),()=>loops(1290,395,16,62,4,-.35,R0,8),()=>zig(70,105,170,52,-.1,B2,13,10),()=>zig(1000,92,54,26,-.3,G1,12,9),()=>S([[1120,250],[1112,276],[1120,306]],PK,11),()=>S([[912,1040],[932,1018],[956,1006]],O,11),()=>S([[415,470],[430,455],[450,452]],G2,11),()=>S([[1240,742],[1262,736],[1288,738]],Y,12),()=>S([[440,850],[446,872],[440,892]],B2,11)];
const bb=c=>{const w=c.width,h=c.height,d=c.getContext('2d').getImageData(0,0,w,h).data;let a=w,b=h,e=0,f=0;for(let y=0;y<h;y+=4)for(let q=0;q<w;q+=4)if(d[(y*w+q)*4+3]>40){a=Math.min(a,q);e=Math.max(e,q);b=Math.min(b,y);f=Math.max(f,y)}return[a-6,b-6,e-a+12,f-b+12]};
const MK=CALLS.map(f=>{x=gx(W+2*M,H+2*M);x.translate(M,M);f();const c=x.canvas,[a,b,w,h]=bb(c),o=mk(w,h);o.getContext('2d').drawImage(c,-a,-b);return{c:o,x:a-M+w/2,y:b-M+h/2,w,h}});

// the rest of the scene comes from the tool itself
const V=view,hs=HOURS,N=hs.seq.length;
trees=false;V.L=null;layers();const ground=V.L.ground.cv,topL=V.L.top.cv,soil=SUN.map(c=>V.L.soil(c).cv);
const gs=cells.filter((_,i)=>i%3===0).map(q=>V.X(q.u,q.v)),cs2=(V.cs*V.S)**2*K;
const spr=hs.seq.map((q,i)=>{const[u,v]=T.f([q.x,q.y]),s=V.X(u,v);if(!(s[0]>-90&&s[0]<W+90&&s[1]>-20&&s[1]<H+120)||V.solid.some(z=>inP(z,...s)))return null;const a=q.r*V.S*.9,b=a*.92,y1=s[1]-q.h*.42*V.S*ZT,ov=gs.filter(p=>((p[0]-s[0])/a)**2+((p[1]-y1)/b)**2<1).length*3*cs2/(3.14*a*b)>.12,w=Math.ceil(a*2.3+20),h=Math.ceil(Math.max(s[1],y1+b)-(y1-b)+30),ox=s[0]-w/2,oy=y1-b*1.1-10,x=gx(w,h+b*.2,1.5);x.translate(-ox,-oy);const k=new Cray(x,40+i);crownAt(k,s[0],s[1],y1,a,b,q.q>.5?LEAF[0]:q.q>.25?LEAF[1]:LEAF[2],ov);return{c:x.canvas,ox,oy,w,h:h+b*.2,px:s[0],py:ov?y1:Math.max(s[1],y1),v,i}});
// when each tree grows: left to right, but never in step
const r3=rng(8),t0=hs.seq.map(q=>{const s=V.X(...T.f([q.x,q.y]));return TS+cl(s[0]/W)*.75+r3()*.3}),TG=1.05;
const nu=Math.max(...cells.map(q=>q.i))+1,nv=Math.max(...cells.map(q=>q.j))+1,idx=new Map(cells.map((q,n)=>[q.i+','+q.j,n])),near=[];
for(let b=0;b<nv;b++)for(let a=0;a<nu;a++){let n=idx.get(a+','+b);for(let d=1;n===undefined&&d<4;d++)for(const[p,q]of[[d,0],[-d,0],[0,d],[0,-d],[d,d],[-d,-d],[d,-d],[-d,d]])if(n===undefined)n=idx.get((a+p)+','+(b+q));near.push(n??-1)}
const mL=gx(nu,nv).canvas,mB=mk(nu*6,nv*6),tmp=mk(soil[0].width,soil[0].height),[ax,ay]=V.X(V.a0,V.b0),cu=V.cs*V.S,cv=cu*K;
function map(c,t){c.fillStyle=P.paper;c.fillRect(0,0,W,H);c.drawImage(ground,0,0,W,H);c.drawImage(soil[4],0,0,W,H);
 const g=t0.map(s=>si(cl((t-s)/TG))),hh=cells.map((_,n)=>{let h=hs.h0[n];for(let i=0;i<N;i++)if(g[i])h-=g[i]*hs.d[i][n];return h});
 const mx=mL.getContext('2d'),bx=mB.getContext('2d'),tx=tmp.getContext('2d');
 for(let i=3;i>=0;i--){const d=mx.createImageData(nu,nv);for(let b=0;b<nv;b++)for(let a=0;a<nu;a++){const n=near[b*nu+a],e=n<0?0:cl(((i+1)*2-hh[n])/.3+.5);d.data[((nv-1-b)*nu+a)*4+3]=255*e*e*(3-2*e)}
  mx.putImageData(d,0,0);bx.globalCompositeOperation='copy';bx.imageSmoothingEnabled=false;bx.drawImage(mL,0,0,nu*6,nv*6);
  const f=tmp.width/W;tx.globalCompositeOperation='copy';tx.filter='blur(5px)';tx.drawImage(mB,ax*f,(ay-nv*cv)*f,nu*cu*f,nv*cv*f);tx.filter='none';tx.globalCompositeOperation='source-in';tx.drawImage(soil[i],0,0);c.drawImage(tmp,0,0,W,H)}
 c.drawImage(topL,0,0,W,H);
 for(const s of[...spr.filter(Boolean)].sort((a,b)=>b.v-a.v)){const q=eo(cl((t-t0[s.i])/TG));if(!q)continue;c.save();c.globalAlpha=cl(q*3);c.translate(s.px,s.py);c.scale(q,q);c.drawImage(s.c,s.ox-s.px,s.oy-s.py,s.w,s.h);c.restore()}}
const PLN=[['Carrot',690,610,0,1.45],['Tomato',985,565,1.05,1.4],['Lettuce',345,330,1.25,1.2],['Spinach',1085,800,1.75,1.3],['Beet',560,690,1.9,1.15],['Berry',445,905,2.35,1.25],['Mint',1262,655,2.5,1.2],['Broccoli',545,265,2.9,1.15]].map(([n,X,Y,d,s],i)=>({X,Y,d,s,c:pic(100,120,i+3,k=>plant(k,n),2.4)})).sort((a,b)=>a.Y-b.Y);
// where on the map each scribble's colour comes from
const SRC=[[620,560],[700,620],[820,590],[330,420],[1180,760],[960,800],[1235,400],[640,720],[420,300],[1000,560],[1420,830],[500,90],[1500,330],[420,230],[960,420],[1480,420],[850,560],[520,250],[960,520],[600,880]];
const logoAt=(c,lg,eye,word)=>{x=c;// logo
const ps=[...document.querySelectorAll('#fr path')],k=3.7,fx=W/2-33*k,fy=H/2-146,at=q=>[fx+q.x*k,fy+q.y*k],smp=(el,st)=>{const L=el.getTotalLength(),n=Math.round(L/st);return[...Array(n+1)].map((_,i)=>{const q=at(el.getPointAtLength(L*i/n));return[q[0]+j(.8),q[1]+j(.8)]})};
// the logo, drawn with the same crayons: green rubbed in loosely, then the blue line
{const o=document.createElementNS('http://www.w3.org/2000/svg','path');o.setAttribute('d',"M7 41C6 28 17 17 33 14C36 13.5 39 12 41 10C43 7 47 7 49 10.5C55.500 11.500 59.800 15 59.800 18.500C59.800 22.500 53 24.800 47 25.600C45 31 47 37 50 41Z");const pg=smp(o,1.5),a=-.95,ca=Math.cos(a),sa=Math.sin(a),q=pg.map(([X,Y])=>[X*ca+Y*sa,-X*sa+Y*ca]),y0=Math.min(...q.map(t=>t[1])),y1=Math.max(...q.map(t=>t[1])),bk=(u,v)=>[u*ca-v*sa,u*sa+v*ca];let z=[];const rows=[];for(let v=y0+4;v<y1;v+=8.6){const xs=[];for(let i=0,h=q.length-1;i<q.length;h=i++)if((q[i][1]>v)!==(q[h][1]>v))xs.push(q[i][0]+(v-q[i][1])*(q[h][0]-q[i][0])/(q[h][1]-q[i][1]));xs.sort((m,n)=>m-n);for(let i=0;i+1<xs.length;i+=2)if(xs[i+1]-xs[i]>6)rows.push([bk(xs[i]+2+j(3),v+j(1)),bk((xs[i]+xs[i+1])/2,v+j(1)),bk(xs[i+1]-2+j(3),v+j(1))])}
const nr=rows.length;rows.forEach((p,i)=>{over=cl((lg*1.6-i/nr*.75)/.35);S(p,i%5===2?G1:G2,9.5,.8)});over=cl((lg-.3)/.7);ps.forEach(p=>{const q=smp(p,2.4);S(q,P.ink,8.2,1);S(q,P.ink,4.5,.8)});const e=at({x:45,y:12.4});/*F3*/if(eye>0){x.globalAlpha=eye;x.fillStyle=P.ink;x.beginPath();for(let i=0;i<14;i++){const a=i/14*6.283,R=6.3+j(.7);x.lineTo(e[0]+Math.cos(a)*R,e[1]+Math.sin(a)*R)}x.fill();x.globalAlpha=1}over=null;}
x.globalAlpha=word;const s=52;x.font=`500 ${s}px Jost`;x.letterSpacing=s*.17+'px';x.textAlign='center';x.fillStyle=P.ink;x.fillText('TINY GREENS',W/2+s*.085,H/2+108);
x.globalAlpha=1;};
// the logo keeps the size it had on home when the picture around it was smaller
const LS=.853,LOGO=(c,a,b,w)=>{r=rng(77);c.save();c.translate(W/2,H/2);c.scale(LS,LS);c.translate(-W/2,-H/2);logoAt(c,a,b,w);c.restore()};
// nothing slides: every change is a hand with a crayon, rubbing the next picture in patch by patch, always on the same slant as the opening of the tool
const HA=-.95,PW=5,PH=3,HAND=[];
{const r=rng(31);for(let b=0;b<PH;b++)for(let a=0;a<PW;a++){const X=(a+.5+(r()-.5)*.35)*W/PW,Y=(b+.5+(r()-.5)*.35)*H/PH,f=rot(X,Y,HA+(r()-.5)*.28),n=9,P=[],turn=r()<.5?1:-1;
 for(let i=0;i<=n;i++){const v=(i/n-.5)*430*turn,h=300*(.62+.38*Math.sin(Math.PI*(.12+.76*i/n)))*(.82+r()*.36),z=i%2?1:-1;P.push(f([z*h*-.35,v-20*turn]),f([z*h,v+(r()-.5)*16]))}
 HAND.push({P,d:Math.hypot((X-W/2)/W,(Y-H/2)/H)+(r()-.5)*.16})}}
const rank=[...HAND].sort((a,b)=>b.d-a.d);rank.forEach((q,i)=>q.o=i/(rank.length-1));const mask=gx();
const rub=(u,back)=>{const m=mask;m.setTransform(1,0,0,1,0,0);m.globalAlpha=1;m.clearRect(0,0,W,H);HAND.forEach((q,h)=>{const e=cl((u-(back?1-q.o:q.o)*.5)/.42);if(!e)return;r=rng(50+h);x=m;over=.5*e+.5*si(e);S(q.P,'#000',78,1);over=null});
 // the last grains between the strokes close up
 const z=si(cl((u-.74)/.26));if(z){m.globalAlpha=z;m.fillStyle='#000';m.fillRect(0,0,W,H);m.globalAlpha=1}return m.canvas};
const A=gx(),B=gx();
const scene=(c,t)=>{c.globalAlpha=1;map(c,t);for(const p of PLN){const u=cl((t-TP-p.d*.36)/.6);if(!u)continue;const k=u>=1?1:1+1.9*(u-1)**3+.9*(u-1)**2,w=100*p.s*Math.max(0,k),h=120*p.s*Math.max(0,k);c.drawImage(p.c,p.X-w/2,p.Y-h*.9,w,h)}};
// each scribble is drawn from its first point to its last; long ones take longer, and they start one after another
const LEN=[.75,.8,.6,.6,.75,.45,.65,.6,.5,.5,.5,.55,.5,.5,.35,.22,.22,.22,.22,.22],ORD=[3,13,8,9,17,14,0,12,15,6,10,18,4,5,16,7,2,1,11,19],AT=ORD.reduce((a,k,i)=>(a[k]=i/ORD.length*.75,a),[]);
const card=(c,t)=>{c.globalAlpha=1;c.fillStyle='#fffcf6';c.fillRect(0,0,W,H);CALLS.forEach((f,i)=>{const u=si(cl((t-AT[i])/LEN[i]));if(!u)return;r=rng(200+i);x=c;over=u;f();over=null});const l=t-.35;if(l>0)LOGO(c,si(cl(l/1.05)),cl((l-.9)/.15),si(cl((l-.6)/.5)))};
const T1=.65,D1=1.3,T2=4.5,D2=1.15;
window.frame=(c,t)=>{const c2=c.getContext('2d');c2.setTransform(1,0,0,1,0,0);c2.globalAlpha=1;c2.globalCompositeOperation='source-over';
 const a=cl((t-T1)/D1),b=cl((t-T2)/D2);
 const over2=(low,top,m)=>{top.globalCompositeOperation='destination-in';top.drawImage(m,0,0,W,H);top.globalCompositeOperation='source-over';c2.drawImage(low.canvas,0,0);c2.drawImage(top.canvas,0,0)};
 if(!a||b>=1){card(c2,a?t-T2-.45:9)}
 else if(a<1){card(A,9);scene(B,t);over2(A,B,rub(a))}
 else if(!b)scene(c2,t);
 else{scene(A,t);card(B,t-T2-.45);over2(A,B,rub(b,1))}
 return c.toDataURL('image/jpeg',.93)};
