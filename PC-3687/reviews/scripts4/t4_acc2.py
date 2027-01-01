# continuation of t4_acc.py: C at large s0 with a fine grid near m_i^2; branch points near the points where a zero function tends to m_inf^2=1
import mpmath as mp
mp.mp.dps=60
g=mp.euler
mC=lambda j: 1-mp.mpf(2)**(1-j)
def MC(s,t,J=60):
    r=mp.mpf(0)
    for j in range(1,J):
        c=mp.mpf(2)**(-j*j)
        r+=c*((1+t)**(j-1)/(s-mC(j))+(1+s)**(j-1)/(t-mC(j)))
    return r
print('C, large s0: t0-m_i^2 in (0,length) by the sign change +inf -> -inf')
for i in (1,2,3):
    for s0 in (mp.mpf(10)**8,mp.mpf(10)**12):
        mp.mp.dps=260
        # solve for delta=t0-m_i^2 : c_i R_i(s0)/delta = -(rest)  (fixed point, rest is regular at t=m_i^2)
        d=mp.mpf(10)**-20
        def rest(d):
            t=mC(i)+d; r=mp.mpf(0)
            for j in range(1,120):
                c=mp.mpf(2)**(-j*j)
                r+=c*(1+t)**(j-1)/(s0-mC(j))
                if j!=i: r+=c*(1+s0)**(j-1)/(t-mC(j))
            return r
        for _ in range(60): d=-mp.mpf(2)**(-i*i)*(1+s0)**(i-1)/rest(d)
        res=mp.mpf(2)**(-i*i)*(1+s0)**(i-1)/d+rest(d)
        print('  i=%d s0=%s: t0-m_i^2=%s  residual/scale %s'%(i,mp.nstr(s0,3),mp.nstr(d,6),mp.nstr(abs(res/rest(d)),3)))
mp.mp.dps=60
# point t^(i) where a zero function tends to 1:  M(1,t)=0  (for C the sums converge at s=1)
def M1(t):
    r=mp.mpf(0)
    for j in range(1,60):
        c=mp.mpf(2)**(-j*j)
        r+=c*((1+t)**(j-1)/(1-mC(j))+mp.mpf(2)**(j-1)/(t-mC(j)))
    return r
for i,x0 in ((1,mp.mpf('0.4316')),(2,mC(2)+mp.mpf('0.2459')),(3,mC(3)+mp.mpf('0.12493'))):
    ti=mp.findroot(M1,x0); print('C, i=%d: t^(i)=%s, inside (m_i^2,m_{i+1}^2)=(%s,%s)'%(i,mp.nstr(ti,15),mp.nstr(mC(i),5),mp.nstr(mC(i+1),5)))
    # branch points: (s-m_j^2)M=0 and d/ds=0
    out=[]
    for j in range(i+3,i+14):
        def Mh(s,t):
            r=mp.mpf(0)
            for l in range(1,60):
                c=mp.mpf(2)**(-l*l)
                r+=c*((1+t)**(l-1)*((s-mC(j))/(s-mC(l)) if l!=j else 1)+(1+s)**(l-1)*(s-mC(j))/(t-mC(l)))
            return r
        # start: local model  c_j R_j(t)/u + H_t (t-tj) + H_s u = 0
        Hreg=lambda s,t: sum(mp.mpf(2)**(-l*l)*(((1+t)**(l-1)/(s-mC(l)) if l!=j else 0)+(1+s)**(l-1)/(t-mC(l))) for l in range(1,60))
        tj=mp.findroot(lambda t: Hreg(mC(j),t),ti)
        Ht=mp.diff(lambda t: Hreg(mC(j),t),tj); Hs=mp.diff(lambda s: Hreg(s,tj),mC(j)); cR=mp.mpf(2)**(-j*j)*(1+tj)**(j-1)
        u=mp.sqrt(cR/Hs); dt=-2*mp.sqrt(cR*Hs)/Ht
        try:
            sol=mp.findroot(lambda s,t:[Mh(s,t),mp.diff(lambda z: Mh(z,t),s)],(mC(j)+u,tj+dt),tol=1e-40)
            out.append((j,mp.nstr(sol[1]-ti,6),mp.nstr(sol[0]-1,6)))
        except Exception as e: out.append((j,'fail',str(e)[:40]))
    for o in out: print('   j=%d  t*-t^(i)=%s   s*-1=%s'%o)
