"""Momentum-space vertices V_{n,m} (order m^n E^m) of the fluctuation operator D_xi (xi=1) on the static tidal background,
for a minimally coupled scalar (s=0), a photon in temporal gauge (s=1), a graviton in temporal gauge (s=2).

<kl| D |kr> ; q = kl-kr.   Fourier convention g(x)=int d^dq/(2pi)^d e^{iqx} g(q).
Order n=1 vertices are in units  m*f1 , f1 = 4 pi^(d/2)/Gamma(d/2-1)  (R=r^(2-d) <-> f1/q^2),
order n=2 vertices in units m^2*f2*(q^2)^sig, sig=(d-4)/2,  f2 = FT coefficient of R^2.
QI = 1/q^2.  Order n=0 vertices stay in x space: XX(i1,..) = x_i1 x_i2 ... acting as (i d/dk) on everything to the right.
External indices: photon a1 (left) a2 (right); graviton (a1,a2) left, (a3,a4) right.
"""
import re, json, os, sys
from formrun import run, exprs
HEAD = '''#-
Off statistics;
S d,n,j,b,e,g20,r,r2,Exx,h20,h02,h22,u21,u12,c,EE,AV,AV2,tm(:2),te(:2),uL(:1),uR(:1),QI,sig,RI,RAT2,g;
Dimension d;
AutoDeclare I i,a,N;
V x,y,kl,kr,q,p;
F XQ,QV,QP,WW;
CT e2(symmetric),HH,dHH,GG,dGG,XX,Gam;
CF U,dU,ginv,EXPU,SG;
'''
BG = '''
id HH(i1?,i2?) = tm^2*r^2*(h20*d_(i1,i2)+g20*x(i1)*x(i2)*r2^-1)+tm*te*r*(b*(x(i1)*y(i2)+x(i2)*y(i1))+e*r2*e2(i1,i2))
   +te^2*h02*EE*r2^2*d_(i1,i2)+tm^2*te^2*h22*EE*r2^2*r^2*d_(i1,i2);
id dHH(i1?,i2?,i3?) = tm^2*r^2*(2*(2-d)*r2^-1*x(i3)*(h20*d_(i1,i2)+g20*x(i1)*x(i2)*r2^-1)
      +g20*(d_(i1,i3)*x(i2)*r2^-1+d_(i2,i3)*x(i1)*r2^-1-2*x(i1)*x(i2)*x(i3)*r2^-2))
   +tm*te*r*((2-d)*x(i3)*r2^-1*(b*(x(i1)*y(i2)+x(i2)*y(i1))+e*r2*e2(i1,i2))
      +b*(d_(i1,i3)*y(i2)+x(i1)*e2(i2,i3)+d_(i2,i3)*y(i1)+x(i2)*e2(i1,i3))+2*e*x(i3)*e2(i1,i2))
   +te^2*h02*EE*4*r2*x(i3)*d_(i1,i2)+tm^2*te^2*h22*EE*(8-2*d)*r2*r^2*x(i3)*d_(i1,i2);
id dU(i1?) = tm*(d-2)*x(i1)*r*r2^-1+te*y(i1)+tm^2*te*u21*r^2*(2*(2-d)*x(i1)*Exx*r2^-1+2*y(i1))
   +tm*te^2*u12*EE*(6-d)*r*r2*x(i1);
id U(1) = -tm*r+te*Exx/2+tm^2*te*u21*r^2*Exx+tm*te^2*u12*EE*r2^2*r;
#do ii=1,1
repeat;
id e2(i1?,i1?) = 0;
id e2(i1?,x) = y(i1);
id x.x = r2;
id x.y = Exx;
endrepeat;
#enddo
'''
EXPAND = '''
id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;
id SG = 1+1/2*GG(N1,N1)+1/8*GG(N1,N1)*GG(N2,N2)-1/4*GG(N1,N2)*GG(N2,N1);
sum N1,N2;
repeat;
id once ginv(i1?,i2?) = d_(i1,i2)-GG(i1,i2)+GG(i1,N1)*GG(N1,i2);
sum N1;
endrepeat;
'''
AVG = '''
.sort
if ( match(te^2) );
repeat;
id once Exx = e2(N1,N2)*x(N1)*x(N2);
sum N1,N2;
endrepeat;
repeat;
id once y.y = e2(N3,N1)*x(N1)*e2(N3,N2)*x(N2);
sum N1,N2,N3;
endrepeat;
repeat;
id once e2(i1?,y) = e2(i1,N3)*e2(N3,N1)*x(N1);
sum N1,N3;
endrepeat;
repeat;
id once y.p?{kl,kr} = e2(p,N1)*x(N1);
sum N1;
endrepeat;
repeat;
id once y(i1?) = e2(i1,N1)*x(N1);
sum N1;
endrepeat;
id once e2(i1?,i2?)*e2(i3?,i4?) = EE*AV*(d_(i1,i3)*d_(i2,i4)+d_(i1,i4)*d_(i2,i3)-AV2*d_(i1,i2)*d_(i3,i4));
id x.x = r2;
else;
repeat;
id once Exx = e2(N1,N2)*x(N1)*x(N2);
sum N1,N2;
endrepeat;
repeat;
id once y.p?{kl,kr} = e2(p,N1)*x(N1);
sum N1;
endrepeat;
repeat;
id once y(i1?) = e2(i1,N1)*x(N1);
sum N1;
endrepeat;
endif;
if ( count(y,1) > 0 ) exit "y left";
.sort
'''
def ft(n):
    if n == 0:
        return '''
repeat;
id once r2 = x(N1)*x(N1)*RI;
al endrepeat;
'''.replace('al endrepeat','sum N1;\nendrepeat').replace('x(N1)*x(N1)*RI','XX(N1,N1)') + '''
totensor x,XX;
repeat;
id XX(?a)*XX(?b) = XX(?a,?b);
endrepeat;
'''
    s = '''
totensor x,XX;
if ( count(XX,1) == 0 ) multiply XX;
'''
    if n == 1:
        s += '''
id r2^-1*r*XX(i1?,?a) = XX(?a)*(-(c-1))*i_*QV(i1)*QP(-1);
id r^1 = QP(-1);
'''
        expo = '2*n'
    else:
        s += '''
id r2^-2*r^2 = RAT2*QP(2);
id r2^-1*r^2 = -1/2*(c-1)^2*QP(1);
id r^2 = QP(0);
'''
        expo = '2*(sig+n)'
    s += '''
if ( (count(r,1) != 0) || (count(r2,1) < 0) ) exit "bad radial power";
.sort
* r2^j -> contracted derivatives (placed on the left)
repeat;
id once r2 = XX(N1,N1)*RI;
sum N1;
id XX(?a)*XX(?b) = XX(?a,?b);
endrepeat;
id RI = 1;
id QV(i1?)*QP(n?) = WW(1,i1,n);
id QP(n?) = WW(0,n);
repeat;
id XX(i1?,?a)*WW(?b) = XX(?a)*XQ(i1)*WW(?b);
endrepeat;
id XX = 1;
id WW(1,i1?,n?) = QV(i1)*QP(n);
id WW(0,n?) = QP(n);
repeat;
id once XQ(i1?)*QV(i2?) = QV(i2)*XQ(i1)+i_*d_(i1,i2);
id once XQ(i1?)*QP(n?) = QP(n)*XQ(i1)+i_*EXPO*QV(i1)*QP(n-1);
id QV(i1?)*QP(n?) = QV(i1)*QP(n);
id QP(n?)*QV(i1?) = QV(i1)*QP(n);
id QP(n?)*XQ(i1?)=QP(n)*XQ(i1);
if ( match(XQ(i1?)) ) redefine zz "0";
endrepeat;
.sort
'''.replace('EXPO', expo).replace('if ( match(XQ(i1?)) ) redefine zz "0";\n','').replace('id QP(n?)*XQ(i1?)=QP(n)*XQ(i1);\n','').replace('id QV(i1?)*QP(n?) = QV(i1)*QP(n);\n','')
    s += '''
* any derivative left at the far right acts on nothing
id XQ(i1?) = 0;
id QP(n?) = QI^(-n);
id QV(i1?) = q(i1);
'''
    return s
