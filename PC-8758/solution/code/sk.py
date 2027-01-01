# S(k) local exponents from orbit-averaged mode powers: 2 alpha_eff(k) = -dlnS/dlnk - d between |n| bins
import sys,numpy as np
sys.path.insert(0,'./src'); from rd import read
def orbits(cols): return [(i,tuple(int(x) for x in c[1:].split('.'))) for i,c in enumerate(cols) if c.startswith('P')]
def mult(n):
    from math import factorial
    from collections import Counter
    d=len(n); r=factorial(d)
    for v in Counter(n).values(): r//=factorial(v)
    return r*2**sum(1 for x in n if x)
def sk(fn,edges=(0.9,1.3,1.8,2.3,2.9,3.6,4.5,5.7,7.2,8.01)):
    d,c,a=read(fn); L=int(d['L']); D=int(d['D']); o=orbits(c); idx=[i for i,_ in o]; n=np.array([v for _,v in o]); w=np.array([mult(v) for _,v in o],float)
    nn=np.sqrt((n**2).sum(1)); x=a[:,:,idx]; T=x.shape[0]; nb=min(16,T); y=x[:T//nb*nb].reshape(nb,-1,x.shape[1],len(idx)).mean(1).reshape(-1,len(idx)) if x.shape[1]<8 else x.mean(0)
    out=[]
    for lo,hi in zip(edges[:-1],edges[1:]):
        s=(nn>=lo)&(nn<hi); lk=np.log(2*np.pi*nn[s]/L); f=lambda z: ((np.log(z[s])+ (D+0.45)*lk)*w[s]).sum()/w[s].sum() # flattened log S averaged over the bin
        m=f(y.mean(0)); jk=np.array([f((y.sum(0)-y[j])/(len(y)-1)) for j in range(len(y))]); e=np.sqrt((len(y)-1)/len(y)*((jk-jk.mean())**2).sum())
        out.append((np.exp((lk*w[s]).sum()/w[s].sum()),m,e))
    return d,np.array(out),D
if __name__=='__main__':
    for fn in sys.argv[1:]:
        d,o,D=sk(fn); g=[]
        for i in range(len(o)-1):
            dk=np.log(o[i+1,0]/o[i,0]); g.append('k=%.2f: %.3f(%.3f)'%(np.sqrt(o[i,0]*o[i+1,0]),0.45-(o[i+1,1]-o[i,1])/dk,np.hypot(o[i,2],o[i+1,2])/dk))
        print(fn.split('/')[-1],'2alpha_eff:',' '.join(g))
