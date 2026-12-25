"""D-dimensional static vacuum background: point mass + electric quadrupole tide.

ds^2 = -exp(2U) dt^2 + exp(-2U/(d-2)) g_ij dx^i dx^j ,   R_ij(g) = c d_iU d_jU , c=(d-1)/(d-2), Lap_g U = 0 (r>0)
U10 = -m R , U01 = Exx/2 , R = r^(2-d)
g = delta + H20 + H11 + H02 + H22 + (H31)
 H20 = h20 m^2 R^2 delta,  H02 = h02 E^2 r^4 delta (monopole part), H22 = h22 m^2 E^2 r^4 R^2 delta (monopole part)
 H11 = m R [ a Exx delta_ij + b (x_i y_j + x_j y_i) + e r^2 E_ij ]     (y_i = E_ij x_j ; one-parameter family of gauges)
 U21 = u21 m^2 R^2 Exx , U12 = u12 m E^2 r^4 R (monopole part)
"""
import sympy as sp, re
from formrun import run, exprs
d,a,b,e,h20,h02,h22,u21,u12,EE = sp.symbols('d a b e h20 h02 h22 u21 u12 EE')
HEAD = '''#-
Off statistics;
S d,n,m,a,b,e,r,r2,Exx,h20,h02,h22,u21,u12,c,EE,z;
Dimension d;
I i,j,k,l,k1,k2,k3,k4,i1,i2,i3,i4,N1,N2,N3,N4;
V x,y,p;
F D,X,Y,RR,R2,EX,W;
CF e2(symmetric);
#include xspace.prc
'''
def H11(i,j): return f"(RR(1)*(a*EX(1)*d_({i},{j})+b*X({i})*Y({j})+b*X({j})*Y({i})+e*R2(1)*e2({i},{j})))"
def H20(i,j): return f"(h20*RR(2)*d_({i},{j}))"
def H02(i,j): return f"(h02*EE*R2(2)*d_({i},{j}))"
def H22(i,j): return f"(h22*EE*R2(2)*RR(2)*d_({i},{j}))"
def dH(H,ks,i,j): return ''.join(f"D({k})*" for k in ks)+H(i,j)+"*W"
def Gam(H,l,i,j,ks=()):
    """Gamma_{l,ij} (all lower) with extra derivatives ks"""
    return f"1/2*({dH(H,tuple(ks)+(i,),l,j)}+{dH(H,tuple(ks)+(j,),l,i)}-{dH(H,tuple(ks)+(l,),i,j)})"
def Ric1(H,i,j,k='k'):
    return f"({Gam(H,k,i,j,(k,))}-({Gam(H,k,i,k,(j,))}))"
def Ric2(A,B,i,j):
    """second-order Ricci, bilinear in A,B (to be symmetrised)"""
    s  = f"-({dH(A,(),'k','l')})*({Gam(B,'l',i,j,('k',))})-({dH(A,('k',),'k','l')})*({Gam(B,'l',i,j)})"
    s += f"+({dH(A,(),'k','l')})*({Gam(B,'l',i,'k',(j,))})+({dH(A,(j,),'k','l')})*({Gam(B,'l',i,'k')})"
    s += f"+({Gam(A,'k','k','l')})*({Gam(B,'l',i,j)})-({Gam(A,'k',j,'l')})*({Gam(B,'l',i,'k')})"
    return "("+s+")"
AVG = '''
.sort
repeat;
id once Exx = e2(i1,i2)*x(i1)*x(i2);
sum i1,i2;
endrepeat;
repeat;
id once y.y = e2(k3,i1)*x(i1)*e2(k3,i2)*x(i2);
sum k3,i1,i2;
endrepeat;
repeat;
id once e2(i?,y) = e2(i,k3)*e2(k3,i1)*x(i1);
sum k3,i1;
endrepeat;
repeat;
id once y(i?) = e2(i,i1)*x(i1);
sum i1;
endrepeat;
id once e2(k1?,k2?)*e2(k3?,k4?) = EE*AV*(d_(k1,k3)*d_(k2,k4)+d_(k1,k4)*d_(k2,k3)-AV2*d_(k1,k2)*d_(k3,k4));
id x.x = r2;
if ( count(e2,1) > 0 ) exit "unaveraged E";
if ( count(y,1) > 0 ) exit "unaveraged y";
'''
def coeffs(expr, gens):
    P = sp.Poly(sp.expand(expr), *gens)
    return [c for c in P.coeffs()]
def parse(s):
    s = s.replace('^','**').replace('d_(i,j)','dij').replace('e2(i,j)','eij')
    s = re.sub(r'x\((\w)\)', r'x\1', s); s = re.sub(r'y\((\w)\)', r'y\1', s)
    return sp.sympify(s)
def tosolve(expr):
    gens = [g for g in sp.symbols('dij eij xi xj yi yj Exx r2 r m EE') if expr.has(g)]
    num = sp.expand(expr*sp.Symbol('r2')**4)
    return coeffs(num, [g for g in gens if num.has(g)]) if gens else [expr]
