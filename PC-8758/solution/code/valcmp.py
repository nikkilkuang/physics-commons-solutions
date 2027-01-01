# compare naive reference runs (data/log/nv_*.err) with the bit-packed data at the same D, m, p, L
import glob,re,sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
from vel import vel
G={}
for f in sorted(glob.glob('./data/log/nv_*.err')):
    for l in open(f):
        r=re.search(r'naive p=(\d)/8 D=(\d) m=(\d) L=(\d+) scheme=0 n=(\d+) w2=(\S+)\((\S+)\) w3=(\S+) w4=(\S+) P1=(\S+)\((\S+)\) v=(\S+)',l)
        if r: G.setdefault(tuple(r.group(i) for i in (2,3,1,4)),[]).append([float(r.group(i)) for i in (6,7,10,11,12,8,9)])
pid={'2':'p1','4':'','6':'p3','7':'p7'}
for (D,m,p,L),v in G.items():
    v=np.array(v); w=1/v[:,1]**2; w2,e2=(v[:,0]*w).sum()/w.sum(),w.sum()**-.5; w=1/v[:,3]**2; P,eP=(v[:,2]*w).sum()/w.sum(),w.sum()**-.5; vn=v[:,4].mean()
    l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}{pid[p]}_L{L}_*.bin')
    if not len(B): print(D,m,p,L,'no packed data yet, naive w2=%.5f(%.5f)'%(w2,e2)); continue
    mu,e=mean_err(B,W); i=c.index('w2'); j=c.index('P'+'.'.join(['1']+['0']*(int(D)-1))); vp=vel(int(D),m+pid[p],int(L))
    print(f'd={D} m={m} p={p}/8 L={L}: w2 naive {w2:.5f}({e2:.5f}) packed {mu[i]:.5f}({e[i]:.5f}) dev {(w2-mu[i])/np.hypot(e2,e[i]):+.1f}s | P1 naive {P:.6f}({eP:.6f}) packed {mu[j]:.6f}({e[j]:.6f}) dev {(P-mu[j])/np.hypot(eP,e[j]):+.1f}s | w3 {v[:,5].mean():.4f} vs {mu[c.index("w3")]:.4f} w4 {v[:,6].mean():.4f} vs {mu[c.index("w4")]:.4f} | v {vn:.6f} vs {vp[0]:.6f}')
