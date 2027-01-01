"""M_III for large T=Re t: zeros in the window Re s in [-9,5], |Im s|<6; argument-principle count; |f'|min(1,gap), and |f'| r^{1/2}-type quantity sqrt(|f'| gap)/2.
usage: m3_bigT.py T nT span y"""
import sys
from m3_scan2 import *
ctx.dps=40
if __name__=="__main__":
    T=float(sys.argv[1]); nT=int(sys.argv[2]); span=float(sys.argv[3]); y=float(sys.argv[4])
    J=[(T+span*k/nT,y,(-9.03,5.27,6.0)) for k in range(nT)]
    with Pool(6) as p: R=p.map(job2,J,chunksize=1)
    bad=[(r[0],r[2],round(r[3],3)) for r in R if abs(r[2]-r[3])>1e-6]
    m=sorted(R,key=lambda r:-r[5][0])[:2]
    print("T=%g..%g Im t=%g (%d values): %d zeros, mismatches %s"%(T,T+span,y,nT,sum(r[2] for r in R),bad))
    for r in m: print("   largest |f'|min(1,gap)=%.3f at t=%.4f, s=%.3f%+.3fi (|f'|=%.3f, gap=%.4f)"%(r[5][0],r[0],r[5][3].real,r[5][3].imag,r[5][1],r[5][2]))
