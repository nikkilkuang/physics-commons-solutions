# crude bound of E and A_ax<=h: worst case of the linear inequalities in 6.6/11.6, for parameters of the size of 11.6 (logs where needed)
import math
def run(n,CH,C61,C64,Cerr,m,R,h,ja,eps_c):
    lam1=math.log(2*n*math.exp(n))+1
    a=C61*(lam1/ja)**2            # A_ax <= a (ja R + E)
    # A_r <= h(1+E+A_ax);  err_R<=h ; err_eps <= eps_c (1+E+A_ax)
    # E <= 16 pi m + 5A_ax + 5 A_r + CH*4R + h + eps_c(1+E+A_ax)
    k=5+5*h+eps_c
    coef=k*a+5*h+eps_c
    rhs=16*math.pi*m+k*a*ja*R+5*h+CH*4*R+h+eps_c
    if coef>=1: return None
    E=rhs/(1-coef); return E,a*(ja*R+E),2*(16*math.pi*m+4*CH*R+1)
for n in (5,10):
    for R in (1e4,1e12):
        h=n**-3; lam1=math.log(2*n*math.exp(n))+1
        for fac in (1e-3,1,1e3):
            ja=fac*200*lam1**2*R/h
            r=run(n,3.,64*math.pi*4.2,1.,1.,1.,R,h,ja,1/8)
            print('n=%d R=%.0e ja=%.1e: '%(n,R,ja), 'not absorbed' if r is None else 'E<=%.3e  A_ax<=%.2e (h=%.1e, ok=%s)  2(16 pi m+4 C_H R+1)=%.3e, E below: %s'%(r[0],r[1],h,r[1]<=h,r[2],r[0]<=r[2]))
