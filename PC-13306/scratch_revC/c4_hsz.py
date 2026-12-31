# dictionary to HSZ (4.3): a_H = 2-2al, G(z)=|z|^{-(2-a_H)}, h=1/2, Theta+=th2, Theta-=-th1, theta -> -theta
from mpmath import mp, mpf, gamma, sin, pi, sqrt, besselk, beta, matrix, eye, norm
mp.dps=30
for al in (mpf('0.05'),mpf('0.1'),mpf(1)/6):
    aH=2-2*al; h=mpf(1)/2
    b1=lambda x: 2*sin(pi*aH/2)*gamma(aH-1)*x**(1-aH)                                                  # (3.7), 1<a_H<2
    b2=lambda x: 2*sqrt(pi)/gamma((2-aH)/2)*(4*h)**((aH-1)/2)*x**((1-aH)/2)*besselk((aH-1)/2,2*h*x)     # transform of (z^2+4h^2)^{-(2-aH)/2}; HSZ (3.10) states it with Gamma((1-a)/2)?
    v5=gamma(mpf(1)/2)*gamma((1-aH)/2)/gamma(mpf(1)/2+(1-aH)/2)*(2*h)**(aH-1); v4=0
    a=-sqrt(pi)*gamma(al-mpf(1)/2)/gamma(al)
    p=lambda x:2*gamma(1-2*al)*sin(pi*al)*x**(2*al-1)
    q=lambda x:2*sqrt(pi)/gamma(al)*(x/2)**(al-mpf(1)/2)*besselk(mpf(1)/2-al,x)
    for (t1,t2) in ((1,1),(1,2),(mpf('0.4'),3)):
        Tp,Tm=-t2,t1      # theta -> -theta
        v=(Tp-Tm)/2*(v5-v4)
        for x in (mpf('0.4'),mpf('1.3')):
            H=matrix([[-v+Tm*b1(x),Tp*b2(x)],[Tm*b2(x),v+Tp*b1(x)]])      # ordering (psi,phi)=(lower,upper)
            A=matrix([[t1*p(x),-t2*q(x)],[t1*q(x),-t2*p(x)+(t1+t2)*a]])
            D=A-H; print(float(al),(float(t1),float(t2)),float(x),"b1-p=%.1e b2-q=%.1e"%(b1(x)-p(x),b2(x)-q(x)),"offdiag %.1e %.1e"%(D[0,1],D[1,0]),"diag diff %.1e"%(D[0,0]-D[1,1]),"common drift/((t1+t2)a/2)=%.6f"%(D[0,0]/((t1+t2)*a/2)))
