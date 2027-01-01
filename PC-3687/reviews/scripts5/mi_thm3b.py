"""Independent test of Theorem 3(b), Steps 1-4, (S1)-(S4) for M_I (own code: N_I from regularized 2F1 in Arb, no pencil).
M_I = [(s+1/2)(t+1/2)+1]A+B, N_I=[(s+1/2)(t+1/2)+1]N_A+N_B."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from flint import acb, arb, ctx, fmpq, fmpq_poly
from multiprocessing import Pool
import cmath, math, sys
ctx.dps=40
Q=acb(1)/4
def NI(s,t):
    s=acb(s); t=acb(t); w=s+t
    NA=Q.hypgeom_2f1(-s,-t,1-w,regularized=True)
    NB=acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-w,regularized=True)
    return ((s+acb(1)/2)*(t+acb(1)/2)+1)*NA+NB
def F(s,t):                      # normalised: pi N_I/Gamma(w) (entire in 1/Gamma sense: zero of rgamma at w=0,-1,.. not met here)
    s=acb(s); t=acb(t)
    return NI(s,t)*(s+t).rgamma()*acb.pi()
def mid(z): return complex(z)
# residue polynomials R_n(t) of M_I, exact: R_n=[(n+1/2)(t+1/2)+1] n a_n - b_n ; h_t(v)=((1-v/4)/(1-v))^t
def an(n):                       # list of polynomials a_0..a_n in t
    # log h = t * sum_k (1-4^-k)/k v^k ;  n a_n = t*sum_{k=1}^n (1-4^-k) a_{n-k}
    a=[fmpq_poly([1])]; T=fmpq_poly([0,1])
    for m in range(1,n+1):
        S=fmpq_poly([0])
        for k in range(1,m+1): S+= (1-fmpq(1,4**k))*a[m-k]
        a.append(T*S*fmpq(1,m))
    return a
Amax=45
AA=an(Amax)
def bn(n): # 3/4 [v^{n-1}] h/(1-v/4)
    S=fmpq_poly([0])
    for k in range(n): S+=AA[k]*fmpq(1,4**(n-1-k))
    return S*fmpq(3,4)
def Rn(n):
    pre=fmpq_poly([fmpq(2*n+1,2)*fmpq(1,2)+1, fmpq(2*n+1,2)])
    return pre*AA[n]*n-bn(n)
R={n:Rn(n) for n in range(1,Amax)}
def ev(p,x): return float(p(fmpq(int(round(x*2**20)),2**20)))
def root(j,t):                   # the zero in (j-1,j) for real t in (i,i+1): bisection with sign change + check
    lo,hi=arb(j-1)+arb(2)**-60,arb(j)-arb(2)**-60
    f=lambda x: F(acb(x),acb(t)).real
    flo,fhi=f(lo),f(hi)
    sl=1 if flo>0 else (-1 if flo<0 else 0); sh=1 if fhi>0 else (-1 if fhi<0 else 0)
    if sl*sh!=-1: return None
    for _ in range(100):
        m=((lo+hi)/2).mid(); fm=f(m)
        s=1 if fm>0 else (-1 if fm<0 else 0)
        if s==0: break
        if s==sl: lo=m
        else: hi=m
    return ((lo+hi)/2).mid()
def deriv(s,t,h=arb(2)**-40):
    s=acb(s); t=acb(t); h=acb(h)
    fs=(F(s+h,t)-F(s-h,t))/(2*h); ft=(F(s,t+h)-F(s,t-h))/(2*h)
    return -(ft/fs)
def job(a):
    i,x,jmax=a; t=arb(i)+arb(x); out=[]
    for j in range(2,jmax):
        u=root(j,t)
        if u is None: out.append((j,None,None)); continue
        out.append((j,float(u),float(deriv(u,t).real)))
    return i,x,out
if __name__=="__main__":
    # check (S1) at integers: N_I(j,i)=0 and R_i(j)>0, slope (S2)
    e=0; 
    for i in (1,2,3,5):
        for j in range(2,20):
            v=deriv(acb(j),acb(i)); s2=-ev(R[j],i)/ev(R[i],j); e=max(e,abs(complex(v)-s2)/abs(s2))
    print("(S2): slope at (m_j^2,m_i^2)=(j,i), i=1,2,3,5, j=2..19: max relative deviation of -N_t/N_s from -R_j(i)/R_i(j): %.1e"%e)
    J=[(i,x,30) for i in (1,2,3,5,8) for x in [k/20 for k in range(1,20)]]
    with Pool(6) as p: Rr=p.map(job,J,chunksize=1)
    bad=[(i,x,j) for i,x,o in Rr for j,u,v in o if u is None]
    print("real t in the interior of [i,i+1], i=1,2,3,5,8 (19 values each), j=2..29: sign change in every (j-1,j):",not bad, bad[:5])
    sp=[abs(v) for i,x,o in Rr for j,u,v in o if v is not None]
    C=max(max(sp),1/min(sp)); print("speeds of these zeros: %.5f ... %.5f"%(min(sp),max(sp)))
    g=min(o[k+1][1]-o[k][1] for i,x,o in Rr for k in range(len(o)-1)); print("smallest gap u_(j+1)-u_j: %.5f; L/C with C=max(speed,1/speed)=%.5f: %.5f"%(g,C,1/C))
    # end values: u_j(i)=j, u_j(i+1)=j-1 : use t close to the ends
    e=0
    for i in (1,2,3,5,8):
        for j in range(2,30):
            u0=root(j,arb(i)+arb(2)**-20); u1=root(j,arb(i+1)-arb(2)**-20); e=max(e,abs(float(u0)-j),abs(float(u1)-(j-1)))
    print("u_j(i+)=j, u_j((i+1)-)=j-1 for t at distance 2^-20 from the ends: max deviation %.1e"%e)
