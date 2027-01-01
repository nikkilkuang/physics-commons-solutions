"""(PIE) for M_III: all zeros in a box for t in a strip about [1/2,Tmax]; count by argument principle; quantity |f'|*min(1,gap) (gap = distance to the next zero of N(.,t)).
For square-root branch points |f'|<=C r^(-1/2) uniformly <=> |f'|*gap bounded."""
import os,sys; os.environ["OMP_NUM_THREADS"]="1"
from flint import acb,arb,ctx
from multiprocessing import Pool
import cmath,math
import m3
ctx.dps=30
h=acb(2)**-40
def cN(s,t): return m3.N(s,t)
def newton(s,t,box):
    a,b,Hh=box
    for _ in range(40):
        f=cN(s,t); fp=(cN(s+h,t)-cN(s-h,t))/(2*h)
        try: d=complex(f/fp)
        except Exception: return None
        if d!=d or abs(d)>1e8: return None
        if abs(d)>1.0: d*=1.0/abs(d)
        s=acb((s-acb(d.real,d.imag)).mid()); z=complex(s)
        if z.real<a-3 or z.real>b+3 or abs(z.imag)>Hh+3: return None
        if abs(d)<1e-13: return s
    return None
def count(t,a,b,Hh,step=0.04):
    per=2*(b-a)+4*Hh; m=int(per/step); prev=None; first=None; tot=0; mx=0
    for k in range(m+1):
        x=per*(k%m)/m
        if x<b-a: z=(a+x,-Hh)
        elif x<b-a+2*Hh: z=(b,-Hh+x-(b-a))
        elif x<2*(b-a)+2*Hh: z=(b-(x-(b-a)-2*Hh),Hh)
        else: z=(a,Hh-(x-2*(b-a)-2*Hh))
        v=cN(acb(*z),t)
        if prev is not None: d=cmath.phase(complex(v/prev)); tot+=d; mx=max(mx,abs(d))
        prev=v
    return tot/(2*math.pi),mx
def job(a):
    T,y,(lo,hi,Hh)=a; t=acb(T,y); zs=[]
    nx=int((hi-lo)/0.35)+1; ny=int(2*Hh/0.5)+1
    for i in range(nx+1):
        for k in range(ny+1):
            s0=acb(lo+(hi-lo)*i/nx+0.013,-Hh+2*Hh*k/ny+0.007)
            z=newton(s0,t,(lo,hi,Hh))
            if z is None: continue
            zc=complex(z)
            if all(abs(zc-complex(q))>1e-7*(1+abs(zc)) for q in zs): zs.append(z)
    ins=[z for z in zs if lo<complex(z).real<hi and abs(complex(z).imag)<Hh]
    c,mx=count(t,lo,hi,Hh)
    out=[]
    for z in ins:
        zc=complex(z); fs=(cN(z+h,t)-cN(z-h,t))/(2*h); ft=(cN(z,t+h)-cN(z,t-h))/(2*h); fp=complex(-(ft/fs))
        gap=min([abs(zc-complex(q)) for q in zs if q is not z]+[9.0]); out.append((abs(fp)*min(1,gap),abs(fp),gap,zc))
    return T,y,len(ins),c,mx,max(out,key=lambda q:q[0]) if out else None,sorted((round(o[3].real,3),round(o[3].imag,3)) for o in out)
if __name__=="__main__":
    J=[(T,0.0,(-2*T-3.03,8.27,5.03)) for T in (0.7,1.3,1.5,1.7,2.3,3.3)]
    with Pool(6) as p:
        for r in p.imap(job,J,chunksize=1):
            print("t=%.2f%+.2fi zeros %d, count %.4f (max phase step %.2f)  max |f'|min(1,gap)=%.3f (|f'|=%.3f gap=%.3f at s=%.3f%+.3fi)"%(r[0],r[1],r[2],r[3],r[4],r[5][0],r[5][1],r[5][2],r[5][3].real,r[5][3].imag),flush=True)
            print("     ",r[6],flush=True)
