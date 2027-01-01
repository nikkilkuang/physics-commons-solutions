"""Ball-arithmetic certificates (Arb): for k=6..40 a rational t_a in (-1,-1/2) and rational points a<s1<s2<b with
   N_A(a')N_A(a'')<0 brackets of sigma_k, sigma_{k+1}; F(s1)>0>F(s2) with s1<s2 in I_k. With (2.14),(alpha) this proves
   a multiple zero t_k^* in (t_a,-1/2) for this k.  Also a Krawczyk test for the double zero near (9.62791,-0.5849267) of (N_I, d_s N_I), derivatives from termwise Taylor jets."""
import time, numpy as np
from mylib import *
from flint import arb, acb, fmpq
t0=time.time(); setprec(260)
def q(x,den=2**40): return acb(arb(fmpq(int(round(x*den)),den)))
def NAl(s,t): return Q.hypgeom_2f1(-s,-t,1-s-t,regularized=True)
def NBl(s,t): return acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)
def sgn(z):
    r=z.real
    if r>0: return 1
    if r<0: return -1
    return 0
half=acb(1)/2
def Fs(s,t):
    a=NAl(s,t); b=NBl(s,t); return ((s+half)*(t+half)+1)+b/a
good=[]
for k in range(4,41):
    found=None
    for r in np.linspace(1.0/(k+4.5),1.0/(k-0.7),160):
        t=q(-0.5-r)
        # brackets of sigma_k, sigma_{k+1}
        e=0.12; tt=-0.5-r
        br=[(q(k-tt-e),q(k-tt+e)),(q(k+1-tt-e),q(k+1-tt+e))]
        if sgn(NAl(br[0][0],t))*sgn(NAl(br[0][1],t))!=-1 or sgn(NAl(br[1][0],t))*sgn(NAl(br[1][1],t))!=-1: continue
        lo=k-tt+e; hi=k+1-tt-e
        xs=[lo+(hi-lo)*i/14 for i in range(15)]; sg=[sgn(Fs(q(x),t)) for x in xs]
        p=[i for i in range(15) if sg[i]==1]; m=[i for i in range(15) if sg[i]==-1]
        if p and m and p[0]<m[-1]: found=(tt,xs[p[0]],xs[m[-1]]); break
    good.append((k,found is not None)); 
print("certified sign pattern (-inf,+,-,+inf) in I_k for some t_a:",[k for k,g in good if g]," not found on this coarse grid:",[k for k,g in good if not g])
print("time",time.time()-t0,flush=True)
# certified double zero
from flint import arb_mat
# termwise differentiation of the series via acb_series in s and in t separately plus mixed by finite sum
from flint import acb_series
def NI_series(s0,t0,ds,dt,n):
    """Taylor coefficients in x of N_I(s0+ds*x, t0+dt*x) up to x^(n-1), own summation, 260 terms (the omitted tail is < 4^-200 and is NOT included in the balls)"""
    ctx.cap=n
    x=acb_series([0,1],prec=n); one=acb_series([1],prec=n)
    s=acb_series([s0,ds],prec=n); t=acb_series([t0,dt],prec=n)
    def reg(a,b,c):
        tot=acb_series([0],prec=n); p=one
        rg=(c.rgamma() if hasattr(c,'rgamma') else None)
        N=260
        for m in range(N):
            tot=tot+p*((c+m).rgamma()); p=p*(a+m)*(b+m)*acb(fmpq(1,4*(m+1)))
        return tot
    na=reg(-s,-t,1-s-t); nb=reg(1-s,1-t,2-s-t)*acb(fmpq(3,4))
    r=((s+half)*(t+half)+1)*na+nb
    return [r[i] for i in range(n)]
s0,t0_=acb("9.6279099641195840"),acb("-0.58492673992774040")
def J(s,t):
    a=NI_series(s,t,acb(1),acb(0),4); b=NI_series(s,t,acb(0),acb(1),3); c_=NI_series(s,t,acb(1),acb(1),3)
    f,fs,fss=a[0],a[1],2*a[2]; ft=b[1]; ftt=2*b[2]; fst=(2*c_[2]-fss-ftt)/2
    return f,fs,ft,fss,fst
for _ in range(6):
    f,fs,ft,fss,fst=J(s0,t0_); det=fs*fst-ft*fss; ds=(f*fst-ft*fs)/det; dt=(fs*fs-f*fss)/det
    s0=acb((s0-ds).real.mid()); t0_=acb((t0_-dt).real.mid())
# Krawczyk on box of radius eps
eps=arb(10)**(-12); S=acb(arb(s0.real.mid(),eps)); T=acb(arb(t0_.real.mid(),eps))
f,fs,ft,fss,fst=J(s0,t0_); f_,fs_,ft_,fss_,fst_=J(S,T)
A=arb_mat([[fs.real.mid(),ft.real.mid()],[fss.real.mid(),fst.real.mid()]]).inv(); A=arb_mat([[A[i,j].mid() for j in range(2)] for i in range(2)])
B=arb_mat([[fs_.real,ft_.real],[fss_.real,fst_.real]]); R=arb_mat([[1,0],[0,1]])-A*B
v=A*arb_mat([[f.real],[fs.real]]); z=arb_mat([[arb(0,eps)],[arb(0,eps)]]); K=arb_mat([[-v[0,0]],[-v[1,0]]])+R*z
ok=all(bool(abs(K[i,0])<eps) for i in range(2))
print("Krawczyk: s0=%s t0=%s ; |K| < eps=1e-12: %s  (radii %.1e %.1e)"%(s0.real.str(18,radius=False),t0_.real.str(18,radius=False),ok,float(abs(K[0,0]).upper()),float(abs(K[1,0]).upper())))
print("   N_ss != 0 on the box: %s, N_t != 0 on the box: %s  (series truncated at 260 terms: tail < 4^-200, not included in the balls)"%(not fss_.real.contains(0),not ft_.real.contains(0)))
print("time",time.time()-t0)
