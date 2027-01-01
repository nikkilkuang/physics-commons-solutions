"""Does the modulation of the density repeat itself? Without any fit: g(K) = (rho(K) - b)/K^d_H is compared with its value one period earlier, g(K e^-P), P = ln 3/d_H, b = chi(sigma_d)(d-2)/(4 pi),
at all phases, for the last three periods of the lists (means over the three strips of the rule; between grid points ln g is interpolated linearly in ln K). If the density repeated itself exactly, every change would be 0.
Summary: change of the density averaged over the whole period, and the changes on the falling side, where no band of zeros crosses the lower edge: there rho - b is constant. This is tested in every strip by
itself: at K and up to two grid steps (1/24 decade each) before and after K the values of rho - b differ by less than 1 %, in both periods that are compared.
usage: phase_cycle.py d [d ...] [--irr A2,E]"""
import argparse, numpy as np
import fit_all
from analyze import *
from fit_all import CHI, gather
from final_exponents import RULE
ap=argparse.ArgumentParser(); ap.add_argument('d',type=int,nargs='+'); ap.add_argument('--irr',default='A2,E'); a=ap.parse_args(); fit_all.EXT=True; out=[]; fl=[]; fr=[]
for d in a.d:
    for irr in a.irr.split(','):
        P=np.log(3)/DH[d]; b=CHI[irr]*(d-2)/(4*np.pi); G=[]; Y=[]
        for C in RULE[d]: k,y,_=gather(d,irr,C,300,1e12); u=np.log(k); Y.append(np.log(y-b)); G.append(Y[-1]-DH[d]*u)
        M=min(int((u[-1]-u[0])//P),3); sel=np.where(u>u[-1]-P)[0]; at=lambda g,x:np.interp(x,u,g,left=np.nan); D=np.array([[at(g,u[sel]-m*P)-at(g,u[sel]-(m+1)*P) for g in G] for m in range(M)])          # period, strip, phase
        mean=np.mean([np.exp(g[sel])/np.exp(g[sel]).mean() for g in G],0); print(f"d/R={d} {irr}, K <= {k[-1]:.3g}\n| K | g(K) against its mean over the period | change against the period before | the same one period earlier | two periods earlier |\n|---|---|---|---|---|")
        for j,i in enumerate(sel): print(f"| {k[i]:.3g} | {100*(mean[j]-1):+.0f} % | "+' | '.join(f"{100*np.expm1(D[m,:,j].mean()):+.1f} %" if np.isfinite(D[m,:,j]).all() else '.' for m in range(M))+" |"+" . |"*(3-M))
        full=[m for m in range(M) if np.isfinite(D[m]).all()]; av=[100*(np.mean([np.exp(at(g,u[sel]-m*P)).mean()/np.exp(at(g,u[sel]-(m+1)*P)).mean() for g in G])-1) for m in full]
        h=np.log(10)/24; flat=np.array([[np.ptp([at(y,u[sel]-m*P+j*h) for j in (-2,-1,0,1,2)],axis=0)<0.01 for y in Y] for m in range(min(M,2)+1)]); F=flat[:-1]&flat[1:]; f=[100*np.expm1(np.abs(D[m][F[m]]).max()) for m in range(len(F))]; fl+=f; fr.append(100*F[0].mean())
        print(f"change of the density averaged over the period: "+', '.join(f'{x:+.2f} %' for x in av)+f" (last period first); falling side, rho constant in both periods ({fr[-1]:.0f} % of the grid points): largest change in one strip "+', '.join(f'{x:.1f} %' for x in f)+'\n',flush=True); out+=av[:2]
print(f"change averaged over the period, all cases, last two periods: {min(out):+.2f} to {max(out):+.2f} %; falling side ({min(fr):.0f} to {max(fr):.0f} % of the grid points): largest change in one strip {max(fl):.1f} %")
