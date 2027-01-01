"""Referee: f_0 of M_II (table of Section 8) and the growth statements of Section 7, with Arb, formulas from Section 0."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import math, cmath
from arb_checks import *
ctx.prec=400
def M2(s,t): return NII(s,t)            # zeros of N_II and M_II coincide for s<1
def bis(F,a,b,n=130):
    fa=F(a); 
    for _ in range(n):
        m=(a+b)/2; fm=F(m)
        if (fa*fm)<0: b=m
        else: a,fa=m,fm
    return (a+b)/2
import fractions
print("f_0 of M_II:  tau, Arb value, table, (5.5') Arb, table")
tab={"1":(-0.5232,None),"0.5":(-0.5471,None),"0.1":(-0.7151,None),"1e-2":(-2.0395,-2.717),"1e-4":(-13.2465,-15.640),"1e-6":(-35.9306,-39.155),"1e-8":(-69.5399,-73.274),"1e-12":(-168.981,-173.322),"1e-16":(-311.090,-315.785),"1e-24":(-722.861,-727.957)}
for tau,(v,w) in tab.items():
    ctx.prec=900
    T=arb(tau); t=T-arb(1)/2
    F=lambda s: ((acb(s)+H)*acb(T)*((1-acb(s)).gamma()*(1-acb(t)).gamma()*(1-acb(s)-acb(t)).rgamma()+(beta(acb(s))+beta(acb(t)))/4)+(f(acb(s))+f(acb(t))-f(-H))/100).real
    a,b=arb(v)*arb("1.01")-arb("0.02"),arb(v)*arb("0.99")+arb("0.02"); b=min(b,arb("-0.5001"),key=lambda x: float(x))
    assert (F(a)*F(b))<0
    z=bis(F,a,b,60); 
    c=-(( -T.log()+((arb.pi()*arb(1).exp()).sqrt()/(25*beta(acb(t)).real)).log())/2)**2
    print("  %6s  %s  %s   %s  %s"%(tau,z.str(8,radius=False),v,c.str(7,radius=False),w))
ctx.prec=260
print("sup |M_I|/|s|^(1+t), |M_II|/|s|^max(1,1+t) on |s|=R, 0<=arg s<=pi, distance>=1/4 from N:")
for t in (-1.45,-0.5,-0.05,0.35,1.6,3.3):
    o=[]
    for II in (0,1):
        for R in (40.3,160.3,640.3):
            m=0
            for k in range(49):
                th=math.pi*k/48; s=complex(R*math.cos(th),R*math.sin(th)); 
                if s.imag<0.25 and s.real>0 and abs(s-round(s.real))<0.25: s=complex(math.floor(s.real)+0.5,s.imag)
                S=acb(s.real,s.imag); TT=acb(t); g=(1-S).gamma()*(1-TT).gamma(); val=abs((NII if II else NI)(S,TT)*g); e=max(1,1+t) if II else 1+t
                m=max(m,float(val/arb(R)**arb(e)))
            o.append("%.3g"%m)
    print("  t=%5.2f  M_I: %s ;  M_II: %s"%(t,", ".join(o[:3]),", ".join(o[3:])))
