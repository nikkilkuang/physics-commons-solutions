import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import newton,F,fl,mid
from t10_count import seg
from multiprocessing import Pool
import math,cmath
# (A) Step 2: |N/(X_1 [(s+1/2)(t+1/2)]) - 1| on Re w=-(T-1) and further left
print("(A) sup |N/(X_1 ...)-1| on Re w = -(T-1)-{0,1,5}, |Im t|<=1/4:")
for T in (2,3,5,20,100):
    ctx.prec=500+8*T; m1=m2=0
    for y in (0,0.25):
        for d in (0,1,5):
            for iw in (0,0.5,2,T/2,T,3*T):
                for fr in (0.0,0.37):
                    t=acb(arb(T+fr),arb(y)); w=acb(arb(-(T+fr-1)-d),arb(iw)); s=w-t
                    X=(1-w).rgamma()
                    m1=max(m1,float((abs(NI(s,t)/X-1)).mid())); m2=max(m2,float((abs(NII(s,t)/(X*(s+fmpq(1,2))*(t+fmpq(1,2)))-1)).mid()))
    print(f"   T={T}: I {m1:.4f}  II {m2:.4f}   (bound of the proof for I: {0.25*2/3*float((arb.pi()).sqrt()/2*arb(T).gamma()/(arb(T)+arb(1)/2).gamma()):.4f})")
# (B) left edge of D, large |s|
if __name__=="__main__":
    for which in ('I','II'):
        t=complex(0.52,0.24); c=[complex(-25,-70),complex(60.0,-70),complex(60.0,70),complex(-25,70),complex(-25,-70)]
        jobs=[(which,t,a+(b-a)*i/12,a+(b-a)*(i+1)/12,700,0.35) for a,b in zip(c[:-1],c[1:]) for i in range(12)]
        with Pool(6) as p: tot=sum(p.map(seg,jobs,chunksize=1))
        ctx.prec=400; N=F(which); zs=[];mf=0
        for k in range(1,75):
            z,fp,ok=newton(N,C(k-t),C(t)); z=fl(z)
            if ok and abs(z+t-k)<0.5 and z.real<60: zs.append((z,fl(fp))); mf=max(mf,abs(fl(fp)+1))
        print(f"(B) M_{which} t={t}: winding number on [-25,60]x[-70,70]: {tot/2/math.pi:.5f}; zeros with w near k found: {len(zs)}; max|f'+1|={mf:.3f}")
    # (C) which zero functions collide at the real branch point near k
    print("(C) follow the zero functions f_k (s=1 at t=k-1) and the excess zero up to just before t*:")
    for which,k,ts in (('I',5,5.174054),('I',21,20.997565),('I',101,100.945420),('II',101,100.907692)):
        ctx.prec=500+2*k; N=F(which); H=arb(ts)-arb(k-1)
        def go(s,t0,t1,m=400):
            z=C(s)
            for i in range(1,m+1):
                t=arb(t0)+(arb(t1)-arb(t0))*(1-(1-arb(i)/m)**2); z,fp,ok=newton(N,z,acb(t))
            return fl(z),fl(fp)
        a=go(1.0,k-1,ts-1e-4)
        print(f"   M_{which} k={k}: f_k from s=1 at t={k-1} -> s={a[0]:.4f} at t=t*-1e-4 (t*={ts}), f'={a[1]:.2f}")
        # partner = other real zero near s*
        best=[]
        for d in [i*0.01 for i in range(-60,30)]:
            z,fp,ok=newton(N,C(a[0]+d),acb(arb(ts)-arb(10)**-4)); 
            if ok and abs(fl(z).imag)<1e-9 and all(abs(fl(z)-q[0])>1e-7 for q in best): best.append((fl(z),fl(fp)))
        print("      real zeros close by at t*-1e-4:",[f"s={q[0].real:.4f} (f'={q[1].real:.1f})" for q in sorted(best,key=lambda q:-q[0].real) if abs(q[0]-a[0])<0.7])
