# independent plain numpy simulation (d=5) of the time correlation functions of low modes, for comparison with rsos_dyn.c
import numpy as np,sys,time
m=int(sys.argv[1]);L=int(sys.argv[2]);R=int(sys.argv[3]);T=float(sys.argv[4]);seed=int(sys.argv[5]);ev=int(sys.argv[6]);D=5
rng=np.random.default_rng(seed); x=np.indices((L,)*D).sum(0)%2
h=np.zeros((R,)+(L,)*D,np.int16); 
if m==0: h+=x.astype(np.int16)
sub=[(x==0)[None],(x==1)[None]]
def half(q):
    global h
    ok=(rng.random(h.shape,dtype=np.float32)<0.5)&sub[q]
    for a in range(1,D+1):
        for s in (1,-1):
            nb=np.roll(h,s,axis=a)
            ok&=(nb-h==1) if m==0 else (nb-h>=1-m)
    h=h+ok.astype(np.int16)*(2 if m==0 else 1)
import itertools
orb={'1.0.0.0.0':1,'1.1.0.0.0':2,'1.1.1.0.0':3,'2.1.1.0.0':6}; modes={}
for k in itertools.product(range(-2,3),repeat=D):
    a='.'.join(str(c) for c in sorted(map(abs,k),reverse=True))
    if a in orb: modes.setdefault(a,[]).append(k)
idx={a:tuple(np.array([[c%L for c in k] for k in v]).T) for a,v in modes.items()}
t0=time.time(); burn=10*int(L**1.8); [ (half(0),half(1)) for _ in range(burn)]
ser={a:[] for a in orb}
while time.time()-t0<T:
    for _ in range(ev): half(0);half(1)
    f=np.fft.fftn(h.astype(np.float32),axes=range(1,D+1))/L**D
    for a in orb: ser[a].append(f[(slice(None),)+idx[a]])
lags=[0,1,2,3,4,6,8,12,16,20,24,32,40]
print('m',m,'L',L,'R',R,'measurements',len(ser['1.0.0.0.0']),'time',round(time.time()-t0))
for a in orb:
    s=np.array(ser[a]); n=len(s); B=8; out=[]
    c=np.array([[ (s[j:][b*(n-j)//B:(b+1)*(n-j)//B].conj()*s[:n-j][b*(n-j)//B:(b+1)*(n-j)//B]).real.mean((0,2)) for b in range(B)] for j in lags]) # lag,block,replica
    c=c.reshape(len(lags),-1); K=c.shape[1]; tot=c.mean(1); jk=(tot[:,None]*K-c)/(K-1); r=jk/jk[0]; e=np.sqrt((K-1)*((r-r.mean(1,keepdims=True))**2).mean(1)); eP=c[0].std(ddof=1)/np.sqrt(K)
    print(a,'P %.6f(%.6f)'%(tot[0],eP),' '.join('%d:%.4f(%.4f)'%(l,v,q) for l,v,q in zip(lags[1:],(tot/tot[0])[1:],e[1:])))
