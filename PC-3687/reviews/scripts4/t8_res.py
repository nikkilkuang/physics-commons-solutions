import sympy as sp
t=sp.symbols('t')
R1=sp.Rational(3,16)*(6*t**2+7*t-4); R2=sp.Rational(3,64)*(30*t**3+77*t**2+33*t-4)
print('res I',sp.resultant(R1,R2,t))
Q1=sp.Rational(3,2)*t**2+sp.Rational(3,8)*t-sp.Rational(79,400); Q2=sp.Rational(5,2)*t**3+sp.Rational(15,4)*t**2+sp.Rational(15,8)*t+sp.Rational(23,80)
print('res II',sp.resultant(Q1,Q2,t))
# residues from definitions
z=sp.symbols('z')
def a_n(n):  # [v^n] ((1-v/4)/(1-v))^t
    v=sp.symbols('v'); ser=sp.series(sp.exp(t*(sp.log(1-v/4)-sp.log(1-v))),v,0,n+1).removeO(); return sp.expand(ser.coeff(v,n))
def b_n(n):
    v=sp.symbols('v'); ser=sp.series(sp.exp(t*(sp.log(1-v/4)-sp.log(1-v)))/(1-v/4),v,0,n).removeO(); return sp.expand(sp.Rational(3,4)*ser.coeff(v,n-1))
for n,R in ((1,R1),(2,R2)):
    e=sp.expand(((n+sp.Rational(1,2))*(t+sp.Rational(1,2))+1)*n*a_n(n)-b_n(n)); print(n,sp.simplify(e-R)==0)
