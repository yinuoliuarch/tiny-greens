const{chromium}=require('playwright'),fs=require('fs');(async()=>{let h=fs.readFileSync('/home/user/tiny-greens/index.html','utf8').replace('window.__T={','window.__T={Cray,P,SUN,G,D,spin,B,TR,');fs.writeFileSync('t2.html',h);
const o=JSON.parse(fs.readFileSync('o.json'));
const b=await chromium.launch(),p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file:///home/user/wf/t2.html#M312-GT001');await p.waitForTimeout(3000);
const r=await p.evaluate(o=>{const T=__T,{Cray,P,SUN,G,B,TR}=T,out={};const cv=(w,h,bg)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{alpha:!bg});if(bg){x.fillStyle=bg;x.fillRect(0,0,w,h)}return[c,x]};
const col=v=>SUN[v<2?0:v<4?1:v<6?2:v<8?3:4];
{ // sorted squares
 const S=38,R=14,C=72,[c,x]=cv(C*S,R*S),k=new Cray(x,5),q=o.cells.map(c=>c[4][2]).sort((a,b)=>a-b);
 q.forEach((v,i)=>{const X=(i/R|0)*S,Y=(R-1-i%R)*S,p=[[X+2,Y+2],[X+S-2,Y+2],[X+S-2,Y+S-2],[X+2,Y+S-2]];k.path(p);x.globalAlpha=.45;x.fillStyle=col(v);x.fill();x.globalAlpha=1;k.fill(p,col(v),6.5,-.95+(i%3)*.12,7,.6,.95)});out.sorted=c.toDataURL('image/png')}
{ // the same squares in place
 const us=o.cells.map(c=>c[0]),vs=o.cells.map(c=>c[1]),cs=o.cs,a=Math.min(...us)-cs/2,b=Math.max(...us)+cs/2,d=Math.min(...vs)-cs/2,e=Math.max(...vs)+cs/2,z=1300/(b-a),W=1300,H=Math.round((e-d)*z),[c,x]=cv(W,H),k=new Cray(x,6),S=cs*z;
 const flip=true;o.cells.forEach((q,i)=>{const X=(q[0]-cs/2-a)*z,Y=H-(q[1]+cs/2-d)*z,p=[[X+1.5,Y+1.5],[X+S-1.5,Y+1.5],[X+S-1.5,Y+S-1.5],[X+1.5,Y+S-1.5]],v=q[4][2];k.path(p);x.globalAlpha=.45;x.fillStyle=col(v);x.fill();x.globalAlpha=1;k.fill(p,col(v),6,-.95,6,.5,.95)});out.place=c.toDataURL('image/png');out.box=[a,b,d,e,W,H]}
{ // the whole neighbourhood, lifted from the two files
 const W=2880,H=1240,[c,x]=cv(W,H,'#fffcf6'),k=new Cray(x,7),th=(29+14)*Math.PI/180,C=Math.cos(th),S=Math.sin(th),s=1.5,fy=.6,fh=1.35;
 const pr=([X,Y],h=0)=>{const u=X*C-Y*S,v=X*S+Y*C;return[W/2+u*s-60,H/2-v*s*fy-h*fh-130]},dep=([X,Y])=>X*S+Y*C;
 const mn=p=>p.reduce((a,q)=>a+dep(q),0)/p.length,L=[...B.map(b=>({b,d:mn(b.p)}))].sort((a,b)=>b.d-a.d);
 const gs=G.map(g=>({g,m:g.m,p:g.p}));
 for(const{p,g}of gs){const q=p.map(v=>pr(v));x.globalAlpha=1;k.path(q);x.fillStyle='#7db35b';x.fill()}
 for(const{b}of L){const r=b.p.map(v=>pr(v,b.h)),f=b.p.map(v=>pr(v));if(r.every(q=>q[0]<-40||q[0]>W+40||q[1]<-60||q[1]>H+90))continue;x.globalAlpha=1;
  for(let i=0;i<r.length;i++){const j=(i+1)%r.length;let A=f[i],Bq=f[j];const w=[r[i],r[j],Bq,A];k.path(w);const nx=Math.abs(A[0]-Bq[0])/Math.max(1,Math.hypot(A[0]-Bq[0],A[1]-Bq[1]));x.fillStyle=nx>.75?'#f0dfc6':'#dfe4f1';x.fill();x.strokeStyle='#2c4390';x.globalAlpha=.35;x.lineWidth=.8;x.stroke();x.globalAlpha=1}
  k.path(r);x.fillStyle='#fffaf0';x.fill();x.strokeStyle='#2c4390';x.globalAlpha=.8;x.lineWidth=1.1;x.stroke();x.globalAlpha=1}
 for(const{p,g}of gs){const q=p.map(v=>pr(v));k.path(q);x.globalAlpha=.55;x.fillStyle='#8fc56a';x.fill();x.globalAlpha=1;k.edge([...q,q[0]],'#3f7d3c',3,.4);const m=pr(g.c),t=[m[0],m[1]-74];if(m[0]<20||m[0]>W-20||m[1]>H-4||m[1]<90){(out.off??=[]).push(g.n);continue}x.strokeStyle='#2c4390';x.lineWidth=2.4;x.beginPath();x.moveTo(...m);x.lineTo(...t);x.stroke();k.blob(k.ell(t[0],t[1]-10,15),'#7db35b')}
 out.axon=c.toDataURL('image/png')}
return out},o);
for(const n of['sorted','place','axon'])fs.writeFileSync(n+'.png',Buffer.from(r[n].split(',')[1],'base64'));fs.writeFileSync('box.json',JSON.stringify(r.box));console.log(r.box.length,r.off);await b.close()})()
