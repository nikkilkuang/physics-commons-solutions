"""Vertices V_{n,m} for the MAGNETIC tide (stationary background, mag_background.py), temporal gauge, spins 0,1,2 (xi=1).
Modes e^{i xi tau}: spatial derivatives become D_i = d_i - om_i d_t -> i( k_i - i xi om_i ) on the right mode, -i( k_i - i xi om_i ) on the left mode.
L = sqrt(gam')[ Rhat(gam') - c dU dU + (1/4) e^{2cU} f f ] + (1/4) e^{-2cU} sqrt(gam')[ gam'^. gam'^. - (tr gam'^.)^2 ].
Tensor w(i,j,k): om0_i = w(i,x,x), hook, traceless; <w w> = B^2 AVW Pi."""
import re, sympy as sp
from formrun import run
import vertices as tv, mag_background as mb
SY = 'g1,g2,u02,u12,u22,h20,h02,h12,h22,k20,k02,k12,k22'
HEAD = '''#-
Off statistics;
S d,n,j,r,r2,c,EE,AVW,tm(:2),te(:2),uL(:1),uR(:1),QI,sig,RI,RAT2,g,D1,wx,%s;
Dimension d;
AutoDeclare I i,a,N;
V x,kl,kr,q,p;
F XQ,QV,QP,WW;
CT HH,dHH,GG,dGG,XX,Gam,w,ff,OM;
CF U,dU,ginv,EXPU,SG;
''' % SY
# Pi_{i1|i2 i3 , i4|i5 i6}
PI = '''(1/3*d_(i1,i4)*(d_(i2,i5)*d_(i3,i6)+d_(i2,i6)*d_(i3,i5))
 -1/6*(d_(i1,i5)*(d_(i2,i4)*d_(i3,i6)+d_(i3,i4)*d_(i2,i6))+d_(i1,i6)*(d_(i2,i4)*d_(i3,i5)+d_(i3,i4)*d_(i2,i5)))
 -2/3*D1*d_(i2,i3)*d_(i5,i6)*d_(i1,i4)
 +1/3*D1*(d_(i2,i3)*(d_(i1,i5)*d_(i4,i6)+d_(i1,i6)*d_(i4,i5))+d_(i5,i6)*(d_(i4,i2)*d_(i1,i3)+d_(i4,i3)*d_(i1,i2)))
 -1/6*D1*(d_(i1,i2)*(d_(i4,i5)*d_(i3,i6)+d_(i4,i6)*d_(i3,i5))+d_(i1,i3)*(d_(i4,i5)*d_(i2,i6)+d_(i4,i6)*d_(i2,i5))))'''
W0 = 'id w(i1?,i2?,i2?) = 0;\nid w(i1?,i1?,i2?) = 0;\nid w(i1?,i2?,i1?) = 0;\n'
AVGW = 'id once w(i1?,i2?,i3?)*w(i4?,i5?,i6?) = EE*AVW*%s;\n' % PI          # D1 = 1/(d-1)
def pw(a, b):   # derivative factor of r^a r2^b : ((2-d)a+2b) x_k/r2
    return '((2-d)*%d+2*%d)' % (a, b)
def mono(pref, a, b, iso, nn):
    h = '%s*r^%d*r2^%d*(%s*d_(i1,i2)+%s*x(i1)*x(i2)*r2^-1)' % (pref, a, b, iso, nn)
    dh = '%s*r^%d*r2^%d*(%s*x(i3)*r2^-1*%s*d_(i1,i2)+%s*x(i1)*x(i2)*x(i3)*r2^-2*%s+%s*r2^-1*(d_(i1,i3)*x(i2)+d_(i2,i3)*x(i1)))' % (pref, a, b, pw(a,b), iso, pw(a,b-1), nn, nn)
    return h, dh
