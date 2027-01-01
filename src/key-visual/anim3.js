const{chromium}=require('playwright'),fs=require('fs');const mode=process.argv[2],TS=1.5,TP=2.95,TX=0,END=6.4;
const body=fs.readFileSync('anim3_body.js','utf8');
(async()=>{const b=await chromium.launch();
const open=async()=>{const p=await b.newPage({viewport:{width:1952,height:1170},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(()=>{localStorage.tgTour=1;sessionStorage.tg=1});await p.goto('file:///home/user/key/tool.html');await p.waitForTimeout(500);await p.evaluate(()=>{location.hash=__T.G.find(g=>g.n.includes('Pancho')).id});await p.waitForTimeout(1200);return p};
if(!fs.existsSync('hours.json')){const p=await open();const h=await p.evaluate(()=>__ev(`(()=>{const c0=g.c,ext=Math.max(...g.p.map(p=>Math.hypot(p[0]-c0[0],p[1]-c0[1]))),all=TR.filter(q=>Math.hypot(q.x-c0[0],q.y-c0[1])<ext+70),r=rng(7),seq=all.map(q=>({x:q.x,y:q.y,r:q.r,h:q.h,q:r()})).sort((a,b)=>T.f([a.x,a.y])[0]-T.f([b.x,b.y])[0]);const H=()=>{raster(c0,ext);return cells.map(q=>sun(q.x,q.y,COARSE).mo[1])};TR.length=0;let p=H();const h0=p,d=[];for(const q of seq){TR.push(q);const n=H();d.push(p.map((v,i)=>+(v-n[i]).toFixed(3)));p=n}return{h0,d,seq,size:[view.W,view.H]}})()`));console.log('trees',h.seq.length,h.size);fs.writeFileSync('hours.json',JSON.stringify(h))}
const hj=fs.readFileSync('hours.json','utf8');
const mkp=async()=>{const p=await open();await p.evaluate(s=>{__ev(s);const c=document.createElement('canvas');c.width=1600;c.height=1170;window.cc=c},`{const HOURS=${hj},TS=${TS},TP=${TP},TX=${TX};${body}}`);return p};
const get=(p,t)=>p.evaluate(t=>frame(cc,t),t).then(s=>Buffer.from(s.split(',')[1],'base64'));
if(mode==='test'){const p=await mkp();for(const t of process.argv[3].split(','))fs.writeFileSync(`w${t}.jpg`,await get(p,+t))}
else{const N=Math.round(END*30),k=4;fs.rmSync('fr3',{recursive:true,force:true});fs.mkdirSync('fr3');const z=Date.now();await Promise.all([...Array(k)].map(async(_,w)=>{const p=await mkp();for(let i=w;i<N;i+=k)fs.writeFileSync(`fr3/${String(i).padStart(3,'0')}.jpg`,await get(p,i/30))}));console.log('frames',N,Date.now()-z)}
await b.close()})()
