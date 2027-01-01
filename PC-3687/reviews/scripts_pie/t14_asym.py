"""Zeros with bounded s over D for huge T; branch points; PIE ratio; behaviour near Im t=1/4."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
import lib_as as A, numpy as np, math, cmath
from multiprocessing import Pool
A.c1=2.1667j
def branch_all(which,k0,ymax=0.45):
    """all solutions of F=F_s=0 with x in [-0.2,2.2), |Im x|<ymax (Im>=0)"""
    rng=np.random.default_rng(5); n=1500
    Lam=math.log(2*k0)
    x=rng.uniform(-0.2,2.2,n)+1j*rng.uniform(-0.02,ymax+0.05,n); s=rng.uniform(-0.55,0.45,n)-1j*rng.uniform(-0.1,ymax+0.1,n)
    h=1e-4
    F=lambda s,x:A.Fval(which,s,k0,x)
    with np.errstate(all='ignore'):
        for _ in range(60):
            f=F(s,x); fp=F(s+h,x); fm=F(s-h,x); fs=(fp-fm)/(2*h); fss=(fp-2*f+fm)/h**2
            ft=(F(s,x+h)-F(s,x-h))/(2*h); fst=(F(s+h,x+h)-F(s-h,x+h)-F(s+h,x-h)+F(s-h,x-h))/(4*h*h)
            det=fs*fst-ft*fss; ds=(-f*fst+ft*fs)/det; dx=(-fs*fs+fss*f)/det
            a=np.abs(ds)+np.abs(dx); sc=np.minimum(1,0.05/a); s=s+ds*sc; x=x+dx*sc
    ok=(a<1e-6)&(np.abs(x.imag)<ymax)&(x.real>-0.2)&(x.real<2.2)&(np.abs(s.imag)<1)&(s.real>-1)&(s.real<0.8)
    out=[]
    for z,y in zip(s[ok],x[ok]):
        if y.imag<-1e-7: z,y=z.conjugate(),y.conjugate()
        if all(abs(z-q[0])+abs(y-q[1])>1e-4 for q in out): out.append((complex(z),complex(y)))
    return sorted(out,key=lambda q:(round(q[1].imag,5),q[1].real))
def scan(a):
    which,k0,seed,nt=a; rng=np.random.default_rng(seed); Lam=math.log(2*k0)
    x=rng.uniform(0,2,nt)+1j*np.where(rng.uniform(size=nt)<0.5,rng.uniform(0,0.25,nt),0.25-10**rng.uniform(-6,-1.5,nt))
    G=np.array([complex(a,b) for a in np.linspace(-0.75,0.5,7) for b in np.linspace(-1.0,0.5,8)])
    S=np.repeat(G[None,:],nt,0); X=np.repeat(x[:,None],len(G),1)
    with np.errstate(all='ignore'):
        s,fp,e=A.newton_s(which,S.ravel(),k0,X.ravel())
    s=s.reshape(S.shape);fp=fp.reshape(S.shape);e=e.reshape(S.shape); rec=[]
    for i in range(nt):
        seen=[]
        for z,d,er in zip(s[i],fp[i],e[i]):
            if er<1e-8 and -1<z.real<0.7 and abs(z.imag)<1.3 and all(abs(z-q)>1e-6 for q in seen): seen.append(z); rec.append((x[i],z,d))
    return rec
if __name__=="__main__":
    for which in ('I','II'):
        for k0 in (10**4,10**6,10**8,10**10,10**12):
            Lam=math.log(2*k0); br=branch_all(which,k0)
            with Pool(6) as p: R=[r for q in p.map(scan,[(which,k0,sd,140) for sd in range(12)]) for r in q]
            sw=[]
            for x,z,d in R:
                # distance to branch points that are close also in s ( |s-s*| <= 6 sqrt(|t-t*|/Lam)+... ) -> use nearest over all, plus sheet test
                dist=min([1.0]+[abs(x-b[1]) for b in br if abs(z-b[0])<0.02+4*math.sqrt(abs(x-b[1])/Lam)]+[abs(x-b[1].conjugate()) for b in br if abs(z-b[0].conjugate())<0.02+4*math.sqrt(abs(x-b[1])/Lam)])
                sw.append((abs(d)*math.sqrt(dist),abs(d),dist,x,z))
            m=max(sw); far=[q for q in sw if q[2]>0.05]; mf=max(far,key=lambda q:q[1])
            print(f"M_{which} T={k0:.0e} Lam={Lam:.2f} pi/Lam={math.pi/Lam:.4f}: branch pts (x=t-k0,Im>=0): "+", ".join(f"{b[1].real:.4f}{'' if abs(b[1].imag)<1e-7 else '+%.4fi'%b[1].imag}(s={b[0].real:.3f})" for b in br[:7]))
            print(f"      germs {len(sw)}: max |f'|min(1,dist)^1/2={m[0]:.3f} (|f'|={m[1]:.2f}, dist={m[2]:.1e}, x={m[3]:.4f}); max|f'|={max(q[1] for q in sw):.1f}; max|f'| at dist>0.05: {mf[1]:.3f} (s={mf[4]:.3f})",flush=True)