H4 = [mono('tm^2', 2, 0, 'h20', 'k20'), mono('te^2*EE', 0, 2, 'h02', 'k02'), mono('tm*te^2*EE', 1, 2, 'h12', 'k12'), mono('tm^2*te^2*EE', 2, 2, 'h22', 'k22')]
BG = '''
id HH(i1?,i2?) = %s;
id dHH(i1?,i2?,i3?) = %s;
id dU(i1?) = tm*(d-2)*x(i1)*r*r2^-1+te^2*EE*(4*u02*r2+%s*u12*tm*r*r2+%s*u22*tm^2*r^2*r2)*x(i1);
id U(1) = -tm*r+te^2*EE*r2^2*(u02+u12*tm*r+u22*tm^2*r^2);
id OM(i1?) = te*(1+g1*tm*r+g2*tm^2*r^2)*w(i1,x,x);
id ff(i1?,i2?) = te*(1+g1*tm*r+g2*tm^2*r^2)*2*(w(i2,i1,x)-w(i1,i2,x))
   +te*(2-d)*r2^-1*(g1*tm*r+2*g2*tm^2*r^2)*(x(i1)*w(i2,x,x)-x(i2)*w(i1,x,x));
%sid x.x = r2;
''' % ('+'.join(h for h, _ in H4), '+'.join(dh for _, dh in H4), pw(1,2), pw(2,2), W0)
AVG = '''
.sort
''' + AVGW + '''.sort
id x.x = r2;
''' + W0
def prune(N): return 'if ( count(HH,2,dHH,2,U,1,dU,1,OM,1,ff,1) > %d ) discard;\n' % N
KL = lambda i: '(kl(%s)-i_*OM(%s))' % (i, i)
KR = lambda i: '(kr(%s)-i_*OM(%s))' % (i, i)
EXPS = 'id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;\n'
def params(dval, g=(0,0,0)):
    D = sp.Rational(dval); out = {'d': D}
    for k, v in mb.load().items(): out[k] = tv.exact(v.subs({mb.d: D, mb.aa: sp.Rational(g[0]), mb.bb: sp.Rational(g[1]), mb.kk: sp.Rational(g[2])}))
    out['c'] = (D-1)/(D-2); out['sig'] = (D-4)/2; out['D1'] = 1/(D-1); out['AVW'] = 2/(D*(D*D-4)); out['wx'] = -2/(D-2)
    out['RAT2'] = 1/(4*D*(D-2)**2*(D-1))
    return {k: '(%s)' % v for k, v in out.items()}
def blk(par, extra=''):
    return ''.join('id %s = %s;\n' % (k, v) for k, v in par.items() if k != 'd') + 'argument;\nid d = %s;\nid c = %s;\nid wx = %s;\nendargument;\nid d = %s;\n' % (par['d'], par['c'], par['wx'], par['d']) + extra
def finish(src, n, m, par, name, ft, post='', extra=''):
    src += '.sort\n' + BG + post + '.sort\nif ( (count(tm,1) != %d) || (count(te,1) != %d) ) discard;\n' % (n, m)
    src += AVG + post + 'id tm = 1; id te = 1;\n' + ft + '.sort\nid EE = 1;\nid q.q = QI^-1;\n' + W0 + post
    b = blk(par, extra); src = src.replace('.sort\n', b + '.sort\n') + b + 'B QI,XX;\nPrint +s;\n.end\n'
    return re.sub(r'\s+', '', re.search(r'V\s*=(.*?);', run(src, name), re.S).group(1))
