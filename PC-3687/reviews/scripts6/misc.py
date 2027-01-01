"""(a) M_III, thin D: the comparison function p sin(pi(s+t))+q sin(pi t) has double zeros only where kappa(t)=(q/p)^2 sin^2(pi t)-1=0.
    Number of zeros of kappa in {0.9<Re t<12, |Im t|<0.25} by the argument principle, and in |t-3/2|<0.05: both 2 (the double zero t=3/2)
    => over every compact K in D={Re t>.9,|Im t|<.25} (p has no zero there) the zeros with large |s| can branch only inside the pairs (x1(n),x2(n)):
    products over complete pairs are single-valued over all of D.
(b) toy chain for Step 0: zero set  union of E_k:  s=c_k-l_k/2 +- sqrt(t-a_k) +- sqrt(a_{k+1}-t)/2,  a_k=-1/k, l_k=sqrt(a_{k+1}-a_k), c_{k+1}=c_k+l_k/2.
    Every zero function satisfies |f'|<=0.75 r^{-1/2}, all singularities have order 2, no zero function has an infinite limit, but 'any of the branches that arrive there' leads to infinity at t=0."""
import mpmath as mp
mp.mp.dps=20
q=lambda t:(t+0.5)**2*mp.mpf(2)**(-t); p=lambda t:(t-1.5)**2+q(t)
kap=lambda t:(q(t)/p(t)*mp.sinpi(t))**2-1
def wind(f,path):
    v=[f(z) for z in path]; return sum(mp.arg(v[i+1]/v[i]) for i in range(len(v)-1))/(2*mp.pi)
def rect(a,b,c,d,N):
    P=[mp.mpc(a+(b-a)*k/N,c) for k in range(N)]+[mp.mpc(b,c+(d-c)*k/60) for k in range(60)]+[mp.mpc(b-(b-a)*k/N,d) for k in range(N)]+[mp.mpc(a,d-(d-c)*k/60) for k in range(61)]
    return P
R=rect(0.9,12.0,-0.25,0.25,2500)
print("(a) zeros of kappa in the strip:",mp.nstr(wind(kap,R),6),"; in |t-3/2|<0.05:",mp.nstr(wind(kap,[1.5+0.05*mp.expjpi(mp.mpf(2*k)/200) for k in range(201)]),6),"; zeros of p in the strip:",mp.nstr(wind(p,R),6))
print("    max |q/p sin(pi t)| on the boundary for Re t>=3:",mp.nstr(max(abs(q(t)/p(t)*mp.sinpi(t)) for t in R if t.real>=3),4))
c=mp.mpf(0); worst=0
for k in range(1,20001):
    a,b=-mp.mpf(1)/k,-mp.mpf(1)/(k+1); l=mp.sqrt(b-a)
    start=c-l/2+0+mp.sqrt(b-a)/2; end=c-l/2+mp.sqrt(b-a)
    worst=max(worst,abs(start-c)); c=end
    if k in (10,100,1000,20000): print("(b) k=%d: t=%s, followed zero s=%s (~ (1/2)log k=%s)"%(k,mp.nstr(b,4),mp.nstr(c,6),mp.nstr(mp.log(k)/2,6)))
print("    continuity at the points a_k:",mp.nstr(worst,3))
import random
random.seed(1); m=0
for _ in range(20000):
    k=random.randint(1,50); a,b=-mp.mpf(1)/k,-mp.mpf(1)/(k+1); t=mp.mpc(random.uniform(-1.2,0.5),random.uniform(-0.6,0.6)); r=min(1,abs(t-a),abs(t-b))
    if r<1e-6: continue
    for e in (1,-1):
        d=1/(2*mp.sqrt(t-a))-e/(4*mp.sqrt(b-t)); m=max(m,abs(d)*mp.sqrt(r))
print("    max |f'| r^(1/2) over random points:",mp.nstr(m,5))
