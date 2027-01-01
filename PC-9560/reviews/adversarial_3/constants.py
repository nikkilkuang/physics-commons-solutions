# independent recomputation of the constants of Prop. 4.4 (Steps 3,4), 4.4, 4.6, Remark 6; exact/interval style
from mpmath import mp, mpf, iv, pi, sqrt, log, exp
mp.dps = 40
ok=True
def chk(name,c):
    global ok
    ok = ok and bool(c)
    print(("ok   " if c else "FAIL ")+name)
Q=mpf
# the worst cases are functions of v=1/theta in (0,1]; A0max(theta)=1e-7 exp(-80 theta^2)
def A0max(th): return Q(10)**-7*exp(-80*th**2)
ths=[Q(1)+Q(k)/50 for k in range(0,200)]+[Q(10),Q(30)]
chk("eta0<eta1", all(Q('0.7')*th**Q('-1.5')*sqrt(A0max(th))<1/(800*th) for th in ths))
chk("s<=1.003A0", 1/(1-Q(2)/800)<Q('1.003'))
# (3g)
for th in ths:
    A=A0max(th); ys=sqrt(Q('1.003')*A); e1=1/(4*sqrt(th)); h1=1/(800*th); h0=Q('0.7')*th**Q('-1.5')*sqrt(A)
    I=(e1**2*A/(Q('2.02')*th*ys))*log((3*e1+th*h1*ys/A)/(3*e1+th*h0*ys/A))
    if not I>Q('1.2')*ys: print("FAIL 3g",th,I/ys); ok=False
print("3g min ratio", min((( (1/(16*th))*A0max(th)/(Q('2.02')*th*sqrt(Q('1.003')*A0max(th))))*log((3/(4*sqrt(th))+sqrt(Q('1.003'))/(800*sqrt(A0max(th))))/(3/(4*sqrt(th))+Q('0.7')*sqrt(Q('1.003'))/sqrt(th))))/sqrt(Q('1.003')*A0max(th)) for th in ths))
b1=1/(48*pi)
chk("beta1", b1<Q('0.00664'))
chk("2eta1+beta1", Q(2)/800+b1<Q('0.00914'))
chk("4eta1+beta1", Q(4)/800+b1<Q('0.01164'))
chk("1.0092/0.98<=1.03", Q('1.0092')/Q('0.98')<=Q('1.03'))
chk("0.3*1.03<0.31 and average", Q('0.3')*Q('1.03')<Q('0.31') )
chk("y_i", 9*Q('3.1e5')*Q('1.003e-7')<=Q('0.3'))
chk("theta^3 e^{-80 th^2}", all(Q('0.3')*th**3*exp(-80*th**2)<=Q(10)**-30 for th in ths))
chk("Sigma_i term", Q('1.0092')*Q('1.003')/2<Q('0.507'))
chk("2pi+0.507<6.791", 2*pi+Q('0.507')+Q(10)**-14<Q('6.791'))
chk("s+ <=1.5A0", (1+Q('0.0092')/Q('0.7'))*Q('1.003')<Q('1.5'))
chk("3pi/6.8", 3*pi/Q('6.8')>=Q('1.385'))
chk("25>=3pi*1.5", 25>=3*pi*Q('1.5'))
chk("36", 5*sqrt(1/Q('0.0199'))<36)
chk("0.0092/0.7", Q('0.0092')/Q('0.7')<Q('0.0132'))
chk("I0 cost", Q('1.385')*Q(10)**-4/Q('0.0199')<=Q('0.007'))
import itertools
for k in range(1,1001):
    v=Q(k)/1000
    L=(1+Q('0.0132')*v)*exp(Q('0.007')*v)*(Q('0.3')/(1+Q('0.6925')*v)+Q('0.01')*v)
    if not L<=Q('0.3')-Q('0.106')*v: print("FAIL 4g upper",v); ok=False
    if not L<Q('0.3')-Q('0.0415')*v: print("FAIL 4g",v); ok=False
chk("lower", Q('0.0117')+Q('0.0206')<=Q('0.0323') and Q('0.0323')+Q('0.0092')<=Q('0.0415') and Q('0.02')*Q('1.03')<=Q('0.0206') and Q('1.0132')<=Q('1.02'))
# remark 6 numbers
for k in range(1,26):
    r=Q(k)/100; h=r*r/4
    if not sqrt((1+h)**2-r*r)+r*r/8<1: print("FAIL phi",r); ok=False
    for j in range(0,11):
        s0=1+h*Q(j)/10
        cap=2*pi*s0**2*(1-sqrt(1-(r/s0)**2))
        if not cap<Q('3.3')*r*r: print("FAIL cap",r,s0); ok=False
# level surfaces of y3+|y'|^2/8
mn=min( (Q(1)/2)/sqrt(1+x*x/16)-(x*x/64)/(1+x*x/16)**Q('1.5') for x in [Q(k)/400 for k in range(101)])
chk("H level >0.49 (min=%s)"%mp.nstr(mn,8), mn>Q('0.49'))
chk("(2 sin 1/2)^2>0.91", (2*mp.sin(Q(1)/2))**2>Q('0.91'))
print("ALL OK" if ok else "SOME FAILED")
