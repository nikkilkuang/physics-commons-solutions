"""Referee D: Corollary 8.2(c) (and the numerical constants in (a),(b)) in multiprecision arithmetic."""
from mpmath import mp, mpf, sqrt, log, quad, inf
mp.dps=2500
f=lambda x:x*x/(1+sqrt(1-x*x))            # 1-sqrt(1-x^2), stable form
g=lambda x:2*f(x); f1=lambda x:x/sqrt(1-x*x); 
r0=mpf(1)/34
print("slope at 1/17 <= 1/16:", f1(mpf(1)/17)<=mpf(1)/16, mp.nstr(f1(mpf(1)/17),6))
# x^2<=g<=2x^2 and g(x)<=x^2(1+x^2) on (0,1]
print("x^2<=g<=2x^2, g<=x^2(1+x^2):", all(x*x<=g(x)<=2*x*x and g(x)<=x*x*(1+x*x) for x in [mpf(j)/1000 for j in range(1,1001)]))
# (b): box constants
print("(b) box: 3/128+9/128+1/181+1/128 =",float(mpf(13)/128+mpf(1)/181),"<= 1/8 ; (1/32)^(3/2)<=1/181:", mpf(1)/32**1 and (mpf(1)/32)**mpf('1.5')<=mpf(1)/181)
for al in (mpf(1)/6, mpf(1)/10):
    L=mpf('5.5')/al**2; eps2=mpf(1)/8
    print(f"alpha={float(al):.4f}, L={float(L):.1f} (5/alpha^2={float(5/al**2):.1f})")
    xs=[mpf(2)**(-L*k) for k in range(1,5)]
    for k,x in enumerate(xs,1):
        d=g(x); h=d**(mpf(2)/3); b=eps2*mpf(2)**(-k)
        ok=[x<=r0/8, h<=x/4, (g(x-h)>=mpf(2)/3*d) and (g(x+h)>=mpf(2)/3*d), (k==1 or x<=xs[k-2]/4)]
        Q1=f1(x)/d**mpf('.25')                                    # slope of the circle at x_k over delta_k^(1/4)
        gapmin=(g(x-h)-b*d**mpf('1.5'))/d
        # omega_k: L2 norm of the curvature-type second derivative (1-x^2)^(-3/2) on (0,2x_k), both circles
        om=2*sqrt(2*x)                                            # (1-x^2)^(-3/2)=1+O(x^2)
        Lam=min(d**(-al**2/10), om**(-mpf(1)/4)); which='delta' if d**(-al**2/10)<=om**(-mpf(1)/4) else 'omega'
        low=mpf('.5')*mpf(2)**(L*al**2*k/5)
        print(f"  k={k}: log10 x_k={float(log(x,10)):.1f} admissible {ok}  (Q1) slope/d^(1/4)={mp.nstr(Q1,3)}  (Q2) min gap/d={mp.nstr(gapmin,5)}  Lambda_k={mp.nstr(Lam,5)} ({which}) >= {mp.nstr(low,5)}: {Lam>=low}  b_k Lambda_k={mp.nstr(b*Lam,4)}")
    kk=1
    while eps2*mpf(2)**(-kk)*mpf('.5')*mpf(2)**(L*al**2*kk/5)<1: kk+=1
    print("  first k with (lower bound for) b_k Lambda_k>=1:",kk)
