"""Evanescent Gauss-Bonnet coefficient, electric tide:  chat_E = -64/5 .
Weyl^2 of the d-dimensional spatial metric g_ij = exp(-2U/(d-2)) gamma_ij at order m^3E^2:
   N sqrt(g) C^2(g) = e^{2U/(d-2)} sqrt(gamma) C^2(gamma) -> 2/(d-2) U10 <C[H11]^2> = (d-3) chat_E m^3 E^2 r^(6-3d) + O((d-3)^2) .
The other evanescent term, -4 (d-3)/(d-2) calE_ij calE^ij, has vanishing average at d=3 (outer_region.py).
"""
import re, sympy as sp
from formrun import run, exprs
import background as bg, bgcache
from background import d
sol = bgcache.load(); e = sp.Symbol('e')
if __name__ == '__main__':
    # do it with explicit commuting tensors: Riemann with free indices i1..i4 as a table
    HEAD = bg.HEAD.replace('S d,','S AV,AV2,d,')
    H = bg.H11
    R = "(1/2*(" + "+".join([bg.dH(H,('i2','i3'),'i1','i4'), bg.dH(H,('i1','i4'),'i2','i3'), "-1*"+bg.dH(H,('i1','i3'),'i2','i4'), "-1*"+bg.dH(H,('i2','i4'),'i1','i3')]) + "))"
    src = HEAD + "L Rm = "+R+";\n#call xderiv\nPrint;\n.end\n"
    Rm = exprs(run(src,'gb_riem'))['Rm']
    ren = lambda s, m: re.sub(r'\bi([1-4])\b', lambda x: m[int(x.group(1))-1], s)
    A = '('+ren(Rm, ['i1','i2','i3','i4'])+')'
    ricA = '('+ren(Rm, ['k1','i1','k1','i2'])+')'; ricB = '('+ren(Rm, ['k2','i1','k2','i2'])+')'
    scA = '('+ren(Rm, ['k1','k2','k1','k2'])+')'; scB = '('+ren(Rm, ['k3','k4','k3','k4'])+')'
    src = HEAD + f"L W1 = {A}*{A};\nL W2 = {ricA}*{ricB};\nL W3 = {scA}*{scB};\n#call simp\n" + bg.AVG + "Print;\n.end\n"
    o = exprs(run(src,'gb_sq'))
    sub = {sp.Symbol('AV'):1/((d+2)*(d-1)), sp.Symbol('AV2'):2/d}
    val = {k: sp.factor(sp.sympify(o[k].replace('^','**')).subs(sub).subs(sol)) for k in ('W1','W2','W3')}
    C2 = sp.factor(val['W1']-4/(d-2)*val['W2']+2/((d-1)*(d-2))*val['W3'])
    print('<C[H11]^2> =', C2, '  (gauge parameter e must drop out)')
    A3 = sp.simplify((2/(d-2)*(-1)*C2/(d-3)).subs(d,3)) ; print('chat_E = <N sqrt(g) C^2(g)>/(d-3) at d=3:', A3)
