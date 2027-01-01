import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import branch,F,newton,fl
import cmath,math
for which,k,s0,t0,rad in (('II',73,-0.257+0.059j,73.0361+0.0075j,0.004),('II',7,-0.351+0.162j,7.1247+0.1178j,0.05),('II',31,-0.276-0.119j,31.0749+0.0496j,0.03),('II',20,-0.359,20.4901,0.03)):
    prec=500+3*k; r=branch(which,s0,t0,prec)
    s,t=r; ctx.prec=prec; N=F(which); h=acb(arb(2)**-60); S=C(s);T=C(t)
    v=N(S,T); ns=(N(S+h,T)-N(S-h,T))/(2*h); nss=(N(S+h,T)-2*v+N(S-h,T))/(h*h); nt=(N(S,T+h)-N(S,T-h))/(2*h)
    # follow both local zeros around |t-t*|=rad
    q=-2*complex(fl(nt/nss)); start=[]
    for sg in (1,-1):
        z,fp,ok=newton(N,C(s+sg*cmath.sqrt(q*rad)),C(t+rad)); start.append(fl(z))
    end=[]
    for z0 in start:
        z=C(z0)
        for i in range(1,201):
            z,fp,ok=newton(N,z,C(t+rad*cmath.exp(2j*math.pi*i/200)))
        end.append(fl(z))
    inD=(t.real>0.5 and abs(t.imag)<0.25 and abs(t.imag)+0>=0)
    print(f"M_{which}: t*={t:.7f} s*={s:.6f} in D: {inD}; |N/N_ss|={float(abs(v/nss).mid()):.1e} |N_s/N_ss|={float(abs(ns/nss).mid()):.1e}; circle radius {rad}: start {start[0]:.5f},{start[1]:.5f} -> after one turn {end[0]:.5f},{end[1]:.5f}  swapped: {abs(end[0]-start[1])<1e-9 and abs(end[1]-start[0])<1e-9};  log(2Re t)={math.log(2*t.real):.2f} (4pi={4*math.pi:.2f})")
