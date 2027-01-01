const{chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');const mode=process.argv[2];
(async()=>{const b=await chromium.launch();const u=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');
const mkp=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file:///home/user/key/anim.html');const n=await p.evaluate(async([a,b])=>{const n=await setup(a,b);window.cc=mk(1600,1170);return n},[u('m1.png'),u('m0.png')]);return[p,n]};
const get=(p,t)=>p.evaluate(t=>frame(cc,t),t).then(s=>Buffer.from(s.split(',')[1],'base64'));
if(mode==='test'){const[p,n]=await mkp();console.log('plants',n);for(const t of[1,2.2,3.3,4.9,6.1,6.7,7.3,8.6])fs.writeFileSync(`t${t}.jpg`,await get(p,t))}
else{const N=294,K=4,out=Array(N);const t0=Date.now();await Promise.all([...Array(K)].map(async(_,k)=>{const[p]=await mkp();for(let i=k;i<N;i+=K)out[i]=await get(p,i/30)}));console.log('frames',Date.now()-t0);
out.forEach((f,i)=>fs.writeFileSync(`fr/${String(i).padStart(3,'0')}.jpg`,f))}
await b.close()})()