def vertex(spin, nm, par, tag=''):
    n, m = nm; N = n+m
    if spin == 0:
        src = HEAD + 'L V = EXPU(-2*c)*SG+SG*ginv(i1,i2)*%s*%s;\n' % (KL('i1'), KR('i2')); gsub = 'id GG(i1?,i2?) = HH(i1,i2);\n'
    elif spin == 1:
        src = HEAD + 'L V = EXPU(-2)*SG*ginv(a1,a2)+EXPU(2*(c-1))*SG*1/2*ginv(i1,i3)*ginv(i2,i4)*(%s*d_(i2,a1)-%s*d_(i1,a1))*(%s*d_(i4,a2)-%s*d_(i3,a2));\n' % (KL('i1'), KL('i2'), KR('i3'), KR('i4')); gsub = 'id GG(i1?,i2?) = HH(i1,i2);\n'
    elif spin == 3:
        src = HEAD + tv.lag_2form(KL, KR); gsub = 'id GG(i1?,i2?) = HH(i1,i2);\n'
    else:
        cL = '1/2*(d_(i1,a1)*d_(i2,a2)+d_(i1,a2)*d_(i2,a1))'; cR = '1/2*(d_(i1,a3)*d_(i2,a4)+d_(i1,a4)*d_(i2,a3))'
        src = HEAD + '''L V = g*EXPU(-2*c)*SG*(ginv(a1,a3)*ginv(a2,a4)-ginv(a1,a2)*ginv(a3,a4))
   - 2*SG*ginv(i1,i2)*ginv(i3,i4)*ginv(i5,i6)*(Gam(i4,i1,i5)*Gam(i6,i2,i3)-Gam(i4,i1,i2)*Gam(i6,i3,i5))
   + 2*c*SG*ginv(i1,i2)*dU(i1)*dU(i2) - 1/2*EXPU(2*c)*SG*ginv(i1,i3)*ginv(i2,i4)*ff(i1,i2)*ff(i3,i4);
id Gam(i1?,i2?,i3?) = 1/2*(dGG(i1,i3,i2)+dGG(i1,i2,i3)-dGG(i2,i3,i1));
'''
        gsub = 'if ( count(g,1) == 0 );\nid GG(i1?,i2?) = HH(i1,i2)+uL*%s+uR*%s;\nid dGG(i1?,i2?,i3?) = dHH(i1,i2,i3)-i_*%s*uL*%s+i_*%s*uR*%s;\nelse;\nid GG(i1?,i2?) = HH(i1,i2);\nendif;\n' % (cL, cR, KL('i3'), cL, KR('i3'), cR)
    gsub += prune(N) + '.sort\n'
    src += gsub
    for _ in range(6 if spin == 2 else 3):
        src += 'id once ginv(i1?,i2?) = d_(i1,i2)-GG(i1,i2)+GG(i1,N1)*GG(N1,i2)-GG(i1,N1)*GG(N1,N2)*GG(N2,i2)%s;\nsum N1,N2,N3;\n' % ('+GG(i1,N1)*GG(N1,N2)*GG(N2,N3)*GG(N3,i2)' if spin == 2 else '') + gsub
    src += '''id SG = 1+1/2*GG(N1,N1)+1/8*GG(N1,N1)*GG(N2,N2)-1/4*GG(N1,N2)*GG(N2,N1)
  +1/48*GG(N1,N1)*GG(N2,N2)*GG(N3,N3)-1/8*GG(N1,N1)*GG(N2,N3)*GG(N3,N2)+1/6*GG(N1,N2)*GG(N2,N3)*GG(N3,N1)
  +1/384*GG(N1,N1)*GG(N2,N2)*GG(N3,N3)*GG(N4,N4)-1/32*GG(N1,N1)*GG(N2,N2)*GG(N3,N4)*GG(N4,N3)
  +1/32*GG(N1,N2)*GG(N2,N1)*GG(N3,N4)*GG(N4,N3)+1/12*GG(N1,N1)*GG(N2,N3)*GG(N3,N4)*GG(N4,N2)
  -1/8*GG(N1,N2)*GG(N2,N3)*GG(N3,N4)*GG(N4,N1);
sum N1,N2,N3,N4;
''' + gsub
    if spin == 2: src += 'if ( (count(g,1) == 0) && (match(uL*uR) == 0) ) discard;\nid uL = 1; id uR = 1; id g = 1;\n'
    src += EXPS + prune(N)
    return finish(src, n, m, par, 'magv_s%d_%d%d%s' % (spin, n, m, tag), tv.ft(n))
if __name__ == '__main__':
    import sys, time
    par = params(sp.Rational(289,97))
    for nm in [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]:
        t = time.time(); v = vertex(int(sys.argv[1]), nm, par); print(sys.argv[1], nm, len(v), '%.1fs' % (time.time()-t), v[:160], flush=True)