def solve(verbose=False):
    c = (d-1)/(d-2)
    sol = {}
    # H11
    src = HEAD + "L EQ = " + Ric1(H11,'i','j') + " - (d-1)*r/r2*(x(i)*y(j)+x(j)*y(i));\n#call xderiv\nPrint;\n.end\n"
    eqs = tosolve(parse(exprs(run(src,'bg_h11'))['EQ']))
    s = sp.solve(eqs,[a,b],dict=True); assert len(s)==1, s
    sol[a]=sp.factor(s[0][a]); sol[b]=sp.factor(s[0][b])
    # H20 : R1[H20] = c dU10 dU10 , dU10_i = (d-2) m x_i R/r2
    src = HEAD + "S c1;\nL EQ = " + Ric1(H20,'i','j') + " - c1*(d-2)^2*r^2/r2^2*x(i)*x(j);\n#call xderiv\nPrint;\n.end\n"
    eqs = [q.subs(sp.Symbol('c1'),c) for q in tosolve(parse(exprs(run(src,'bg_h20'))['EQ']))]
    s = sp.solve(eqs,[h20],dict=True); assert len(s)==1, s
    sol[h20]=sp.factor(s[0][h20])
    # H02 : R1[H02] = c <y_i y_j>
    src = HEAD + "S c1,AV,AV2;\nL EQ = " + Ric1(H02,'i','j') + " - c1*y(i)*y(j);\n#call xderiv\n" + AVG + "Print;\n.end\n"
    sub = {sp.Symbol('AV'):1/((d+2)*(d-1)), sp.Symbol('AV2'):2/d, sp.Symbol('c1'):c}
    eqs = [q.subs(sub) for q in tosolve(parse(exprs(run(src,'bg_h02'))['EQ']))]
    s = sp.solve(eqs,[h02],dict=True); assert len(s)==1, s
    sol[h02]=sp.factor(s[0][h02])
    # U21: d_i[ sqrt(g) g^{ij} d_j U ] at order (2,1);  (sqrt g g^ij)^(1) = tr/2 delta - H
    def Hb(H,tr,i,j): return f"(1/2*{tr}*d_({i},{j})-{H(i,j)})"
    trH20="(h20*d*RR(2))"; trH11="(RR(1)*(a*d+2*b)*EX(1))"; trH02="(h02*d*EE*R2(2))"
    dU01="Y(j)"; dU10="((d-2)*X(j)*R2(-1)*RR(1))"
    src = HEAD + "L EQ = D(i)*D(i)*u21*RR(2)*EX(1)*W + D(i)*"+Hb(H20,trH20,'i','j')+"*"+dU01+"*W + D(i)*"+Hb(H11,trH11,'i','j')+"*"+dU10+"*W;\n#call xderiv\nPrint;\n.end\n"
    eqs=[q.subs(sol) for q in tosolve(parse(exprs(run(src,'bg_u21'))['EQ']))]
    s=sp.solve(eqs,[u21],dict=True); assert len(s)==1,s
    sol[u21]=sp.factor(s[0][u21])
    # U12 (monopole)
    src = HEAD + "S AV,AV2;\nL EQ = D(i)*D(i)*u12*EE*R2(2)*RR(1)*W + D(i)*"+Hb(H02,trH02,'i','j')+"*"+dU10+"*W + D(i)*"+Hb(H11,trH11,'i','j')+"*"+dU01+"*W;\n#call xderiv\n"+AVG+"Print;\n.end\n"
    eqs=[q.subs(sub).subs(sol) for q in tosolve(parse(exprs(run(src,'bg_u12'))['EQ']))]
    s=sp.solve(eqs,[u12],dict=True); assert len(s)==1,s
    sol[u12]=sp.factor(s[0][u12])
    # H22 (monopole): R1[H22]+R2[H11,H11]+R2[H20,H02]+R2[H02,H20] = c( U10,i U12,j + U21,i U01,j + sym )
    dU=lambda f,i: f"D({i})*{f}*W"
    U10="(-RR(1))"; U12="(u12*EE*R2(2)*RR(1))"; U21="(u21*RR(2)*EX(1))"; U01="(1/2*EX(1))"
    rhs="+".join(f"({dU(A,'i')})*({dU(B,'j')})+({dU(B,'i')})*({dU(A,'j')})" for A,B in ((U10,U12),(U21,U01)))
    src = HEAD + "S c1,AV,AV2;\nL EQ = "+Ric1(H22,'i','j')+"+"+Ric2(H11,H11,'i','j')+"+"+Ric2(H20,H02,'i','j')+"+"+Ric2(H02,H20,'i','j')+"-c1*("+rhs+");\n#call xderiv\n"+AVG+"Print;\n.end\n"
    eqs=[sp.together(q.subs(sub).subs(sol)) for q in tosolve(parse(exprs(run(src,'bg_h22'))['EQ']))]
    s=sp.solve(eqs,[h22],dict=True); assert len(s)==1,s
    sol[h22]=sp.factor(s[0][h22])
    return sol
if __name__=='__main__':
    s=solve()
    for k,v in s.items(): print(k,'=',v,'   d=3:',sp.factor(v.subs(d,3)))
