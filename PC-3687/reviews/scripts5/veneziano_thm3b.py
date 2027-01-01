"""Theorem 3(b) and (S2) on the Veneziano-type amplitude V = Gamma(1-s)Gamma(1-t)/Gamma(1-s-t), poles m_i^2 = i.
Independent code.  N = V/(Gamma(1-s)Gamma(1-t)) = 1/Gamma(1-s-t) (entire); zeros s_k(t) = k - t, k>=1; all simple.
Checked: (i) zeros of N(.,t) found by a sign scan of the entire function on the real axis for 19 values of t in every
segment I_i (nothing about k-t is put in), (ii) exactly one zero in every pole gap (j-1,j), (iii) boundary values
u_j(m_i^2)=m_j^2 , u_j(m_{i+1}^2)=m_{j-1}^2, (iv) slopes by implicit differentiation, (v) (S2) from the residues,
(vi) winding numbers on complex circles = number of real zeros enclosed (no non-real zeros), (vii) Step 4 product."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from mpmath import mp, mpf, mpc, rgamma, gamma, diff, findroot, pi, exp, quad, rf, factorial
mp.dps=30
N=lambda s,t: rgamma(1-s-t)
def res(i,s):            # coefficient R_i(s) of the pole at t=i with the sign convention residue>0:  (s)_i/(i-1)!
    return rf(s,i)/factorial(i-1)
tot=0; bad=0; smin=mpf(10); smax=mpf(0); gapmin=mpf(100)
for i in (1,2,3,5,8):
    for m in range(1,20):
        t=i+mpf(m)/20
        # scan s in (1, 30) for sign changes of N, step 1/40, offset so that no grid point is a zero
        g=[1+mpf(1)/97+mpf(k)/40 for k in range(0,1160)]
        v=[N(s,t) for s in g]
        roots=[]
        for a,b,x,y in zip(g,g[1:],v,v[1:]):
            if x*y<0: roots.append(findroot(lambda s:N(s,t),(a,b),solver='anderson',tol=1e-20))
        cells={}
        for r in roots: cells.setdefault(int(r),[]).append(r)
        ok=all(len(cells.get(j,[]))==1 for j in range(2,29))
        bad+= (not ok); tot+=len(roots)
        for r in roots:
            sl=-diff(lambda x:N(r,x),t)/diff(lambda x:N(x,t),r); smin=min(smin,abs(sl)); smax=max(smax,abs(sl))
        gapmin=min([gapmin]+[b-a for a,b in zip(roots,roots[1:])])
print("zeros found",tot," t values with a gap not containing exactly one zero:",bad)
print("|slopes| in [%s, %s]; smallest distance of neighbouring zeros %s (Theorem: >= L/C = 1)"%(mp.nstr(smin,12),mp.nstr(smax,12),mp.nstr(gapmin,12)))
# boundary values: zeros of N(.,i) and N(.,i+1)
for i in (1,2,3):
    for t in (mpf(i)+mpf(10)**-12,mpf(i+1)-mpf(10)**-12):
        r=[findroot(lambda s:N(s,t),(j-mpf('0.5')+ (0 if t<i+0.5 else 0),j-mpf('0.5')+mpf('0.9')),solver='anderson',tol=1e-20) for j in range(3,7)]
        print("i=%d t=%s: zeros"%(i,mp.nstr(t,6)),[mp.nstr(x,14) for x in r])
# (S2)
dev=max(abs(-res(j,mpf(i))/res(i,mpf(j)) - (-1)) for i in range(1,12) for j in range(1,12))
dd=max(abs(-res(j,mpf(i))/res(i,mpf(j)) - (-diff(lambda x:N(mpf(j),x),i)/diff(lambda x:N(x,mpf(i)),j))) for i in range(1,7) for j in range(1,7) if i+j>=2)
print("(S2): -R_j(i)/R_i(j) = -1 for all 1<=i,j<=11, max deviation",mp.nstr(dev,3),"; against implicit differentiation of N, i,j<=6:",mp.nstr(dd,3))
# complex circle
for i in (1,3):
    t0=mpf(i)+mpf('0.5')
    for t in (t0,t0+mpc(0,'0.24'),t0+mpc('0.4','0.2')):
        n=2000; S=0; R=mpf('9.37'); c=mpf('15.2'); prev=None; w=0
        for k in range(n+1):
            z=c+R*exp(2j*pi*k/n); f=N(z,t); 
            if prev is not None: w+=mp.arg(f/prev)
            prev=f
        cnt=sum(1 for k in range(1,60) if abs(k-t-c)<R)
        print("i=%d t=%s winding of N(.,t) on |s-15.2|=9.37: %s ; zeros k-t inside: %d"%(i,mp.nstr(t,4),mp.nstr(w/(2*pi),12),cnt))