def lag(spin):
    if spin == 0:
        return 'L V = EXPU(-2*c)*SG + SG*ginv(i1,i2)*kl(i1)*kr(i2);\n', 'id GG(i1?,i2?) = HH(i1,i2);\n', ''
    if spin == 1:
        return '''L V = EXPU(-2)*SG*ginv(a1,a2)
    + EXPU(2*(c-1))*SG*1/2*ginv(i1,i3)*ginv(i2,i4)*(kl(i1)*d_(i2,a1)-kl(i2)*d_(i1,a1))*(kr(i3)*d_(i4,a2)-kr(i4)*d_(i3,a2));
''', 'id GG(i1?,i2?) = HH(i1,i2);\n', ''
    if spin == 2:
        # mass term in background metric (g=1), Einstein term with fluctuating metric (g=2)
        return '''L V = g*EXPU(-2*c)*SG*(ginv(a1,a3)*ginv(a2,a4)-ginv(a1,a2)*ginv(a3,a4))
   - 2*SG*ginv(i1,i2)*ginv(i3,i4)*ginv(i5,i6)*(Gam(i4,i1,i5)*Gam(i6,i2,i3)-Gam(i4,i1,i2)*Gam(i6,i3,i5))
   + 2*c*SG*ginv(i1,i2)*dU(i1)*dU(i2);
id Gam(i1?,i2?,i3?) = 1/2*(dGG(i1,i3,i2)+dGG(i1,i2,i3)-dGG(i2,i3,i1));
''', '''
if ( count(g,1) == 0 );
id GG(i1?,i2?) = HH(i1,i2)+uL*d_(i1,a1)*d_(i2,a2)+uR*d_(i1,a3)*d_(i2,a4);
id dGG(i1?,i2?,i3?) = dHH(i1,i2,i3)-i_*kl(i3)*uL*d_(i1,a1)*d_(i2,a2)+i_*kr(i3)*uR*d_(i1,a3)*d_(i2,a4);
if ( match(uL*uR) == 0 ) discard;
id uL*uR = 1;
else;
id GG(i1?,i2?) = HH(i1,i2);
endif;
id g = 1;
''', 'sym'
BL2 = lambda i, j, a, b: '1/2*(d_(%s,%s)*d_(%s,%s)-d_(%s,%s)*d_(%s,%s))' % (i, a, j, b, i, b, j, a)
def lag_2form(KL, KR):
    '''2-form in temporal gauge: xi^2 e^{(2/(d-2)-2)U} sqrt(g) B_ij B^ij + e^{4U/(d-2)} sqrt(g) H_ijk H^ijk/3   (c-1 = 1/(d-2))'''
    H = '(%s*(%s)+%s*(%s)+%s*(%s))' % (KL('i1'), BL2('i2','i3','a1','a2'), KL('i2'), BL2('i3','i1','a1','a2'), KL('i3'), BL2('i1','i2','a1','a2'))
    return 'L V = EXPU(2*(c-1)-2)*SG*ginv(i1,i3)*ginv(i2,i4)*(%s)*(%s)\n + EXPU(4*(c-1))*SG*ginv(i1,i4)*ginv(i2,i5)*ginv(i3,i6)*%s*%s*(%s);\n' % (BL2('i1','i2','a1','a2'), BL2('i3','i4','a3','a4'), H, KR('i4'), BL2('i5','i6','a3','a4'))
