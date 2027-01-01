"""Accumulating poles (6.4 and 6.5(ii)): two positive S-matrices that are single-valued and meromorphic on (C minus {1})^2, m_inf^2=1:
 M1 = 2*gamma+psi(s/(s-1))+psi(t/(t-1)) = sum_i i^-2 [1/(s-m_i^2)+1/(t-m_i^2)], m_i^2=1-1/i   ([GJ, (7.4)], residues of degree 0)
 M2 = sum_i c_i [(1+t)^(i-1)/(s-m_i^2)+(1+s)^(i-1)/(t-m_i^2)], m_i^2=1-2^-i, c_i=1/(i!)^2     (residues c_i(1+t)^(i-1)>0 for t>-1, degree i-1)
 (1) for every s_1>1 there is a zero (s_1,t_1) with t_1 in (m_i^2,m_(i+1)^2): printed for s_1-1=10^x. For s_1->infinity t_1 tends to a point of the closed segment
     (the zeros over the segment are unbounded), and also for s_1->1+ (a zero takes the value m_inf^2 there).
 (2) M2: branch points (M=M_s=0) next to the poles s=1-2^-j accumulate at t^(1)=lim t_1 (s_1->1+, i=1)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp
from multiprocessing import Pool
one=mp.mpf(1)
def M1(s,t): return 2*mp.euler+mp.digamma(s/(s-1))+mp.digamma(t/(t-1))
def terms(s): return 40+int(3*mp.sqrt(abs(s)))
def M2(e,t):                                                  # e = s-1
    r=mp.mpf(0); c=one; a=one; b=one; s=1+e
    for i in range(1,terms(s)+1): c/=i*i; p=mp.mpf(2)**-i; r+=c*(a/(e+p)+b/(t-1+p)); a*=1+t; b*=1+s
    return r
def M2s(e,t):                                                 # d/ds
    r=mp.mpf(0); c=one; a=one; b=one; s=1+e
    for i in range(1,81): c/=i*i; p=mp.mpf(2)**-i; r+=c*(-a/(e+p)**2+((i-1)*b/(1+s))/(t-1+p)); a*=1+t; b*=1+s
    return r
def zero(a):
    ex,i,x=a; S=mp.mpf(10)**x; mp.mp.dps=60 if ex==1 else 60+int(2*mp.sqrt(S)); e=mp.mpf(10)**x; s=1+e; f=(lambda t:M1(s,t)) if ex==1 else (lambda t:M2(e,t))
    m=(lambda j:1-one/j) if ex==1 else (lambda j:1-mp.mpf(2)**-j); A,B=m(i),m(i+1); L=B-A; d=mp.mpf(10)**(-(mp.mp.dps-15))
    lo,hi=A+L*d,B-L*d; assert f(lo)>0>f(hi)                   # sign change: +infinity at m_i^2+, -infinity at m_(i+1)^2-
    la,lb=mp.log(d),mp.log(1-d)                               # bisection in log((t-A)/L)
    for _ in range(110): c=(la+lb)/2; la,lb=(c,lb) if f(A+L*mp.exp(c))>0 else (la,c)
    t=A+L*mp.exp(la); return ex,i,x,t,t-A
def branch(j):                                                # two double zeros next to the pole s=1-2^-j; start: local model a(t)+c/(e+p)+k(e+p)=0
    mp.mp.dps=60; p=mp.mpf(2)**-j; out=[]; T=zero((2,1,-30))[3]; c=mp.mpf(1)/mp.factorial(j)**2*(1+T)**(j-1)
    k=sum(-(1+T)**(i-1)/mp.factorial(i)**2/(mp.mpf(2)**-i-p)**2+(i-1)*mp.mpf(2)**(i-2)/mp.factorial(i)**2/(T-1+mp.mpf(2)**-i) for i in range(1,80) if i!=j)
    for sg in (1,-1):
        e=-p+sg*mp.sqrt(c/k); t=T
        for _ in range(60):                                   # Newton for (M,M_s)=0
            h=mp.mpf(10)**-25*p; F=(M2(e,t),M2s(e,t)); g=abs(mp.sqrt(c/k))/10**12
            J=mp.matrix([[F[1],(M2(e,t+h)-M2(e,t-h))/(2*h)],[(M2s(e+g,t)-M2s(e-g,t))/(2*g),(M2s(e,t+h)-M2s(e,t-h))/(2*h)]])
            D=mp.lu_solve(J,-mp.matrix(F)); e+=D[0]; t+=D[1]
            if abs(D[0])<mp.mpf(10)**-30*p and abs(D[1])<mp.mpf(10)**-30: break
        out.append((e,t-T,abs(M2(e,t)),abs(M2s(e,t))))
    return j,T,out
if __name__=="__main__":
    X=[-6,-3,-1,0,1,2,4]
    with Pool(12) as p:
        R=p.map(zero,[(ex,i,x) for ex in (1,2) for i in (1,2,3) for x in X],chunksize=1); B=p.map(branch,range(5,16),chunksize=1)
    for ex in (1,2):
        for i in (1,2,3): print("M%d, i=%d: t_1 for s_1-1=10^x, x=%s: "%(ex,i,",".join(map(str,X)))+", ".join(mp.nstr(r[3],8) for r in R if r[:2]==(ex,i))+"  (t_1-m_i^2 at x=4: %s)"%mp.nstr([r[4] for r in R if r[:2]==(ex,i)][-1],3))
    print("M2: t^(1)=%s; branch points next to the pole s=1-2^-j: t*-t^(1) (s*-1), twice"%mp.nstr(B[0][1],12))
    for j,T,o in B: print("  j=%2d: "%j+";  ".join("%s (%s)"%(mp.nstr(b,6),mp.nstr(a,6)) for a,b,_,_ in o)+"   |M|,|M_s| <= %s"%mp.nstr(max(max(x[2],x[3]) for x in o),2))
