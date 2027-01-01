"""Independent evaluation: (1) N_I and N_II with python-flint (Arb balls) against the mpmath functions used in the other scripts; (2) the fast double precision formulas (amp2.F_left, F_right) against mpmath;
(3) growth in s at fixed real t (table in Section 7)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import random, numpy as np, mpmath as mp, flint
from flint import acb,arb
from multiprocessing import Pool
from check_formulas import NI as NI_mp, NII as NII_mp
from amp2 import F_left,F_right,sinf,N_ref
flint.ctx.prec=300
def A_(z): z=mp.mpc(z); return acb(arb(str(z.real)),arb(str(z.imag)))
def NIf(s,t):
    q=acb(1)/4; w=s+t; h=acb(1)/2; f=lambda a,b,c: q.hypgeom_2f1(a,b,c,regularized=True)
    return ((s+h)*(t+h)+1)*f(-s,-t,1-w)+3*q*f(1-s,1-t,2-w)
def ff(s): return (1-s).gamma()*acb(1).hypgeom_u(1-s,acb(7)/2)
def bet(s): h=acb(1)/2; return ((1-s*h).digamma()-(h-s*h).digamma())*h
def NIIf(s,t):
    h=acb(1)/2; w=s+t; r=(1-s).rgamma()*(1-t).rgamma()
    return (s+h)*(t+h)*((1-w).rgamma()+r*(bet(s)+bet(t))/4)+r*(ff(s)+ff(t)-ff(-h))/100
def mid(z): return complex(float(z.real.mid()),float(z.imag.mid()))
def one(a):
    s,t=a; S,T=A_(s),A_(t); e=[]
    for F,G in ((NIf,NI_mp),(NIIf,NII_mp)):
        v=F(S,T); u=G(mp.mpc(str(s.real),str(s.imag)),mp.mpc(str(t.real),str(t.imag))); rad=float(v.rad())/abs(mid(v)); e+=[abs(complex(u)/mid(v)-1),rad]
    return e
def fast(a):
    s,t=a; sf=sinf(t); c=complex
    with mp.workdps(30):
        n=N_ref(s,t); w=mp.mpc(s)+mp.mpc(t)
        if s.real<=0.6: r=n*mp.gamma(1-mp.mpc(s))*4/((mp.mpc(t)+0.5)*mp.gamma(mp.mpc(t))); return abs(F_left(np.array([s]),t,sf)[0]/c(r)-1)
        r=mp.pi*n/(mp.gamma(w)*(mp.mpc(s)+0.5)*(mp.mpc(t)+0.5)); return abs(F_right(np.array([s]),t,sf)[0]-c(r))/float(mp.exp(mp.pi*abs(w.imag)))
def regge(a):
    II,t,R=a; m=0; e=1+t if not II else max(1.0,1+t)
    for th in np.linspace(0,np.pi,25):
        s=mp.mpc(R*np.cos(th),R*np.sin(th))
        if abs(s-mp.nint(s.real))<0.25: s=mp.mpc(mp.floor(s.real)+0.5,s.imag)
        with mp.workdps(40):
            N=(NII_mp if II else NI_mp)(s,mp.mpf(t)); v=abs(N*mp.gamma(1-s)*mp.gamma(1-mp.mpf(t))); m=max(m,float(v/mp.mpf(R)**e))
    return m
if __name__=="__main__":
    r=random.Random(11); P=[(complex(r.uniform(-8,9),r.uniform(-3,3)),complex(r.uniform(-3,9),r.uniform(-2,2))) for _ in range(200)]; Q=[(complex(r.uniform(-12,8),r.uniform(-4,4)),complex(r.uniform(0.4,12),r.uniform(-0.3,0.3))) for _ in range(300)]
    TT=(-1.45,-0.8,-0.3,-0.05,0.35,1.6,3.3); RR=(50,200,600)
    with Pool(14) as p:
        a=np.array(p.map(one,P)); b=np.array(p.map(fast,Q)); g=p.map(regge,[(k,t,R) for k in (0,1) for t in TT for R in RR],chunksize=1)
    print("(1) Arb against mpmath at 200 random points: N_I max rel. difference %.1e (max relative ball radius %.1e), N_II %.1e (%.1e)"%tuple(a.max(axis=0)))
    print("(2) fast double precision formulas for N_II at 300 random points: max error %.1e"%b.max())
    print("(3) sup of |M_I|/|s|^(1+t) and |M_II|/|s|^max(1,1+t) over |s|=50,200,600 (0<=arg s<=pi, distance >=1/4 from the poles):")
    for k,nm in ((0,"M_I "),(1,"M_II")): print("   ",nm,"; ".join("t=%g: "%t+", ".join("%.3g"%g[(k*len(TT)+i)*len(RR)+j] for j in range(len(RR))) for i,t in enumerate(TT)))
