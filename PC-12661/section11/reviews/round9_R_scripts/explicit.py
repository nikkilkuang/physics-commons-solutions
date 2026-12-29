# explicit admissible values for the constants of 11.6 (sample data numbers), to see that each can be written down
# from quantities chosen EARLIER; then test the inequalities they are supposed to imply.
import math, itertools, random
random.seed(1)
def run(mplus,IH,n):              # IH = \oint_sigma H^+ dl (data)
    h=min(n**-3.,1/12)
    C12=2*(16*math.pi*mplus+2+4*math.pi*IH)
    worst=0
    for _ in range(20000):
        Lam=10**random.uniform(0,12); 
        # largest E allowed by (11.6) with A_ax<=h, A_r<=h(1+E+A_ax), err_R<=h, err_e<=h(1+E+A_ax), \oint rho H <= Lam*IH
        rhs0=16*math.pi*mplus+5*h+5*h*(1+h)+h+h*(1+h)+4*math.pi*IH*Lam
        Emax=rhs0/(1-6*h); worst=max(worst,Emax/(C12*Lam))
    # final step: E+2P<=16pi m+6h+6h(1+h)+6hE+4pi h Lam, Lam<=1+P/(2pi^2)
    a=1-6*h; b=2-4*math.pi*h/(2*math.pi**2)
    r=16*math.pi*mplus+6*h+6*h*(1+h)+4*math.pi*h
    return worst,r/a-(16*math.pi*mplus),r/b
for mp,IH in [(0,0),(0,10),(1,30),(10,1e3),(1e3,1e5)]:
    for n in [10,30,100,1000]:
        w,ex,P=run(mp,IH,n)
        print("m+=%g IH=%g n=%d: max E/(C12 Lambda)=%.3f (<=1), E-16pi m+ <= %.4g (<=3 needed), P<=%.4g"%(mp,IH,n,w,ex,P))
# crude bound: j_a thresholds with A_ax<=32(l1/ja)^2(105.6 ja R+2E)
def crude(mplus,IH,R,l1,h):
    ja=max(1e2*l1,4e4*l1**2,1)   # j_a(R,l1) for the crude bound
    q=32*(l1/ja)**2
    # E<=16pi m + (5+5h+h)A + (5h+h)(1+E)+ h +16 pi R IH ; A<=q(105.6 ja R+2E)
    k=5+6*h; c0=16*math.pi*mplus+k*q*105.6*ja*R+6*h+h+16*math.pi*R*IH
    c1=k*q*2+6*h
    E=c0/(1-c1); B=E/(1+R)
    ja2=ja
    while 32*(l1/ja2)**2*(105.6*ja2*R+2*E)>h: ja2*=2
    return c1,B,ja,ja2
for R in [1e2,1e6,1e12]:
    print("R=%g: coefficient of E %.3f (<1/2), E/(1+R)<=%.4g, j_a crude %.3g, j_a final %.3g"%((R,)+crude(1,30,R,20,1e-3)))
