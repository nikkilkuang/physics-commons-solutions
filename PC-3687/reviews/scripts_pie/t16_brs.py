import numpy as np
import lib_as as A
def brs(which,k0,n=700,ymax=0.40,seed=5):
    rng=np.random.default_rng(seed)
    x=rng.uniform(-1.2,1.2,n)+1j*rng.uniform(-0.02,ymax+0.03,n); s=rng.uniform(-0.45,0.3,n)-1j*rng.uniform(-0.05,ymax+0.05,n); h=1e-4
    F=lambda s,x:A.Fval(which,s,k0,x)
    with np.errstate(all='ignore'):
        for _ in range(45):
            f=F(s,x); fp=F(s+h,x); fm=F(s-h,x); fs=(fp-fm)/(2*h); fss=(fp-2*f+fm)/h**2
            ft=(F(s,x+h)-F(s,x-h))/(2*h); fst=(F(s+h,x+h)-F(s-h,x+h)-F(s+h,x-h)+F(s-h,x-h))/(4*h*h)
            det=fs*fst-ft*fss; ds=(-f*fst+ft*fs)/det; dx=(-fs*fs+fss*f)/det
            a=np.abs(ds)+np.abs(dx); sc=np.minimum(1,0.06/a); s=s+ds*sc; x=x+dx*sc
    ok=(a<1e-6)&(np.abs(x.imag)<ymax)&(abs(x.real)<1.2)&(np.abs(s)<1)
    out=[]
    for z,y in zip(s[ok],x[ok]):
        if y.imag<-1e-7: z,y=z.conjugate(),y.conjugate()
        if all(abs(z-q[0])+abs(y-q[1])>1e-4 for q in out): out.append((complex(z),complex(y)))
    return sorted(out,key=lambda q:(q[1].real,q[1].imag))
