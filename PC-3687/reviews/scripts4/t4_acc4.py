# example C of t4_acc.py (residue at m_j^2 = c_j (1+t)^(j-1), m_j^2=1-2^(1-j)), i=2,3: bracketed version of t4_acc2.py
import mpmath as mp
mp.mp.dps=60
mC=lambda j: 1-mp.mpf(2)**(1-j)
def M1(t):
    return sum(mp.mpf(2)**(-j*j)*((1+t)**(j-1)/(1-mC(j))+mp.mpf(2)**(j-1)/(t-mC(j))) for j in range(1,60))
for i in (1,2,3):
    a,b=mC(i),mC(i+1); lo,hi=a+(b-a)*mp.mpf('1e-9'),b-(b-a)*mp.mpf('1e-9')
    assert M1(lo)>0>M1(hi)
    for _ in range(190):
        m=(lo+hi)/2
        if M1(m)>0: lo=m
        else: hi=m
    ti=lo; print('i=%d: a zero function tends to m_inf^2=1 at t^(i)=%s in (%s,%s)'%(i,mp.nstr(ti,18),mp.nstr(a,5),mp.nstr(b,5)))
    for j in range(i+4,i+13):
        def Mh(s,t): return sum(mp.mpf(2)**(-l*l)*((1+t)**(l-1)*((s-mC(j))/(s-mC(l)) if l!=j else 1)+(1+s)**(l-1)*(s-mC(j))/(t-mC(l))) for l in range(1,60))
        def Hreg(s,t): return sum(mp.mpf(2)**(-l*l)*(((1+t)**(l-1)/(s-mC(l)) if l!=j else 0)+(1+s)**(l-1)/(t-mC(l))) for l in range(1,60))
        tj=ti
        for _ in range(12): tj-=Hreg(mC(j),tj)/mp.diff(lambda t: Hreg(mC(j),t),tj)
        Ht=mp.diff(lambda t: Hreg(mC(j),t),tj); Hs=mp.diff(lambda s: Hreg(s,tj),mC(j)); cR=mp.mpf(2)**(-j*j)*(1+tj)**(j-1)
        u=mp.sqrt(cR/Hs); dt=-2*mp.sqrt(cR*Hs)/Ht
        sol=mp.findroot(lambda s,t:[Mh(s,t),mp.diff(lambda z: Mh(z,t),s)],(mC(j)+u,tj+dt),tol=1e-40)
        print('   j=%2d branch point t*-t^(i)=%s, zero value there minus m_inf^2: %s'%(j,mp.nstr(sol[1]-ti,6),mp.nstr(sol[0]-1,6)))
