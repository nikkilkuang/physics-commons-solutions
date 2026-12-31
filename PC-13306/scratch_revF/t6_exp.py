# own list of exponent comparisons for Section 8, derived from my own reading (not from the authors' list); exact, on the whole interval 0<a<=1/6
from sympy import symbols, Rational as Q, solveset, Interval, S, simplify, minimum, factor, limit
a=symbols('a',positive=True)
m=a**2/10                      # M <= delta^(-m)
I=Interval.Lopen(0,Q(1,6))
ex={ # name: exponent difference that must be >0 (strict, a log or a power of log is present) or >=0
 'B2: T M^2 ->0':(2*a-2*m,'>'),
 'B3: M T^(1/3) vs a/2':(2*a/3-m-a/2,'>'), 'B3: (UT)^(1/2) vs a/2':(a-a/2,'>'), 'B3: 1/4 vs a/2':(Q(1,4)-a/2,'>='),
 'B4i: T << d^(4a/3)':(2*a-4*a/3,'>'), 'B4iii: d^(-a)G':(2*a-a-a/2,'>='), 'B4iii: M^2 d^(2a)':(2*a-2*m-a/2,'>='),
 'B4iv: a/2 log vs a/3':(a/2-a/3,'>'), 'B4: 1/4 vs a/3':(Q(1,4)-a/3,'>='),
 'B5: 4R<=R2':(a/4-a/16,'>'), 'B5: R2<=d^-1/2':(Q(1,2)-a/4,'>='),'B5: d R2 <= d^(1/2)':(1-a/4-Q(1,2),'>='),'B5: 2R<=d^-1/4':(Q(1,4)-a/16,'>'),'B5: 2R d<=d^(2/3)/2':(1-a/16-Q(2,3),'>'),
 'D21: a/2-a/4>=a/4':(a/2-a/4-a/4,'>='),'D21: a/3>=a/4':(a/3-a/4,'>='),
 'C1: d^a R2^(1-2a) vs a/4':(a-(a/4)*(1-2*a)-a/4,'>='),'C1: R^-3 vs a^2/2':(3*a/16-a**2/2,'>='),'C1: a/4 vs a^2/2':(a/4-a**2/2,'>='),'C1: R2^(-1/2-2a) vs a^2/2':((a/4)*(Q(1,2)+2*a)-a**2/2,'>='),
 'C2: R2^(-2a) vs a^2/2':((a/4)*2*a-a**2/2,'>='),
 'C3 near ii vs 1/6':(Q(1,2)-(a/16)*(1-2*a)-Q(1,6),'>='),'C3 near ik vs 1/6':(-Q(1,2)+1-a/16-Q(1,6),'>='),
 'C3 far 1/6 vs a':(Q(1,6)-a,'>='),'C3 far 2a vs a':(2*a-a,'>='),
 'C3: M^2 d^a vs M d^(a^2/2)':(a-m-a**2/2,'>='),'C4: M^3 d^(2a) vs M d^(a^2/2)':(2*a-2*m-a**2/2,'>='),
 'D: M^3 d^(a^2/2) vs a^2/5':(a**2/2-3*m-a**2/5,'>='),
 'M>=eps^-(a^2/10): 1/4 vs a^2/10':(Q(1,4)-m,'>=')}
for n,(e,t) in ex.items():
    e=simplify(e); bad=solveset(e<0 if t=='>=' else e<=0,a,I)
    print(f'{n:34s} diff = {str(factor(e)):28s} {t} 0 fails on: {bad}')
