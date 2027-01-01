"""Exponent bookkeeping and numerical constants for drafts/lemmaNT.md.
All scales are powers of rho (up to absolute constants and logs); we store exponents as Fractions.
A quantity rho^e is small iff e > 0.  'A <= C rho^f' holds iff exponent(A) >= f."""
from fractions import Fraction as Fr
import math
a = Fr(1,10000)
K=-a; M=-(K+1); r1=Fr(1,2); R=K+r1; rb=5*a+r1; d=rb; kappa=Fr(1,10); mu=Fr(1,20); dj=Fr(7,20); Lg=-20*a
Md=M+d
checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
ck("order rho<<rb<<r1<<R", 1>rb>r1>R>0)
ck("Md exponent = -1/2+6a", Md==-Fr(1,2)+6*a and Md<0)
ck("d/rho exponent = -1/2+5a", d-1==-Fr(1,2)+5*a)
ck("(Md)^(-1/3) <= mu", -Md/3>=mu and -Md/3==Fr(1,6)-2*a)
ck("kappa^(1/2) = mu", kappa/2==mu)
N=(d-1)/2
sigma=-Md
ck("sigma exponent 1/2-6a", sigma==Fr(1,2)-6*a)
ck("sigma*N <= rho^(1/4-4a)", sigma+N>=Fr(1,4)-4*a)
ck("sigma^2/dj^2 = rho^(3/10-12a)", 2*sigma-2*dj==Fr(3,10)-12*a)
ck("1/(M^2 dj^2 d^2) = rho^(3/10-12a)", -2*Md-2*dj==Fr(3,10)-12*a)
ck("1/(Md) small", -Md>Fr(1,200))
removed={"kappa":kappa,"1/(Md)^2":-2*Md,"mu^(1/5)":mu/5,"mu^(1/2)rho^(-1/100)":mu/2-Fr(1,100),
 "K/Lg^2":K-2*Lg,"1/(Md)":-Md,"shift":Fr(3,10)-12*a,"shadow":Fr(1,4)-4*a}
ck("K Lg^-2 = rho^(39a)", removed["K/Lg^2"]==39*a)
ck("all removed sets <= rho^(39a)", min(removed.values())==39*a)
ck("other exponents >= 1/200", all(v>=Fr(1,200) for k,v in removed.items() if k!="K/Lg^2"))
ck("Lg*rho^(39a) = rho^(19a)", Lg+39*a==19*a)
ck("N*dj <= rho^(19a)", N+dj>=19*a)
ck("rho^(1/100) <= rho^(39a)", Fr(1,100)>=39*a)
ck("number of squares (R/rb)^2 = rho^(-12a)", 2*(R-rb)==-12*a)
ck("number of squares * rho^(38a) small", 2*(R-rb)+38*a>0)
ck("bad angles K rb/r1 = rho^(4a)", K+rb-r1==4*a)
ck("(rb/r0)^2 = rho^(10a) (times L^6)", 2*(rb-r1)==10*a)
ck("s=mu^(3/5): s^(-1/2)mu^(1/2)=mu^(1/5)=s^(1/3)", -Fr(3,10)+Fr(1,2)==Fr(1,5)==Fr(3,5)/3)
# numerical constants
ck("(1-2^-1/2)^2>=1/16", (1-2**-.5)**2>=1/16 and (2**.5-1)**2>=1/16)
ck("4pi+3/4<14", 4*math.pi+.75<14)
ck("2/(1-rho)<=3 for rho<=1/16", 2/(15/16)<=3)
ck("tangential wedge 1/4-(2/5)^2=9/100", abs(.25-.16-.09)<1e-15)
ck("f_i window lower", (math.sqrt(19/20)-1/15)**2>=4/5)
ck("f_i window upper", (math.sqrt(21/20)+1/15)**2<=6/5)
ck("q3 lower bound", (361/400)**2-(41/400)**2>4/5)
ck("inner product 41/400", abs(1/20+1/20+1/400-41/400)<1e-15)
ck("w3: 17/20-1/5>3/5", 17/20-1/5>3/5)
ck("q3(y)>3/5>1/2", 4/5-1/5>1/2)
ck("normal part 1/40+1/50<1/20", 1/40+1/50<1/20)
ck("half diagonal 11/20*sqrt2<4/5<171/200", 11/20*2**.5<4/5<171/200)
ck("21/40<11/20", 21/40<11/20)
ck("op norm sqrt2/40<1/20", 2**.5/40<1/20)
ck("(6.4): (6/5)*2=12/5<4", 12/5<4)
ck("square area .9/64>1/128", .9/64>1/128)
ck("3/2*sqrt2/8<3/10", 1.5*2**.5/8<.3 and .3*math.sqrt(1.1)<.5)
ck("class distance 4*sqrt(.9)>3", 4*math.sqrt(.9)>3)
ck("dipole balls: sqrt2-1/2>9/10", 2**.5-.5>.9)
ck("w3 barrier", 3/5*(1+2/3)<=1 and 3/5*32/5<4 and .96>.9)
ck("v0 bound 1/(1-rho)<2",16/15<2)
ok=all(c for _,c in checks)
for n,c in checks: print(("ok   " if c else "FAIL "),n)
print("ALL OK" if ok else "SOME FAILED", len(checks))
