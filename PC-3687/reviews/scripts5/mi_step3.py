"""Step 3 of 6.3 on M_I: complex t in U_i.  Own code.  For t on the boundary of the r-neighbourhood of [i,i+1]:
 (a) zeros near the real ones by Newton, displacement from the position at the nearest real point, distance between zeros;
 (b) argument principle for N_I(.,t) on rectangles, to see that no zero with Re s>=2-ish is missed; no double zero."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from mi_thm3b import F,NI,root,deriv,acb,arb,ctx
from multiprocessing import Pool
import cmath,math
def newton(s,t):
    s=acb(s); h=acb(2)**-50
    for _ in range(60):
        f0=F(s,t); d=(F(s+h,t)-F(s-h,t))/(2*h); st=f0/d; s=acb((s-st).mid())
        if abs(complex(st))<1e-25: break
    return s
def count(t,a,b,H,n=1400):         # winding number of F(.,t) along the rectangle [a,b]x[-H,H]
    pts=[]; per=2*(b-a)+4*H; m=int(n)
    for k in range(m):
        x=per*k/m
        if x<b-a: z=complex(a+x,-H)
        elif x<b-a+2*H: z=complex(b,-H+x-(b-a))
        elif x<2*(b-a)+2*H: z=complex(b-(x-(b-a)-2*H),H)
        else: z=complex(a,H-(x-2*(b-a)-2*H))
        pts.append(complex(F(acb(z.real,z.imag),t)))
    tot=0; mx=0
    for k in range(m):
        d=cmath.phase(pts[(k+1)%m]/pts[k]); tot+=d; mx=max(mx,abs(d))
    return tot/(2*math.pi),mx
def job(a):
    i,x,r,ph=a; xr=arb(i)+arb(x); t=acb(xr)+acb(r)*acb(math.cos(ph),math.sin(ph))
    us=[root(j,xr) if 0<x<1 else None for j in range(2,25)]
    if x in (0,1): us=[arb(j) if x==0 else arb(j-1) for j in range(2,25)]
    zs=[newton(u,t) for u in us]; z=[complex(q) for q in zs]
    disp=[abs(z[k]-float(us[k])) for k in range(len(z))]; mg=min(abs(z[k]-z[l]) for k in range(len(z)) for l in range(k))
    c,mx=count(t,z[0].real-0.35,z[-6].real+0.35,1.2)
    inside=sum(1 for q in z if z[0].real-0.35<q.real<z[-6].real+0.35 and abs(q.imag)<1.2)
    return i,x,ph,max(disp),mg,c,inside,mx,max(abs(complex(deriv(q,t))) for q in zs[:12])
if __name__=="__main__":
    r=1/(4*1.0018**2); J=[(i,x,r,ph) for i in (1,2,4) for x in (0,0.25,0.5,0.75,1) for ph in (0.0 if x==1 else math.pi if x==0 else math.pi/2, math.pi/2, math.pi/4 if x==1 else 3*math.pi/4 if x==0 else math.pi/2)]
    J=sorted(set(J))
    with Pool(6) as p: R=p.map(job,J,chunksize=1)
    print("r=%.5f, C*r with C=1.0018: %.5f"%(r,1.0018*r))
    print("max displacement %.5f; min distance of two zeros %.5f; max |f'| at these complex t %.5f"%(max(q[3] for q in R),min(q[4] for q in R),max(q[8] for q in R)))
    print("argument principle counts equal to the number of zeros followed:",all(abs(q[5]-q[6])<1e-6 for q in R)," largest phase step %.2f"%max(q[7] for q in R))
    for q in R[:6]: print(q)
