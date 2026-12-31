"""Exact check of every comparison of powers of delta used in Section 8 (Steps B, C, D and Corollary 8.2), for M <= delta^(-alpha^2/10).
Each entry is an exponent that has to be >= 0 (name contains '>=' or '<=') or > 0 (otherwise; a logarithm or a constant is absorbed).
Exact rational arithmetic for alpha = i/3600, i = 1..600, i.e. (0, 1/6].  Usage: python3 num/check_exponents.py"""
from fractions import Fraction as F
def ok(a):
    m=a*a/10                                           # M <= delta^(-m)
    c={}
    c['T M^2 -> 0']=2*a-2*m
    c['S: 2a/3-m > a/2']=2*a/3-m-a/2
    c['S: 1/4 > a/2']=F(1,4)-a/2
    c['T << delta^(4a/3)']=2*a-F(4,3)*a
    c['eps: M^2 delta^(2a) <= delta^(a/2)']=2*a-2*m-a/2
    c['R2 <= delta^(-1/2)']=F(1,2)-a/4
    c['2R <= delta^(-1/4)']=F(1,4)-a/16
    c['R delta <= delta^(2/3)']=1-a/16-F(2,3)
    c['4R<=R2']=a/4-a/16
    c['D21: a/2-a/4 = a/4 and a/3 >= a/4']=a/3-a/4
    c['delta^a R2^(1-2a) <= delta^(a/4)']=a-(a/4)*(1-2*a)-a/4
    c['R^-3 <= delta^(a^2/2)']=3*a/16-a*a/2
    c['delta^(a/4) <= delta^(a^2/2)']=a/4-a*a/2
    c['R2^(-1/2-2a) <= delta^(a^2/2)']=(a/4)*(F(1,2)+2*a)-a*a/2
    c['R2^(-2a) = delta^(a^2/2)']=F(1) if (a/4)*2*a==a*a/2 else F(-1)
    c['near Q_ii: 1/2-(a/16)(1-2a) >= 1/6']=F(1,2)-(a/16)*(1-2*a)-F(1,6)
    c['near Q_ik: 1/2-a/16 >= 1/6']=F(1,2)-a/16-F(1,6)
    c['M^2 delta^a <= M delta^(a^2/2)']=a-m-a*a/2
    c['M^3 delta^(2a) <= M delta^(a^2/2)']=2*a-2*m-a*a/2
    c['M^3 delta^(a^2/2) = delta^(a^2/5)']=F(1) if a*a/2-3*m==a*a/5 else F(-1)
    c['(8.5): delta^(a/2) log << delta^(a/3)']=a/2-a/3
    c['(8.5): 1/4 >= a/3']=F(1,4)-a/3
    c['C(3) far: 1/6 >= a']=F(1,6)-a
    c['C(3) far: 1/3 >= a']=F(1,3)-a
    c['C(3) far: 1/2 >= a']=F(1,2)-a
    c['C(3) far: 2a >= a']=a
    c['C(3) far, last integral: a < 1/4']=F(1,4)-a
    c['Q1 for bumps: 1/2 >= 1/4']=F(1,4)
    c['Q2 for bumps: 3/2 >= 5/4']=F(1,4)
    c['Q3 for 8.2(b): 3/4 >= 2/3']=F(3,4)-F(2,3)
    c['bounded curvature: 3/32 > a^2/10']=F(3,32)-m
    return c
if __name__=='__main__':
    bad=[(str(a),k) for i in range(1,601) for a in [F(i,3600)] for k,v in ok(a).items() if v<0 or (v==0 and '>=' not in k and '<=' not in k)]
    print('violations for alpha = i/3600, i = 1..600:',len(bad),bad[:5])
    low={}
    for i in range(1,601):
        for k,v in ok(F(i,3600)).items():
            if k not in low or v<low[k][0]: low[k]=(v,F(i,3600))
    for k,(v,a) in low.items(): print(f'{k:45s} smallest margin {str(v):>16s} at alpha = {a}')
