# laser points -> canopy height (1 m) -> single trees: x, y, crown radius, height
import json,glob,numpy as np,time
from matplotlib.path import Path
from scipy import ndimage as nd
from skimage.segmentation import watershed
from skimage.feature import peak_local_max
D=json.load(open('src/data.json'));t0=time.time()
poly=lambda a:np.array(a,float).reshape(-1,2)/10
A=np.vstack([np.load(f) for f in glob.glob('laser/c/*.npy')]);x0=np.floor(A[:,:2].min(0));W,H=(np.ceil(A[:,:2].max(0))-x0).astype(int)+1
def raster(ps,grow=0):
    r=np.zeros((H,W),'f4')
    for h,p in ps:
        q=p-x0;a=np.maximum(0,np.floor(q.min(0)).astype(int)-2);b=np.minimum([W,H],np.ceil(q.max(0)).astype(int)+3)
        if (b<=a).any():continue
        gx,gy=np.meshgrid(np.arange(a[0],b[0])+.5,np.arange(a[1],b[1])+.5);m=Path(q).contains_points(np.c_[gx.ravel(),gy.ravel()]).reshape(gx.shape)
        r[a[1]:b[1],a[0]:b[0]][m]=np.maximum(r[a[1]:b[1],a[0]:b[0]][m],h)
    return r
bld=raster([(b[0],poly(b[1:])) for b in D['b']]);gar=raster([(1,poly(g['p'])) for g in D['g']])>0
i=(A[:,:2]-x0).astype(int);idx=i[:,1]*W+i[:,0];c=A[:,3].astype(int);ok=c!=7;z=A[:,2]
def grid(f,v,ix,fill):
    g=np.full(H*W,fill,'f4');f.at(g,ix,v);return g.reshape(H,W)
gr=grid(np.minimum,z[c==2],idx[c==2],1e9);
# ground: lowest class-2 return, filled from the nearest, smoothed
m=gr>1e8;ii=nd.distance_transform_edt(m,return_distances=False,return_indices=True);gr=nd.median_filter(gr[tuple(ii)],9)
h=z-gr.ravel()[idx];keep=ok&(h<35)&(h>-2)
top=grid(np.maximum,h[keep],idx[keep],0);n=np.bincount(idx[keep],minlength=H*W).reshape(H,W)
up=keep&(h>2);multi=np.bincount(idx[up&(A[:,4]>1)],minlength=H*W).reshape(H,W);nup=np.bincount(idx[up],minlength=H*W).reshape(H,W)
# how well do the building outlines and the scan line up?
e=[]
for dx in range(-3,4):
    for dy in range(-3,4):
        b=np.roll(np.roll(bld>6,dx,1),dy,0);e.append((np.mean((top>6)[b&(n>0)]),dx,dy))
print('best shift',sorted(e)[-3:],'zero',[q for q in e if q[1:]==(0,0)])
# tree = more than 3 m up, rough (many returns from one pulse), not a building
f=lambda a:nd.uniform_filter(a.astype('f4'),5);rough=f(multi)/np.maximum(f(nup),.01)
b1=nd.binary_dilation(bld>1,iterations=1)
T=(top>3)&~b1&(rough>.35);T=nd.binary_closing(T,iterations=1)&~b1;T=nd.binary_opening(T);chm=np.where(T,nd.maximum_filter(top,3)*.5+nd.uniform_filter(top,3)*.5,0);chm=np.where(T,np.minimum(chm,top.max()),0)
s=nd.gaussian_filter(chm,1.1);pk=peak_local_max(s,min_distance=2,threshold_abs=3,labels=T.astype(int));mk=np.zeros((H,W),int);mk[tuple(pk.T)]=np.arange(1,len(pk)+1)
L=watershed(-s,mk,mask=T);out=[]
for k,sl in enumerate(nd.find_objects(L),1):
    if not sl:continue
    q=L[sl]==k;a=q.sum()
    if a<5:continue
    yy,xx=np.nonzero(q);out.append([xx.mean()+sl[1].start+.5+x0[0],yy.mean()+sl[0].start+.5+x0[1],np.sqrt(a/np.pi),np.percentile(top[sl][q],90)])
out=np.array(out);print('trees',len(out),'r',np.percentile(out[:,2],[10,50,90]).round(1),'h',np.percentile(out[:,3],[10,50,90]).round(1),round(time.time()-t0,1),'s')
open_=gar&(bld<1);print('garden ground under trees %.0f%%'%(100*T[open_].mean()))
for g in D['g']:
    q=(raster([(1,poly(g['p']))])>0)&(bld<1)
    print('%-34s %3.0f%% tall %3.0f%%  n/m2 %.1f'%(g['n'][:34],100*T[q].mean(),100*(top>3)[q].mean(),n[q].mean()))
# keep the trees within about 60 m of a garden and store them in the page data as decimetres
P=[poly(g['p']) for g in D['g']]
near=[q for q in out if min(np.hypot(*(np.r_[p,(p+np.roll(p,1,0))/2]-q[:2]).T).min() for p in P)<62]
D['t']=[int(v) for v in np.round(np.array(near)*10).ravel()];json.dump(D,open('src/data.json','w'),separators=(',',':'),ensure_ascii=False);print('kept',len(near))
