"""Test of the coefficient of the sector term over the whole range of K (section 5). From the densities rho_a(K;C) on the grid of the fits (complete lists and windows):
 table 1: mirror trace N(sigma_d) = N_A1 - N_A2 - N_T1 + N_T2 per unit of k, divided by the prediction l0/pi, in three ranges and for all K > 300;
 table 2: the constant seen by each sector alone, [rho_a - dim_a rho_E/2]/[chi_a l0/(4 pi)] (a = A1, A2, T1, T2; prediction 1), all K > 300;
 table 3: traces of the other classes per unit of k in units of l0/pi (prediction 0).   Brackets: standard error of the mean over the grid points (last two digits).
usage: mirror_trace.py d [Kmax]"""
import sys, numpy as np
from fit_all import gather, CHI, DIMS
d=int(sys.argv[1]); Kx=float(sys.argv[2]) if len(sys.argv)>2 else 1.2e6; l0=d-2; S=('A1','A2','E','T1','T2'); Cs={6:(.44,.46,.48,.50,.52,.54,.56,.58,.60,.62,.65,.68,.70),8:(.34,.36,.38,.40,.42,.44,.46,.48,.50,.52,.54,.56),10:(.29,.31,.33,.345,.36,.38,.405,.42,.44,.455,.47)}[d]
m=lambda x:f"{x.mean():.2f}({100*x.std(ddof=1)/np.sqrt(len(x)):.0f})" if len(x)>2 else '-'
R=((300,3.2e3),(3.2e3,1.05e4),(1.05e4,1.1e5),(1.1e5,Kx),(300,Kx)); T1=[];T2=[];T3=[]
for C in Cs:
    g={s:gather(d,s,C,300,Kx,keep0=True) for s in S}; k=g['E'][0]; r={s:np.interp(np.log(k),np.log(g[s][0]),g[s][1]) for s in S}; assert all(len(g[s][0])==len(k) and np.allclose(np.log(g[s][0]),np.log(k),atol=3e-3) for s in S),[len(g[s][0]) for s in S]
    tr=lambda c:sum(c[s]*r[s] for s in S)/(l0/np.pi); sig=tr(CHI); T1.append([m(sig[(k>a)&(k<=b)]) for a,b in R])
    T2.append([m((r[s]-DIMS[s]*r['E']/2)/(CHI[s]*l0/(4*np.pi))) for s in ('A1','A2','T1','T2')]); T3.append([m(tr(c)) for c in (dict(A1=1,A2=1,E=-1,T1=0,T2=0),dict(A1=1,A2=1,E=2,T1=-1,T2=-1),dict(A1=1,A2=-1,E=0,T1=1,T2=-1))])
print(f"d/R={d}, K up to {k[-1]:.3g}\n| C | "+' | '.join(f"{a:.3g} - {b:.3g}".replace('e+0','e') for a,b in R)+" | A1 | A2 | T1 | T2 | C3 | C2 | S4 |\n|"+'---|'*13)
for C,a,b,c in zip(Cs,T1,T2,T3): print(f"| {C:g} | "+' | '.join(a+b+c)+" |")
