"""Do two sectors deviate from the prediction in the same way at the same K? For the grid points of a list B (sector b) the density is compared with that of sector a at the same points:
observed/predicted density (fits of the rule on K <= fit, exponent 1+d_H, constant at the prediction; median over K_min and J) for both, and the ratio of (rho - constant)/dim of the two sectors, which needs no fit. Last line: scatter of this ratio, and the scatter that independent random counts would give, sqrt(1/N_a + 1/N_b).
A list can be several files separated by commas.
usage: common_excess.py d a listA.npz b listB.npz [--fit 1.2e7] [--from K --to K]"""
import argparse, numpy as np
import fit_all
from analyze import *
from fit_all import CHI
from final_exponents import RULE
from extrapolate import rho, fixed
ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('a'); ap.add_argument('la'); ap.add_argument('b'); ap.add_argument('lb'); ap.add_argument('--fit',type=float,default=1.2e7); ap.add_argument('--from',dest='lo',type=float,default=0.); ap.add_argument('--to',type=float,default=1e99); q=ap.parse_args(); d=q.d; P=np.log(3)/DH[d]; c0=(d-2)/(4*np.pi); dim=dict(A1=1,A2=1,E=2,T1=3,T2=3)
def dens(f,C):
    K=[];R=[];N=[]
    for g in f.split(','):
        z=np.load(g); r=z['runs']; n=np.bincount(z['run'][z['z'].imag>-C],minlength=len(r)); K+=list(r.mean(1)); R+=list(n/(r[:,1]-r[:,0])); N+=list(n)
    return np.array(K),np.array(R),np.array(N)
print(f"d/R={d}: {q.a} and {q.b} at the same K, strips C of the rule, fits on K <= {q.fit/1.2*1.15:.3g}, exponent {1+DH[d]:.4f}\n| K | C | {q.a}: zeros, observed/predicted | {q.b}: zeros, observed/predicted | [(rho - b)/dim of {q.b}] / [(rho - b)/dim of {q.a}] |\n|---|---|---|---|---|"); S=[]
fit_all.EXT=q.fit>1.3e6
for C in RULE[d]:
    o=[]
    for irr,f in ((q.a,q.la),(q.b,q.lb)):
        K,r,n=dens(f,C); m=(K>=q.lo)&(K<=q.to); K,r,n=K[m],r[m],n[m]; b=CHI[irr]*c0; w=[]
        for km in (300,1000,3000):
            k,R,_=rho(d,irr,C,km,q.fit)
            for J in (2,3): w.append(r/fixed(k,np.log(R),J,P,b,DH[d])(K))
        o.append((K,r,n,np.median(w,0),(r-b)/dim[irr]))
    A,B=o; i=[int(np.argmin(abs(np.log(A[0]/k)))) for k in B[0]]; assert np.allclose(A[0][i],B[0],rtol=1e-3)
    for j,t in enumerate(i): S.append((C,A[3][t],B[3][j],B[4][j]/A[4][t],1/A[2][t]+1/B[2][j])); print(f"| {B[0][j]:.3e} | {C:g} | {A[2][t]}, {A[3][t]:.3f} | {B[2][j]}, {B[3][j]:.3f} | {B[4][j]/A[4][t]:.3f} |",flush=True)
S=np.array(S); print('mean over the points: '+'; '.join(f"C = {C:g}: {q.a} {S[S[:,0]==C,1].mean():.3f}, {q.b} {S[S[:,0]==C,2].mean():.3f}, ratio {S[S[:,0]==C,3].mean():.3f}" for C in RULE[d])+f"\nall strips: {q.a} {S[:,1].mean():.3f}, {q.b} {S[:,2].mean():.3f}, ratio {S[:,3].mean():.3f}, scatter of the single ratios {S[:,3].std():.3f} (independent counts: {np.sqrt(S[:,4].mean()):.3f}); largest deviation of a single density from the prediction {100*abs(S[:,1:3]-1).max():.1f} %; correlation of the two deviations {np.corrcoef(S[:,1],S[:,2])[0,1]:.2f}")
