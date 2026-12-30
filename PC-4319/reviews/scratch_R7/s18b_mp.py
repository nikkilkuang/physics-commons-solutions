# Lemma 5.1(a), j=0,1,2 at high precision near |z|=4mu for very small m (triangle)
import mpmath as mp
mp.mp.dps=60
def run(m,s):
    P=[[mp.cos(2*mp.pi*k/3),mp.sin(2*mp.pi*k/3),mp.mpf(0)] for k in range(3)]
    sig=2/(2*mp.sqrt(3)); D=mp.cbrt(sig*m); R=s*D; c=sig/R; beta=mp.sqrt(3)/8
    mu=mp.findroot(lambda mu:mu-m*(1-R**2/4)*(1-mu*c)**3/(1+mu*c),m)
    A=1/((1-mu*c)**2*(1+R**2/4)); B=(1-R**2/4)/(1+R**2/4)*(1-mu*c)/(1+mu*c)
    q=[[R*v for v in p] for p in P]
    def e(z):
        x=[q[0][i]+z[i] for i in range(3)]; r2=sum(v*v for v in x); Phi=1+r2/4; N0=(2-Phi)/Phi
        H=[1/(2*mp.sqrt(sum((x[i]-qa[i])**2 for i in range(3)))) for qa in q]; h=sum(H)
        psi=1+mu/(1-mu*c)*h; phi=1-mu/(1+mu*c)*h
        return (N0*phi/psi)**2-(B*(1-mu*H[0])/(1+mu*H[0]))**2, psi**4/Phi**2-A**2*(1+mu*H[0])**4
    out=[mp.mpf(0)]*3
    dirs=[(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(.6,.8,0),(.6,0,.8),(0,-.6,.8),(-.6,.8,0)]
    for k in range(13):
        rh=4*mu*mp.power(2*beta*D/(4*mu),mp.mpf(k)/12)
        for d in dirs:
            z0=[rh*mp.mpf(v) for v in d]; hh=rh*mp.mpf(10)**-12; f0=e(z0)
            for j in range(2):
                out[0]=max(out[0],abs(f0[j])/(D*rh))
            for i in range(3):
                zp=list(z0); zm=list(z0); zp[i]+=hh; zm[i]-=hh; fp,fm=e(zp),e(zm)
                for j in range(2):
                    out[1]=max(out[1],abs(fp[j]-fm[j])/(2*hh)/D); out[2]=max(out[2],abs(fp[j]+fm[j]-2*f0[j])/hh**2*rh/D)
    return [mp.nstr(v,5) for v in out]
for m in ('1e-9','1e-11','1e-13','1e-17'):
    print('m=',m,{s:run(mp.mpf(m),mp.mpf(s)) for s in ('0.5','1','2')})
