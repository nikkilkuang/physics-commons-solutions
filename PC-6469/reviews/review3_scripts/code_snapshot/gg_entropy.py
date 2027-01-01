#!/usr/bin/env python3
"""Leading microcanonical entropy S*_Kerr of the Kerr-AdS5 / Grey Galaxy phases (G5=1, unit AdS radius).

Kerr-AdS5 charges: arXiv:2412.06904 eq. (2.26). Phases: its Sec. 3.
  0 BH   : Kerr-AdS5 hole with |Omega_i| <= 1
  1 GG   : hole with Omega_1 = 1 (r_+^2 = a), |Omega_2| <= 1, plus gas with E = J1
  2 GG   : hole with Omega_1 = Omega_2 = 1 (a = b = r_+^2), plus gas with E = J1 + J2
sstar_d(d,J1,J2) takes d=E-|J1|-|J2| directly, so nothing is lost to cancellation when E ~ J >> d.
With eta=1-a, zeta=1-b:  E-J1-J2 = pi m (3+a+b-ab)/(4 Xi_a Xi_b (1+a)(1+b)),  Xi_a=eta(2-eta).
All root finding is vectorised bisection in logarithmic variables.
"""
import numpy as np
pi=np.pi

def kerr(r,a,b,ea=None,eb=None):
    """charges of Kerr-AdS5: returns E,J1,J2,S,T,O1,O2 (ea=1-|a|, eb=1-|b| may be passed for accuracy)"""
    ea=1-np.abs(a) if ea is None else ea; eb=1-np.abs(b) if eb is None else eb
    Xa,Xb=ea*(2-ea),eb*(2-eb); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2)
    S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*Xa*Xb*r)
    T=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))/(2*pi)-1/(2*pi*r)
    return E,J1,J2,S,T,a*(1+r*r)/(r*r+a*a),b*(1+r*r)/(r*r+b*b)

def delta(r,ea,eb):
    """E-|J1|-|J2| without cancellation, |a|=1-ea, |b|=1-eb"""
    a,b=1-ea,1-eb; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    return pi*m*(3+a+b-a*b)/(4*ea*(2-ea)*eb*(2-eb)*(1+a)*(1+b))

def seed11(d):
    """(a,1-a) of the a=b=r_+^2 hole with E-J1-J2 = pi a(3-a)/(8(1-a)^2) = d"""
    k=8*d/pi; q=np.sqrt(9+8*k); a=2*k/((3+2*k)+q)       # (1+k)a^2-(3+2k)a+k=0
    ea=(q-1)/(2*(1+k)); return a,ea                      # 1-a=(q-1)/(2(1+k))

def seed1_b0(d):
    """(a,1-a,S) of the b=0, r_+^2=a hole with E-J1 = pi a(3+a)/(8(1-a)) = d"""
    k=8*d/pi; q=np.sqrt((3+k)**2+4*k); a=2*k/((3+k)+q); ea=8/((5+k)+q)   # a^2+(3+k)a-k=0 ; e=1-a: e^2-(5+k)e+4=0
    return a,ea,pi**2*a**1.5/(2*ea)

LO=-80.0
def _eb_of(a,ea,J2,n=70):
    """1-b from J2 = pi b(1+a)(a+b^2)/(4(1-a)(1-b^2)^2), monotonic in b"""
    lo=np.full_like(a,LO); hi=np.zeros_like(a); c=4*ea*J2/(pi*(1+a))
    for _ in range(n):
        mid=(lo+hi)/2; e=np.exp(mid); b=-np.expm1(mid); up=b*(a+b*b)>c*(e*(2-e))**2
        lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    return np.exp((lo+hi)/2)

def _state(S,J1,J2,n=70):
    """r, 1-a, 1-b of the hole with given S,J1,J2:  A=(r^2+a^2)/Xi_a solves A^2-(r^2-1)A-r^2(1+k)=0, k=(2 pi J1/S)^2, AB=2rS/pi^2"""
    k1=(2*pi*J1/S)**2; k2=(2*pi*J2/S)**2; lo=np.full_like(S,-40.); hi=np.full_like(S,40.)
    def AB(y):
        q=y-1; A=np.sqrt(q*q+4*y*(1+k1)); B=np.sqrt(q*q+4*y*(1+k2))
        A=np.where(q>0,(q+A)/2,2*y*(1+k1)/(A-q)); B=np.where(q>0,(q+B)/2,2*y*(1+k2)/(B-q)); return A,B
    for _ in range(n):
        mid=(lo+hi)/2; r=np.exp(mid); A,B=AB(r*r); up=A*B/r>2*S/pi**2
        hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    r=np.exp((lo+hi)/2); y=r*r; A,B=AB(y); Xa,Xb=(1+y)/(1+A),(1+y)/(1+B)
    return r,Xa/(1+np.sqrt(np.maximum(1-Xa,0))),Xb/(1+np.sqrt(np.maximum(1-Xb,0)))

def _bh(d,J1,J2,n=90):
    """hole with given d,J1,J2 on the T>0 branch: bisection in log S"""
    lo=np.full_like(d,-45.); hi=np.full_like(d,75.)
    def ev(L):
        r,ea,eb=_state(np.exp(L),J1,J2); a,b=1-ea,1-eb
        T=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))/(2*pi)-1/(2*pi*r); return delta(r,ea,eb),T,r,ea,eb
    for _ in range(n):
        mid=(lo+hi)/2; dd,T,r,ea,eb=ev(mid); up=(dd>d)&(T>0); hi=np.where(up,mid,hi); lo=np.where(up,lo,mid)
    L=(lo+hi)/2; dd,T,r,ea,eb=ev(L); return np.exp(L),r,ea,eb,np.abs(dd-d)<1e-6*d

