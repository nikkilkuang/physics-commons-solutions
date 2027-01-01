"""Systematic (PIE) scan for M_III.  usage: m3_scan2.py y T0 T1 nT H"""
import sys
from m3_scan import *
def job2(a):
    T,y,(lo,hi,Hh)=a; t=acb(T,y); c,mx=count(t,lo,hi,Hh); n=round(c); zs=[]
    for dx,dy in ((0.8,1.1),(0.45,0.6),(0.23,0.3),(0.12,0.15)):
        nx=int((hi-lo)/dx)+1; ny=int(2*Hh/dy)+1
        for i in range(nx+1):
            for k in range(ny+1):
                z=newton(acb(lo+(hi-lo)*i/nx+0.013,-Hh+2*Hh*k/ny+0.007),t,(lo,hi,Hh))
                if z is None: continue
                zc=complex(z)
                if all(abs(zc-complex(q))>1e-7*(1+abs(zc)) for q in zs): zs.append(z)
            
        ins=[z for z in zs if lo<complex(z).real<hi and abs(complex(z).imag)<Hh]
        if len(ins)>=n: break
    out=[]
    for z in ins:
        zc=complex(z); fs=(cN(z+h,t)-cN(z-h,t))/(2*h); ft=(cN(z,t+h)-cN(z,t-h))/(2*h); fp=complex(-(ft/fs))
        gap=min([abs(zc-complex(q)) for q in zs if q is not z]+[9.0]); out.append((abs(fp)*min(1,gap),abs(fp),gap,zc))
    return T,y,len(ins),c,mx,max(out,key=lambda q:q[0])
if __name__=="__main__":
    y,T0,T1=map(float,sys.argv[1:4]); nT=int(sys.argv[4]); H=float(sys.argv[5])
    J=[(T0+(T1-T0)*k/(nT-1),y,(-2*(T0+(T1-T0)*k/(nT-1))-6.03,6.27,H)) for k in range(nT)]
    with Pool(6) as p: R=p.map(job2,J,chunksize=1)
    bad=[(r[0],r[2],round(r[3],3)) for r in R if abs(r[2]-r[3])>1e-6]
    m=sorted(R,key=lambda r:-r[5][0])[:4]
    print("Im t=%g, Re t in [%g,%g] (%d values), box Re s in [-2T-6,6.3], |Im s|<%g: %d zeros, count mismatches: %s"%(y,T0,T1,nT,H,sum(r[2] for r in R),bad))
    for r in m: print("   largest |f'|min(1,gap)=%.3f at t=%.4f, s=%.3f%+.3fi (|f'|=%.3f, gap=%.4f)"%(r[5][0],r[0],r[5][3].real,r[5][3].imag,r[5][1],r[5][2]))
