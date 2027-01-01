"""Is an exact list near k = 1000 complete? Uses the operator and the eigenvalue solver (ARPACK) that review 13 wrote for its own tests (../../reviews/review13_code/own_T.py, own_T12.py). They share no code
with exact.py; the equations and, nearly, the cut-offs are the same. At a point k0 in the middle of the strip every eigenvalue mu of T(k0) predicts poles near k0 + (i ln mu + 2 pi n)/l (l: mean length of
a flight). The predictions with |Re k - Re k0| < h + 0.03 are compared one to one (least total distance, distances above 0.03 do not count) with the stored poles on the same stretch and 0.03 beyond it.
Disagreements: a stored pole without prediction; a prediction without stored pole, unless it lies within 0.03 of the lower edge of the strip or of the ends of the whole list, where the true zero may be
outside. These uncounted predictions are printed and have to be looked at one by one. The last line also tells how many of the stored poles the test would miss if they were taken out of the list.
usage: test_complete_k1000.py d sector h k0_1,k0_2,.. nev ncv     (the intervals of length 2h around the points must cover the list without gap)     NUMBA_NUM_THREADS: number of threads"""
import sys, os, time
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','..','reviews','review13_code'))
import numpy as np
from scipy.optimize import linear_sum_assignment
from own_T import Own
from own_T12 import Own12
d=int(sys.argv[1]); irr=sys.argv[2]; h=float(sys.argv[3]); K=[float(x) for x in sys.argv[4].split(',')]; nev,ncv=int(sys.argv[5]),int(sys.argv[6]); C={6:.7,8:.56,10:.47}[d]; l={6:4.25,8:6.2,10:8.15}[d]; L,M=1052,{6:197,8:157,10:130}[d]; tol=0.03; t=time.time()
q=np.load(os.path.join(H,'..','data','k1000',f'exact_d{d}_{irr}_1000.npz')); e=q['z']; a,b=float(q['k0']),float(q['k1']); assert np.allclose([x-h for x in K]+[b],[a]+[x+h for x in K]),'the intervals do not cover the list'
X=Own12(float(d),irr,L,M) if irr[0]=='T' else Own(float(d),1.0 if irr=='A2' else np.exp(2j*np.pi/3),L,M); lim=np.exp(-l*C/2); R=[]; bad=0; far=0.; edge=[]; seen=0
def compare(z,x,e):
    """z: predictions from the point x, e: list of poles -> stored poles without prediction, predictions without stored pole (inside, next to an edge), largest distance, number of stored poles in the interval"""
    w=e[abs(e.real-x)<h+2*tol]; i,j=linear_sum_assignment(np.minimum(abs(z[:,None]-w[None]),tol)); g=abs(z[i]-w[j]); ok=g<tol; i,j=set(i[ok]),set(j[ok]); ins=(w.real>x-h)&(w.real<=x+h)
    rest=np.array([z[n] for n in range(len(z)) if n not in i],complex); inner=(rest.real>a+tol)&(rest.real<b-tol)&(rest.imag>-C+tol); return np.array([w[n] for n in range(len(w)) if ins[n] and n not in j],complex),rest[inner],rest[~inner],g[ok].max() if ok.any() else 0.,int(ins.sum())
for x in K:
    k0=x-0.5j*C; mu,V=X.eig(k0,nev,ncv,tol=1e-7); low=abs(mu).min()
    if irr=='A2':                                              # the rotation group does not separate A1 and A2: A2 is odd in y
        odd=[]
        for i in range(len(mu)): v=np.zeros((2*M+1,L+1),complex); v[X.idx]=V[:,i]; odd.append(np.linalg.norm(v-v[::-1])/np.linalg.norm(v)/2)
        mu=mu[np.array(odd)>.5]
    z=np.array([k0+(1j*np.log(m)+2*np.pi*n)/l for m in mu for n in (-1,0,1)]); z=z[(abs(z.real-x)<h+tol)&(z.imag>-C-tol)]; R.append((x,z)); nw,inner,ed,g,n=compare(z,x,e); bad+=len(nw)+len(inner)+(low>=lim); far=max(far,g); edge+=list(ed); seen+=n
    print(f"d/R={d} {irr} k0={x:g}{-0.5*C:+g}i: {len(mu)} eigenvalues, smallest {low:.3f} (needed below {lim:.3f}: {'yes' if low<lim else 'NO'}); stored poles in ({x-h:g},{x+h:g}] {n}, without prediction {np.round(nw,3).tolist()}; predictions without stored pole: inside {np.round(inner,3).tolist()}, next to an edge (within {tol:g}) {np.round(ed,3).tolist()}; largest distance {g:.3f}; {time.time()-t:.0f} s",flush=True)
miss=[p for n,p in enumerate(e) if not any(len(r[0])+len(r[1]) for x,z in R for r in (compare(z,x,np.delete(e,n)),))]
print(f"RESULT d/R={d} {irr}: {seen} of {len(e)} stored poles covered, {bad} disagreements, largest distance {far:.3f}; predictions next to an edge, not counted: {len(edge)}; a stored pole taken out of the list is noticed in {len(e)-len(miss)} of {len(e)} cases, not for {np.round(miss,3).tolist()}")
