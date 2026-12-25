"""Momentum-space vertices of order m^n h^k on Schwarzschild-de Sitter; temporal gauge; conventions and output format of ../../vertices.py.
With h_ij = A^2 (delta_ij + chi_ij), lapse N, W = N A^(d-2), a = ln A:
  sqrt(-g)(R-2 Lambda) = sqrt(g~) { W R[g~] + g~^ij S_ij - 2 Lambda N A^d } ,  g~ = delta+chi ,  S_ij = (d-1) W [d_i lnW d_j a + d_j lnW d_i a - (d-2) d_i a d_j a] = sig(r) x_i x_j/r^4 ;
graviton form: xi^2 (A^d/N)(chi_ij chi_ij - chi^2) - 4 {...}_(chi^2) ; W R is integrated by parts to first derivatives (Gamma Gamma form, term with d_i W)."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from formrun import run
import vertices as v0
HEAD = '''#-
Off statistics;
S d,n,j,g,tm,te,r,r2,c,QI,sig,RI,RAT2,uL(:1),uR(:1);
Dimension d;
AutoDeclare I i,a,N;
V x,kl,kr,q,p;
F XQ,QV,QP,WW;
CT GG,dGG,XX,Gam;
CF ginv,SG;
'''
rp = lambda n, k: '*'.join(['1']+(['r^%d' % n] if n else [])+(['r2^%d' % k] if k else []))       # r stands for r^(2-d), r2 for r^2
def lagrangian(spin, nk, b):
    n, k = nk; C = lambda s: '(%s)' % b[s].get(nk, 0); R0, R1, R2 = rp(n, k), rp(n, k-1), rp(n, k-2)
    if spin == 0: return 'L V = %s*%s + %s*%s*kl.kr;\n' % (C('AdN'), R0, C('W'), R0)
    if spin == 1: return 'L V = %s*%s*d_(a1,a2) + %s*%s*(kl.kr*d_(a1,a2)-kl(a2)*kr(a1));\n' % (C('g_el'), R0, C('g_mag'), R0)
    chiL = '1/2*(d_(i1,a1)*d_(i2,a2)+d_(i1,a2)*d_(i2,a1))'; chiR = '1/2*(d_(i1,a3)*d_(i2,a4)+d_(i1,a4)*d_(i2,a3))'
    s = 'L V = %s*%s*(d_(a1,a3)*d_(a2,a4)-d_(a1,a2)*d_(a3,a4))*uL*uR\n' % (C('AdN'), R0)
    s += ' - 2*%s*%s*SG*ginv(i1,i2)*ginv(i3,i4)*ginv(i5,i6)*(Gam(i4,i1,i5)*Gam(i6,i2,i3)-Gam(i4,i1,i2)*Gam(i6,i3,i5))\n' % (C('W'), R0)
    if nk != (0, 0): s += ' + 2*(%s)*%s*x(i1)*SG*(ginv(i2,i3)*ginv(i1,i4)-ginv(i1,i2)*ginv(i3,i4))*Gam(i4,i2,i3)\n' % (b['W'].get(nk, 0)*b['ex'](n, k), R1)
    if b['sig'].get(nk, 0) != 0: s += ' - 2*%s*%s*x(i1)*x(i2)*SG*ginv(i1,i2)\n' % (C('sig'), R2)
    if k: s += ' + 4*(%s)*%s*SG\n' % (b['Lam']*b['NAd'].get((n, k-1), 0), R1)
    s += ';\nid Gam(i1?,i2?,i3?) = 1/2*(dGG(i1,i3,i2)+dGG(i1,i2,i3)-dGG(i2,i3,i1));\n'
    G = 'id GG(i1?,i2?) = uL*%s+uR*%s;\nid dGG(i1?,i2?,i3?) = -i_*kl(i3)*uL*%s+i_*kr(i3)*uR*%s;\n.sort\n' % (chiL, chiR, chiL, chiR)
    for _ in range(3): s += 'id once ginv(i1?,i2?) = d_(i1,i2)-GG(i1,i2)+GG(i1,N1)*GG(N1,i2);\nsum N1;\n'+G
    s += 'id SG = 1+1/2*GG(N1,N1)+1/8*GG(N1,N1)*GG(N2,N2)-1/4*GG(N1,N2)*GG(N2,N1);\nsum N1,N2;\n'+G
    return s+'if ( match(uL*uR) == 0 ) discard;\nid uL = 1;\nid uR = 1;\n.sort\n'
def vertex(spin, nk, b, tag=''):
    D = b['d']; par = {'c': (D-1)/(D-2), 'sig': (D-4)/2, 'RAT2': 1/(4*D*(D-2)**2*(D-1)), 'd': D}
    blk = ''.join('id %s = (%s);\n' % kv for kv in par.items())
    src = HEAD+lagrangian(spin, nk, b)+'id x.x = r2;\n.sort\n'+v0.ft(nk[0])+'.sort\nid q.q = QI^-1;\n'
    src = src.replace('.sort\n', blk+'argument;\nid d = (%s);\nendargument;\n.sort\n' % D)+blk+'B QI,XX;\nPrint +s;\n.end\n'
    out = run(src, 'sdsv_s%d_%d%d%s' % (spin, nk[0], nk[1], tag)); return re.sub(r'\s+', '', re.search(r'V\s*=(.*?);', out, re.S).group(1))
