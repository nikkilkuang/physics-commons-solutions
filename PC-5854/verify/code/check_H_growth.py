"""H. Constants in Section 11 (growth of alphabar).
H1: |c_n/c_0| = rho^n sqrt( e^{-2 pi nu n} (1/4+y_0^2)/(1/4+y_n^2) cosh(pi y_n)/cosh(pi y_0) ), y_n = nu(2n+1)-m, for the c_n of test_growth.py.
H2: the bound sum_{n>=1}|c_n/c_0| <= sqrt(1+4(m-nu)^2) rho/(1-rho) with rho = cosh(pi(m-nu))/cosh(pi(m+nu)), evaluated at the LOWER bound
    nu_-(m) for nu from the trial function: nu^2 >= (3/4)m^2-m-1/4+m/(m+1)+(m^2/4)<cos^2>; <cos^2> for the harmonic l=m, spin -1.
H3: distributional formula (1/2pi) int e^{-i xi t}(xi+i0)^{-a} dxi = e^{-i pi a/2} t^{a-1}/Gamma(a) (tested as int_0^oo e^{i xi t}t^{a-1}dt).
H4: the constants as written after (11.3): (-2i)^{-k} t^{-1/2} W_{k,i nu}(-2it) = A t^{i nu}+B t^{-i nu}+O(t) as t -> 0, k = im-1 (horizon end), im+1 (infinity), for s = -1."""
import mpmath as mp
mp.mp.dps=30; ok=True; I=mp.mpc(0,1)
def cn(m,nu,n):
    AB=lambda e,sg:(lambda ka: mp.power(-2*I,mp.mpf(1)/2+sg*I*nu-ka)*mp.gamma(-2*sg*I*nu)/mp.gamma(mp.mpf(1)/2-sg*I*nu-ka))(I*m+e)   # s=-1: kappa_e = i m - e s
    AL,AR,BL,BR=AB(-1,1),AB(1,1),AB(-1,-1),AB(1,-1); r=BL*BR/(AL*AR); al=mp.mpf(3)/2-I*m+I*nu*(2*n+1)
    return r**n*mp.power(mp.mpf(m)/2,-I*nu*(2*n+1))*mp.power(2,-al)*mp.exp(-I*mp.pi*al/2)/mp.gamma(al)/(2*I*nu*AL*AR),abs(r)
err=0
for m,nu in ((1,mp.mpf('0.38390921')),(2,mp.mpf('1.3360573')),(3,mp.mpf('2.1979563')),(5,mp.mpf('3.9'))):
    rho=mp.cosh(mp.pi*(m-nu))/mp.cosh(mp.pi*(m+nu)); c0,ar=cn(m,nu,0); err=max(err,abs(ar*mp.exp(2*mp.pi*nu)/rho-1)); y=lambda n: nu*(2*n+1)-m
    for n in (1,2,3,6):
        c,_=cn(m,nu,n); f=rho**n*mp.sqrt(mp.exp(-2*mp.pi*nu*n)*(mp.mpf(1)/4+y(0)**2)/(mp.mpf(1)/4+y(n)**2)*mp.cosh(mp.pi*y(n))/mp.cosh(mp.pi*y(0)))
        err=max(err,abs(abs(c/c0)/f-1)); ok&=abs(c/c0)<=rho**n*mp.sqrt(1+4*(m-nu)**2)*(1+mp.mpf(10)**-20)
ok&=err<1e-20; print('H1 max relative error',mp.nstr(err,3),ok)
def cos2(m):                                                          # |Y|^2 for l=m, s=-1 is prop. to (1-c)^(m-1)(1+c)^(m+1)
    B=lambda p,q: mp.beta(p,q); w=lambda f: mp.quad(lambda c:(1-c)**(m-1)*(1+c)**(m+1)*f(c),[-1,0,1]); return w(lambda c:c*c)/w(lambda c:1),w(lambda c:c)/w(lambda c:1)
print('H2  m   nu_-(m)    rho(nu_-)     bound for sum |c_n/c_0|    <cos>-1/(m+1)')
for m in (1,2,3,4,6,10,20):
    c2,c1=cos2(m); nm=mp.sqrt(mp.mpf(3)/4*m*m-m-mp.mpf(1)/4+mp.mpf(m)/(m+1)+mp.mpf(m*m)/4*c2); rho=mp.cosh(mp.pi*(m-nm))/mp.cosh(mp.pi*(m+nm)); b=mp.sqrt(1+4*(m-nm)**2)*rho/(1-rho)
    ok&=b<mp.mpf('0.5') and abs(c1-mp.mpf(1)/(m+1))<1e-15; print('   %3d  %s  %s  %s   %s'%(m,mp.nstr(nm,8),mp.nstr(rho,5),mp.nstr(b,5),mp.nstr(c1-mp.mpf(1)/(m+1),2)))
c2,_=cos2(1); print('    m=1: <cos^2> = %s (exact 2/5), nu_-^2 = 1/10'%mp.nstr(c2,12)); ok&=abs(c2-mp.mpf(2)/5)<1e-15
a=mp.mpf('0.6')+mp.mpf('0.7')*I; xi=mp.mpf('1.3'); eta=mp.mpf('0.4'); lhs=mp.quad(lambda t: mp.exp(I*(xi+I*eta)*t)*t**(a-1),[0,.01,.1,1,5,20,60]); rhs=mp.gamma(a)*mp.exp(I*mp.pi*a/2)*mp.power(xi+I*eta,-a)
print('H3',mp.nstr(abs(lhs-rhs),3)); ok&=abs(lhs-rhs)<1e-8
for m,nu in ((1,mp.mpf('0.38390921')),(2,mp.mpf('1.3360573')),(3,mp.mpf('2.1979563'))):
    e4=0
    for k in (I*m-1,I*m+1):
        A=(-2*I)**(0.5+I*nu-k)*mp.gamma(-2*I*nu)/mp.gamma(0.5-I*nu-k); B=(-2*I)**(0.5-I*nu-k)*mp.gamma(2*I*nu)/mp.gamma(0.5+I*nu-k)
        for t in (mp.mpf(10)**-12,mp.mpf(10)**-9): H=(-2*I)**(-k)*t**(-0.5)*mp.whitw(k,I*nu,-2*I*t); e4=max(e4,abs(H/(A*t**(I*nu)+B*t**(-I*nu))-1)/t)
    ok&=e4<100; print('H4 m=%d: |W-formula/(A t^(i nu)+B t^(-i nu))-1|/t <= %s'%(m,mp.nstr(e4,3)))
print('ALL PASS' if ok else 'SOME CHECK FAILED')
