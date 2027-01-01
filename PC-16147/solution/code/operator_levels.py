"""Number of significant eigenvalues of the semiclassical transfer operator L_k. The counting argument of section 5 says that at a k where words with m+1 letters are just resolved the sector alpha has as many states as the permutation
representation of T_d on the 4*3^m admissible words with m+1 letters contains alpha:   n_alpha = (dim alpha * 4*3^m + 12 chi_alpha(sigma_d))/24,
that is (3^m+3)/6 in A1, (3^m-3)/6 in A2, 3^m/3 in E, (3^m-1)/2 in T1, (3^m+1)/2 in T2. The program diagonalizes L_k (all eigenvalues, dense) at several k = K - iC/2 per period of the modulation and lists the k with the widest gap in
the ordered moduli |mu_1| >= |mu_2| >= ... (gap = largest ratio of neighbouring moduli with |mu| > 0.03 above the gap).
usage: operator_levels.py d [--irr A2,E,T1,T2,A1] [--levels 3,4,5] [--points 7]
       operator_levels.py d --block m,.. [--irr ..]     larger k, one value per level m, operator (5,1,4): only the eigenvalues with |mu| > 0.0675, from the two-sided block iteration of zeros.py (all residuals < 1e-4 and no
                                                        eigenvalue above 0.09 outside the subspace); widest gap down to this limit
       operator_levels.py d --phase m,.. [--irr ..]     density of zeros from the operator alone: sum of the phase velocities d arg(mu)/dk of the n_alpha largest eigenvalues on the lower edge of the strip, against
                                                        2 pi rho_alpha = dim(alpha) 3^m <l>/6 + chi_alpha(sigma_d) (d-2)/2 (test 4); five k in the middle of every level"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import argparse, numpy as np, scipy.linalg as sla, scipy.sparse as sp, time
from semiop import SemiOp
from analyze import DH
from final_exponents import RULE
CHI=dict(A1=1,A2=-1,E=0,T1=-1,T2=1); DIM=dict(A1=1,A2=1,E=2,T1=3,T2=3)
def predicted(s,m): return (DIM[s]*4*3**m+12*CHI[s])//24
def eigenvalues(S,irr,k):
    w=S.amp*np.exp(1j*k*S.theta); B=S._rep(np.matmul(S.Pp[None]*w[:,None,:],S.PhiY),irr); b=B.shape[1]; N=len(S.W); L=np.zeros((N*b,N*b),complex)
    for x,i,j in zip(B,S.rows,S.cols): L[i*b:(i+1)*b,j*b:(j+1)*b]+=x
    x=np.linalg.eigvals(L); return x[np.argsort(-np.abs(x))]
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('--irr',default='A2,E,T1,T2,A1'); ap.add_argument('--levels',default='3,4,5'); ap.add_argument('--points',type=int,default=7); ap.add_argument('--block'); ap.add_argument('--phase'); a=ap.parse_args(); d=a.d
    C=RULE[d][-1]; f=3**(1/DH[d]); K1={6:1.47e3,8:3.15e3,10:5.7e3}[d]; m1={6:3,8:3,10:3}[d]          # position of the step from level m1 to m1+1 for the widest strip of the rule (absolute_count.py)
    if a.block:
        import zeros; S=SemiOp(float(d),5,1,4); print(f"d/R={d}, Im k = -{C/2:g}, operator (5,1,4)\n| sector | m | predicted number | eigenvalues above the widest gap | |mu| above, below the gap | k | dimension | largest residual | seconds |\n|"+'---|'*9); ok=n=0
        for m in [int(x) for x in a.block.split(',')]:
            K=K1*f**(m-m1-0.74)
            for s in a.irr.split(','):
                t=time.time(); info={}; mu,_=zeros.reduced_block(S,s,K-0.5j*C,0.09,info=info); x=np.sort(np.abs(mu))[::-1]; x=np.append(x[x>0.0675],0.0675); c=int(np.argmax(x[:-1]/x[1:]))+1; n+=1; ok+=c==predicted(s,m)
                print(f"| {s} | {m} | {predicted(s,m)} | {c} | {x[c-1]:.3f}, {f'{x[c]:.3f}' if c<len(x)-1 else '< 0.068'} | {K:.4g} | {len(S.W)*S.Np*DIM[s]} | {info['res']:.0e} | {time.time()-t:.0f} |",flush=True)
        print(f"{ok} of {n} numbers as predicted"); raise SystemExit
    if a.phase:
        from absolute_count import mean_flight
        lm=mean_flight(d)[-1]; h=1e-3; worst=0; print(f"d/R={d}, Im k = -{C:g}, <l> = {lm:.7f}\n| sector | m | number of eigenvalues | sum of the phase velocities: mean of five k (range) | formula | mean/formula - 1 | k |\n|"+'---|'*7)
        for m in [int(x) for x in a.phase.split(',')]:
            K=[K1*f**(m-m1-0.5+u) for u in (-0.1,-0.05,0,0.05,0.1)]; mqn=(3,1,6) if K[-1]<=300 else (3,1,4) if K[-1]<=(1.2e4 if d==6 else 1.2e5) else (4,1,4); S=SemiOp(float(d),*mqn)
            for s in a.irr.split(','):
                n=predicted(s,m); v=[np.angle(np.prod(eigenvalues(S,s,k+h/2-1j*C)[:n]/eigenvalues(S,s,k-h/2-1j*C)[:n]))/h for k in K]; q=DIM[s]*3**m*lm/6+CHI[s]*(d-2)/2; worst=max(worst,abs(np.mean(v)/q-1))
                print(f"| {s} | {m} | {n} | {np.mean(v):.3f} ({min(v):.3f}-{max(v):.3f}) | {q:.3f} | {np.mean(v)/q-1:+.1e} | {K[0]:.4g}-{K[-1]:.4g} |",flush=True)
        print(f"largest relative difference {worst:.1e}"); raise SystemExit
    ok=n=near=0; print(f"d/R={d}, Im k = -{C/2:g}\n| sector | m | predicted number | eigenvalues above the widest gap | |mu| above, below the gap | k | operator (m,q,n), dimension | same number in .. of the {a.points} k tested | number at the other k |\n|"+'---|'*9)
    for s in a.irr.split(','):
        for m in [int(x) for x in a.levels.split(',')]:
            R=[]; Kc=K1*f**(m-m1-0.5)
            for u in np.linspace(-0.36,0.36,a.points):
                K=Kc*f**u; mqn=(3,1,6) if K<=300 else (3,1,4) if K<=(1.2e4 if d==6 else 1.2e5) else (4,1,4); S=SemiOp(float(d),*mqn); x=np.abs(eigenvalues(S,s,K-0.5j*C)); j=np.where(x>0.03)[0]; j=j[j<len(x)-1]; g=x[j]/x[j+1]; i=int(np.argmax(g)); R.append((g[i],i+1,x[i],x[i+1],K,mqn,len(x)))
            b=max(R); same=sum(r[1]==b[1] for r in R); ok+=b[1]==predicted(s,m); n+=1; near+=sum(r[1] in (predicted(s,m-1),predicted(s,m),predicted(s,m+1)) for r in R)
            print(f"| {s} | {m} | {predicted(s,m)} | {b[1]} | {b[2]:.3f}, {b[3]:.3f} | {b[4]:.4g} | {b[5]}, {b[6]} | {same} | {', '.join(str(r[1]) for r in R if r[1]!=b[1]) or '.'} |".replace('(3, 1, ','(3,1,').replace('(4, 1, ','(4,1,'),flush=True)
    print(f"{ok} of {n} numbers as predicted; at {near} of the {n*a.points} k the widest gap comes after one of the predicted numbers of the levels m-1, m, m+1")