def sstar_d(d,J1,J2,full=False):
    """S*_Kerr as a function of d=E-|J1|-|J2| and J1,J2; optionally the phase label and the hole (r_+,1-a,1-b)"""
    d,J1,J2=[x.astype(float).copy() for x in np.broadcast_arrays(*[np.atleast_1d(np.asarray(x,float)) for x in (d,J1,J2)])]
    J1,J2=np.abs(J1),np.abs(J2); j1,j2=np.maximum(J1,J2),np.minimum(J1,J2)
    S=np.full(d.shape,np.nan); ph=np.full(d.shape,-1); seed=np.full(d.shape+(3,),np.nan); good=d>0
    a4,e4=seed11(np.where(good,d,1.0)); is4=good&(j2>=pi*a4**2/(4*e4**3))
    S=np.where(is4,pi**2*a4**1.5/(2*e4**2),S); ph=np.where(is4,2,ph); seed[is4]=np.stack([np.sqrt(a4),e4,e4],-1)[is4]
    rest=good&~is4
    if rest.any():
        dl,x1,x2=d[rest],j1[rest],j2[rest]
        lo=np.full_like(dl,LO); hi=np.full_like(dl,-1e-14)      # log(1-a); d grows with a at fixed J_b
        for _ in range(70):
            mid=(lo+hi)/2; ea=np.exp(mid); a=-np.expm1(mid); eb=_eb_of(a,ea,x2); up=delta(np.sqrt(a),ea,eb)>dl
            lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
        mid=(lo+hi)/2; ea=np.exp(mid); a=-np.expm1(mid); eb=_eb_of(a,ea,x2); b=1-eb; Xb=eb*(2-eb)
        Ja=pi*a*(a+b*b)/(4*ea**2*Xb); is2=x1>=Ja*(1-1e-12)
        s=pi**2*np.sqrt(a)*(a+b*b)/(2*ea*Xb); p=np.where(is2,1,0); sd=np.stack([np.sqrt(a),ea,eb],-1)
        k=~is2
        if k.any():
            sb,r,ea2,eb2,ok=_bh(dl[k],x1[k],x2[k]); s[k]=np.where(ok,sb,np.nan); sd[k]=np.stack([r,ea2,eb2],-1)
        S[rest]=s; ph[rest]=p; seed[rest]=sd
    return (S,ph,seed) if full else S

def sstar(E,J1,J2,full=False):
    return sstar_d(np.asarray(E,float)-np.abs(J1)-np.abs(J2),J1,J2,full)

if __name__=='__main__':
    rng=np.random.default_rng(0)
    n=6000; r=10**rng.uniform(-2.5,2.0,n); ea=10**rng.uniform(-6,0,n); eb=10**rng.uniform(-6,0,n); ea,eb=np.minimum(ea,eb),np.maximum(ea,eb)
    E,J1,J2,S,T,O1,O2=kerr(r,1-ea,1-eb,ea,eb); d=delta(r,ea,eb); far=(np.abs(J1)+np.abs(J2))<1e6*d
    print('closed form of E-J1-J2: max rel err %.1e'%np.max(np.abs((E-J1-J2)/d-1)[far]))
    k=(T>0)&(O1<=1); s,ph,sd=sstar_d(d[k],J1[k],J2[k],True)
    print('|Omega|<=1 holes: n=%d phases'%k.sum(),np.unique(ph),'max rel err S %.1e'%np.nanmax(np.abs(s/S[k]-1)),'nan',np.isnan(s).sum(),' largest S %.1e'%S[k].max())
    k=(T>0)&(O1>1); s,ph,sd=sstar_d(d[k],J1[k],J2[k],True)
    print('Omega_1>1 holes: n=%d, min S*/S_K-1 = %.2e, nan %d'%(k.sum(),np.nanmin(s/S[k])-1,np.isnan(s).sum()),'phases',dict(zip(*np.unique(ph,return_counts=True))))
    # brute force: maximise S over random Kerr holes whose charges differ from q by an element of the gas cone
    N=300000; rr=10**rng.uniform(-1.6,1.4,N); ea=10**rng.uniform(-4,0,N); eb=np.where(rng.uniform(size=N)<.3,ea,10**rng.uniform(-4,0,N))
    Ek,J1k,J2k,Sk,Tk,_,_=kerr(rr,1-ea,1-eb,ea,eb); worst=0; bad=0
    for i in range(150):
        dd=10**rng.uniform(-1.5,2); j2=10**rng.uniform(-2,2); j1=j2+10**rng.uniform(-2,2); e=dd+j1+j2
        ok=(Tk>=0)&(e-Ek>=np.abs(j1-J1k)+np.abs(j2-J2k)); best=Sk[ok].max() if ok.any() else 0; st=sstar_d(dd,j1,j2)[0]
        worst=max(worst,best/st); bad+=best>st*(1+1e-9)
    print('random search over %d holes inside the gas cone, 150 charges: max S_found/S* = %.6f, violations = %d'%(N,worst,bad))
