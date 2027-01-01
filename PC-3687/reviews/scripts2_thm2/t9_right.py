# zeros with 0.25<=Re s<=10.3, |Im s|<=4 for t in D' (exact N_II, flint), speeds, distance of w=s+t from Z
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, time, cmath, math
import lib2
from lib2 import *
ctx.prec=110
class NN:
    def __init__(self,t):
        self.t=A(t); self.gt=rg(self.t); self.bt=beta(self.t)*self.gt; self.ut=Uf(self.t); self.f0=fmh()
    def __call__(self,s):
        s=A(s); gs=rg(s)
        return (s+HALF)*(self.t+HALF)*((1-s-self.t).rgamma()+(gs*beta(s)*self.gt+gs*self.bt)/4)+(Uf(s)*self.gt+self.ut*gs-self.f0*gs*self.gt)/100
def cnt(F,x0,x1,y0,y1,st):
    m=lambda a,b: np.linspace(a,b,max(3,int(abs(b-a)/st)+2))
    B=np.concatenate((m(x0,x1)+1j*y0, x1+1j*m(y0,y1)[1:], m(x1,x0)[1:]+1j*y1, x0+1j*m(y1,y0)[1:]))
    v=[F(z) for z in B]; d=np.array([cmath.phase(complex(b/a)) for a,b in zip(v[:-1],v[1:])]); return d.sum()/(2*np.pi),np.abs(d).max()
def newt(F,s):
    s=A(s); h=acb(1e-10)
    for _ in range(40):
        d=F(s)*2*h/(F(s+h)-F(s-h)); c=complex(d)
        if abs(c)>0.1: d=d*(0.1/abs(c))
        s=s-d; s=acb(s.real.mid(),s.imag.mid())
        if abs(c)<1e-14: break
    return complex(s)
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); tot=0; mxs=0; mxd=0; w1=0; n=0
    while time.time()-t0<45:
        T=rng.uniform(7/16,float(sys.argv[2])); t=complex(T,rng.choice([0,1,1])*rng.uniform(-5/16,5/16)); 
        if abs(t-round(t.real))<1e-3: continue
        F=NN(t); X0=0.2613;X1=10.27+0.31*rng.uniform(); 
        N,mx=cnt(F,X0,X1,-4,4,0.1)
        # seeds: lattice s=k-t plus a coarse grid
        zs=[]
        seeds=[k-t+d for k in range(int(T),int(T)+13) for d in (0,-0.15,0.15)]+[complex(a,b) for a in np.arange(0.4,2.5,0.5) for b in (-1,-.4,.4,1)]
        for s in seeds:
            if not (X0-.3<s.real<X1+.3): continue
            try: z=newt(F,s)
            except Exception: continue
            if X0<z.real<X1 and abs(z.imag)<4 and abs(complex(F(z)))<1e-9*abs(complex(F(z+0.05)))+1e-300 and all(abs(z-q)>1e-7 for q in zs): zs.append(z)
        ok=(len(zs)==round(N)); n+=1; tot+=len(zs)
        e=1e-6; Fp=NN(t+e);Fm=NN(t-e)
        for z in zs:
            ps=(F(A(z)+e)-F(A(z)-e)); pt=(Fp(z)-Fm(z)); v=abs(complex(pt/ps)); w=z+t
            if v>mxs: mxs=v; at=(t,z)
            mxd=max(mxd,abs(w-round(w.real)))
        if not ok: print("  count mismatch t=%s N=%.2f found %d (max step %.2f)"%(t,N,len(zs),mx)); w1+=1
    print("seed %s: %d t-values, %d zeros with Re s>0.26, max|f'|=%.3f at t=%s s=%s, max dist(w,Z)=%.3f, mismatches %d"%(sys.argv[1],n,tot,mxs,np.round(at[0],4),np.round(at[1],4),mxd,w1))
