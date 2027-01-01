# download every laser point within 50 m of each garden, in the page's own metres
import json,io,os,urllib.request as U,numpy as np,laspy,time
from concurrent.futures import ThreadPoolExecutor as T
B='https://s3-us-west-2.amazonaws.com/usgs-lidar-public/NY_NewYorkCity/'
def get(p):
    for i in range(4):
        try:return U.urlopen(B+p,timeout=25).read()
        except Exception:
            if i==3:raise
            time.sleep(1+i)
b=[-8267099,4937860];S=8267099-8204119
R=20037508.342789244/180;lon=-73.9822;lat=40.728;KX=111320*np.cos(np.radians(lat));KY=111320
mx=lambda x:(lon+x/KX)*R
my=lambda y:np.log(np.tan(np.pi/4+np.radians(lat+y/KY)/2))*6378137
G=json.load(open('src/data.json'))['g']
bx=[]
for g in G:
    p=np.array(g['p'],float).reshape(-1,2)/10;lo=p.min(0)-50;hi=p.max(0)+50;bx.append((mx(lo[0]),my(lo[1]),mx(hi[0]),my(hi[1])))
def hit(k):
    d,x,y,z=map(int,k.split('-'));s=S/2**d;X=b[0]+x*s;Y=b[1]+y*s
    return any(X<q[2] and X+s>q[0] and Y<q[3] and Y+s>q[1] for q in bx)
H={};todo=['0-0-0-0']
with T(16) as e:
    while todo:
        rs=list(e.map(lambda k:json.loads(get(f'ept-hierarchy/{k}.json')),todo));todo=[]
        for r in rs:
            for k,v in r.items():
                if hit(k):
                    if v==-1:todo.append(k)
                    elif v>0:H[k]=v
print('tiles',len(H),'pts',sum(H.values()),flush=True)
def load(k):
    f=f'laser/c/{k}.npy'
    if os.path.exists(f):return
    l=laspy.read(io.BytesIO(get(f'ept-data/{k}.laz')));X,Y=np.array(l.x),np.array(l.y);q=np.zeros(len(X),bool)
    for a in bx:q|=(X>a[0])&(X<a[2])&(Y>a[1])&(Y<a[3])
    X=X[q];Y=Y[q];x=(X/R-lon)*KX;y=(np.degrees(2*np.arctan(np.exp(Y/6378137))-np.pi/2)-lat)*KY
    np.save(f,np.c_[x,y,np.array(l.z)[q],np.array(l.classification)[q],np.array(l.number_of_returns)[q]].astype('f4'))
os.makedirs('laser/c',exist_ok=True);t=time.time()
def safe(k):
    if time.time()-t<95:load(k)
with T(12) as e:list(e.map(safe,H))
print('have',len(os.listdir('laser/c')),'of',len(H),round(time.time()-t))
