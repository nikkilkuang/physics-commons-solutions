# Independent list of ALL comparisons of powers of delta in Section 8 (candidate v3), exact sign on the whole interval (0,1/6].
import sympy as sp
a=sp.symbols('a',positive=True); m=a**2/10; H=sp.Rational
L=[ # (place, exponent difference, strict?)   strict = a log or M^k log^k must be absorbed, or "small as delta->0"
('B  T<=1, UT->0, T^(2/3)->0:              2a>0',2*a,True),
('B2 T M^2 ->0:                            2a-2m>0',2*a-2*m,True),
('B3 M T^(1/3) <= d^(a/2) (log^(1/3)):     2a/3-m>a/2',2*a/3-m-a/2,True),
('B3 d^(1/4) <= d^(a/2)',H(1,4)-a/2,False),
('B4i T<<d^(4a/3)',2*a-4*a/3,True),
('B4ii d^(5/4)<=d',H(1,4),False),
('B4iii S: a/2; d^a<=d^(a/2)',a/2,False),
('B4iii M^2 d^(2a)<=d^(a/2)',2*a-2*m-a/2,False),
('B4iv eps*T/d^(2a) = d^(a/2)log ->0',a/2,True),
('B4 first claim: d^(a/2)log <= d^(a/3)   [NOT in check_exponents.py]',a/2-a/3,True),
('B4 first claim: d^(1/4) <= d^(a/3)      [NOT in check_exponents.py]',H(1,4)-a/3,False),
('B4 slope: d/d^(2/3)=d^(1/3), h^(1/2)=d^(1/3)',H(0),False),
('B5 4R<=R2',a/4-a/16,True),
('B5 R2<=d^(-1/2)',H(1,2)-a/4,False),
('B5 2R<=d^(-1/4)',H(1,4)-a/16,True),
('B5 2R d<=d^(2/3)/2',1-a/16-H(2,3),True),
('B5 S R2 = d^(a/4), d^(a/3)<=d^(a/4)',a/3-a/4,False),
('C1 d^a R2^(1-2a)<=d^(a/4)',a-(a/4)*(1-2*a)-a/4,False),
('C1 R^-3<=d^(a^2/2)',3*a/16-a**2/2,False),
('C1 d^(a/4)<=d^(a^2/2)',a/4-a**2/2,False),
('C1 R2^(-1/2-2a)<=d^(a^2/2)',(a/4)*(H(1,2)+2*a)-a**2/2,False),
('C2 R2^(-2a)=d^(a^2/2)',(a/4)*2*a-a**2/2,False),
('C3 near ii: d^(1/2)R^(1-2a)<=d^(1/6)',H(1,2)-(a/16)*(1-2*a)-H(1,6),False),
('C3 near ik: d^(1/2)R<=d^(1/6)',H(1,2)-a/16-H(1,6),False),
('C3 far integral diverges at upper end: 1/2-2a>0 (a<1/4) [NOT in script]',H(1,2)-2*a,True),
('C3 far: d^(1/2)(1/d)^(1/2-2a)=d^(2a)',H(1,2)-(H(1,2)-2*a)-2*a,False),
('C3 end: d^(1/6)<=d^a                    [NOT in script; needs a<=1/6]',H(1,6)-a,False),
('C3 end: d^(2a)<=d^a                     [NOT in script]',a,False),
('C  M^2 d^a<=M d^(a^2/2)',a-m-a**2/2,False),
('C4 M^3 d^(2a)<=M d^(a^2/2)',2*a-2*m-a**2/2,False),
('D  M^3 d^(a^2/2)<=d^(a^2/5)',a**2/2-3*m-a**2/5,False),
('8.2a curvature bounded: d^(-3/32)>=d^(-m)',H(3,32)-m,True),
('8.2a (Q1): b d^(1/2)<=d^(1/4)',H(1,4),False),
('8.2a/b (Q2): d^(3/2)<=d^(5/4)           [NOT in script]',H(1,4),False),
('8.2b (Q3): d^(3/4)<=d^(2/3)             [NOT in script]',H(3,4)-H(2,3),False),
('8.2c omega^(-1/4)~x^(-1/8) >= x^(-a^2/5)',H(1,8)-a**2/5,True),
]
I=sp.Interval.Lopen(0,H(1,6)); allok=True
for name,e,strict in L:
    e=sp.expand(e); ok=bool(e==0 and not strict) or sp.solveset((e>0) if strict else (e>=0),a,I)==I
    allok&=bool(ok); print(('ok  ' if ok else 'BAD ')+name,'  exponent difference',sp.factor(e))
print('all comparisons hold on (0,1/6]:',allok)