def vertex(spin, nm, par=None, tag=''):
    n, m = nm
    L, gg, sy = lag(spin) if spin != 3 else (lag_2form(lambda i: 'kl(%s)' % i, lambda i: 'kr(%s)' % i), '', '')
    # background must be symmetrised in graviton index pairs: done by the propagators; d_(i1,a1)d_(i2,a2) is enough because
    # GG is always contracted with symmetric objects after symmetrisation below
    src = HEAD + L.split('\n',0)[0]
    N = n + m
    prune = 'if ( count(HH,2,dHH,2,U,1,dU,1) > %d ) discard;\n' % N
    if spin == 2:
        chiL = '1/2*(d_(i1,a1)*d_(i2,a2)+d_(i1,a2)*d_(i2,a1))'; chiR = '1/2*(d_(i1,a3)*d_(i2,a4)+d_(i1,a4)*d_(i2,a3))'
        GGr = """if ( count(g,1) == 0 );
id GG(i1?,i2?) = HH(i1,i2)+uL*%s+uR*%s;
id dGG(i1?,i2?,i3?) = dHH(i1,i2,i3)-i_*kl(i3)*uL*%s+i_*kr(i3)*uR*%s;
else;
id GG(i1?,i2?) = HH(i1,i2);
endif;
""" % (chiL, chiR, chiL, chiR) + prune + '.sort\n'
        src += GGr
        for _ in range(6):
            src += """id once ginv(i1?,i2?) = d_(i1,i2)-GG(i1,i2)+GG(i1,N1)*GG(N1,i2)-GG(i1,N1)*GG(N1,N2)*GG(N2,i2);
sum N1,N2;
""" + GGr
        src += """id SG = 1+1/2*GG(N1,N1)+1/8*GG(N1,N1)*GG(N2,N2)-1/4*GG(N1,N2)*GG(N2,N1)
  +1/48*GG(N1,N1)*GG(N2,N2)*GG(N3,N3)-1/8*GG(N1,N1)*GG(N2,N3)*GG(N3,N2)+1/6*GG(N1,N2)*GG(N2,N3)*GG(N3,N1);
sum N1,N2,N3;
""" + GGr
        src += "if ( (count(g,1) == 0) && (match(uL*uR) == 0) ) discard;\nid uL = 1; id uR = 1; id g = 1;\n"
        src += "id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;\n" + prune
    else:
        src += """id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;
id SG = 1+1/2*GG(N1,N1)+1/8*GG(N1,N1)*GG(N2,N2)-1/4*GG(N1,N2)*GG(N2,N1);
sum N1,N2;
id GG(i1?,i2?) = HH(i1,i2);
""" + prune + '.sort\n'
        for _ in range(3):
            src += """id once ginv(i1?,i2?) = d_(i1,i2)-HH(i1,i2)+HH(i1,N1)*HH(N1,i2);
sum N1;
""" + prune + '.sort\n'
    src += '.sort\n' + BG
    src += '.sort\nif ( (count(tm,1) != %d) || (count(te,1) != %d) ) discard;\n' % (n, m)
    src += AVG + 'id tm = 1; id te = 1;\n' + ft(n)
    src += '.sort\nid EE = 1;\nid e2(i1?,i1?) = 0;\nid q.q = QI^-1;\n'
    if par:
        blk = ''.join('id %s = %s;\n' % (k, v) for k, v in par.items() if k != 'd') + 'argument;\nid d = %s;\nendargument;\nid d = %s;\n' % (par['d'], par['d'])
        src = src.replace('.sort\n', blk + '.sort\n')
        src += blk
    src += 'B QI,XX;\nPrint +s;\n.end\n'
    out = run(src, 'vert_s%d_%d%d%s' % (spin, n, m, tag))
    m_ = re.search(r'V\s*=(.*?);', out, re.S)
    return re.sub(r'\s+', '', m_.group(1))
def exact(v):
    '''exact rational value (never use nsimplify here: it rounds rationals that are within 1e-7 of a simpler one)'''
    import sympy as sp
    v = sp.cancel(v); assert v.is_Rational, v; return sp.Rational(int(v.p), int(v.q))
def params(dval, e, sol, g20=0):
    '''numeric values of all symbols at rational d (sympy Rational) and gauge parameter e'''
    import sympy as sp
    D = sp.Rational(dval); out = {'d': D, 'e': sp.Rational(e)}
    from background import d as dd, e as ee
    for k, v in sol.items(): out[str(k)] = exact(v.subs({dd: D, ee: sp.Rational(e)}))
    out.pop('a', None)
    out['g20'] = sp.Rational(g20); out['h20'] = -(1+out['g20'])/(2*(D-2))
    out['c'] = (D-1)/(D-2); out['sig'] = (D-4)/2; out['AV'] = 1/((D+2)*(D-1)); out['AV2'] = 2/D
    out['RAT2'] = 1/(4*D*(D-2)**2*(D-1))
    return {k: '(%s)' % v for k, v in out.items()}
if __name__ == '__main__':
    spin = int(sys.argv[1])
    for nm in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]:
        v = vertex(spin, nm)
        print(nm, len(v), v[:300])
