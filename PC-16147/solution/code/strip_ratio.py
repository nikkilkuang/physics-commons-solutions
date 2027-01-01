"""Does the exponent depend on the strip width C? The ratio of the densities of one sector in two strips, y = ln[(rho(K;C2)-b)/(rho(K;C1)-b)], must tend to a constant
(up to the log-periodic modulation) if both have the same exponent. Printed: slope of y against ln K (fit with 3 harmonics of the modulation) for several lower ends of the
range, and averages of y over consecutive whole periods. b = chi(sigma_d) l0/(4 pi) as everywhere.
usage: strip_ratio.py d C1,C2 [--irr A2,E,T1,T2] [--kmin 300,3000,30000] [--ext] [--kmax 1.2e7]     --ext: with the extension lists (larger K), up to --kmax"""
import argparse, numpy as np
from analyze import *
import fit_all
from fit_all import gather, CHI
def compare(d,irr,C1,C2,kmins,J=3,Kx=1.2e7):
    P=np.log(3)/DH[d]; k,r1,_=gather(d,irr,C1,min(kmins),Kx); k2,r2,_=gather(d,irr,C2,min(kmins),Kx); assert np.allclose(k,k2)
    b=CHI[irr]*(d-2)/(4*np.pi); x=np.log(k); y=np.log((r2-b)/(r1-b)); out=[]
    for km in kmins:
        ok=k>km; A=np.stack([np.ones(ok.sum()),x[ok]]+[f(2*np.pi*j*x[ok]/P) for j in range(1,J+1) for f in (np.cos,np.sin)],1); c=np.linalg.lstsq(A,y[ok],rcond=None)[0]; e=y[ok]-A@c
        out.append((c[1],np.sqrt(e@e/(ok.sum()-A.shape[1])*np.linalg.inv(A.T@A)[1,1])))
    g=np.linspace(x[0],x[-1],6000); yg=np.interp(g,x,y); I=np.concatenate([[0],np.cumsum((yg[1:]+yg[:-1])/2*np.diff(g))]); av=[]; t=x[-1]
    while t-P>=x[0]-1e-9: av.append((np.interp(t,g,I)-np.interp(t-P,g,I))/P); t-=P
    return k,out,av[::-1]
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('C'); ap.add_argument('--irr',default='A2,E,T1,T2'); ap.add_argument('--kmin',default='300,3000,30000'); ap.add_argument('--ext',action='store_true'); ap.add_argument('--kmax',type=float,default=1.2e7); a=ap.parse_args(); fit_all.EXT=a.ext; C1,C2=[float(x) for x in a.C.split(',')]; km=[float(x) for x in a.kmin.split(',')]
    print(f"d/R={a.d}, C={C1:g} -> {C2:g}: exponent(C2) - exponent(C1) (residual error, last digits x 1e-4)\n| sector | "+' | '.join(f"K > {x:g}" for x in km)+" | period averages of the log ratio, low to high K |\n|"+'---|'*(len(km)+2))
    for irr in a.irr.split(','):
        k,o,av=compare(a.d,irr,C1,C2,km,Kx=a.kmax); print(f"| {irr} | "+' | '.join(f"{s:+.4f}({e*1e4:.0f})" for s,e in o)+" | "+', '.join(f"{v:.3f}" for v in av)+f" | (K={k[0]:.3g}..{k[-1]:.3g})",flush=True)
