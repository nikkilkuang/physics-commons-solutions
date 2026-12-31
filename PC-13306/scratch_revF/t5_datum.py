# own multiprecision check of the explicit datum of Corollary 8.2(c): admissibility, (Q1)-(Q3), box condition, b_k Lambda_k
import sys; sys.set_int_max_str_digits(0)
from mpmath import mp, mpf, sqrt, log, quad, floor
mp.dps=60
def run(ks):
    for k in ks:
        L=2**(k+3); mp.dps=int(0.31*L*6)+60
        x=mpf(2)**(-L)
        # g = 2-2 sqrt(1-x^2) = 2x^2/(1+sqrt(1-x^2)) (stable form)
        g=lambda y:2*y*y/(1+sqrt(1-y*y)); d=g(x)
        w=d**(mpf(2)/3); r0=mpf(1)/34
        c1=w<=x/4; c2=g(x-w)>=2*d/3 and x-w>0; c3=x<=r0/8
        sl=x/sqrt(1-x*x); Q1=sl/d**mpf('0.25')          # slope of both circles at x_k
        # omega_k: ||f''||_{L2(0,2x)} for the two circles, f''=(1-y^2)^(-3/2)
        om=2*sqrt(2*x)*(1-(2*x)**2)**mpf('-0.75')        # upper bound
        out=[]
        for al in (mpf(1)/6,mpf(1)/10,mpf(1)/100):
            lam1=-al**2/10*log(d,2); lam2=-log(om,2)/4
            lb=-k-2+min(lam1,lam2)                      # b_k = 2^{-k}/4
            out.append(mp.nstr(lb,7))
        print(k,'adm',c1,c2,c3,'window ratio',mp.nstr(w/x,3),'min g/d',mp.nstr(g(x-w)/d,6),'slope/d^(1/4)',mp.nstr(Q1,3),'log2(b Lam) 1/6,1/10,1/100:',out)
run(range(1,11))
# large k with logs only
for al in (mpf(1)/6,mpf(1)/10,mpf(1)/20,mpf(1)/100):
    for k in range(1,60):
        L=mpf(2)**(k+3); lam1=al**2/10*(2*L); lam2=(L-3)/8   # log2 d = -2L (+tiny), log2 om ~ (3-L)/2
        if -k-2+min(lam1,lam2)>=0: print('alpha',mp.nstr(al,4),'first k with b_k Lambda_k>=1:',k,' and stays:',all(-kk-2+min(al**2/10*2*mpf(2)**(kk+3),(mpf(2)**(kk+3)-3)/8)>=0 for kk in range(k,80))); break
# box condition in the proof of 8.2(b)
print('box:',3/128+9/128+(1/32)**1.5+1/128,'<= 1/8;  (1/32)^1.5=1/',32**1.5)
