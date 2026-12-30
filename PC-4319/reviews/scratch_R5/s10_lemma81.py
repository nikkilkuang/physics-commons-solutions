"""R5 script 10: Lemma 8.1 by direct integration (flat space, radial cut-off eta(|Y|)) for all 28 affine static k:
 LHS = - int < DEin_fl(eta k), d_par hhat + Lie_Psi g_fl > B d^3Y ; RHS = -8 pi /B * d_par k_tautau.
 DEin_fl computed from the formula in Cartesian coordinates; Psi = random smooth-near-supp field  Y_i/|Y|^3-type."""
import sympy as sp
Y=sp.symbols('Y1:4',real=True); B=sp.Rational(3,2); rho=sp.symbols('rho',positive=True)
R=sp.sqrt(sum(v**2 for v in Y)); eta=sp.Function('eta')
X=[None]+list(Y)
def dd(F,a): return sp.Integer(0) if a==0 else sp.diff(F,X[a])
gi=[1/B**2,1,1,1]; g=[B**2,1,1,1]
def DEin(k):
    tr=sum(gi[a]*k[a,a] for a in range(4))
    div=[sum(gi[a]*dd(k[a,b],a) for a in range(4)) for b in range(4)]
    DR=-sum(gi[a]*dd(dd(tr,a),a) for a in range(4))+sum(gi[a]*dd(div[a],a) for a in range(4))
    M=sp.zeros(4,4)
    for i in range(4):
        for j in range(i,4):
            M[i,j]=(-sum(gi[a]*dd(dd(k[i,j],a),a) for a in range(4))-dd(dd(tr,i),j)+dd(div[j],i)+dd(div[i],j))/2-(DR*g[i]/2 if i==j else 0); M[j,i]=M[i,j]
    return M
p=[sp.Rational(2,3),sp.Rational(-1,3),sp.Rational(2,3)]
hh=sp.diag(-B**2*2/R,2/R,2/R,2/R); dh=hh.applyfunc(lambda F: sum(p[i]*sp.diff(F,Y[i]) for i in range(3)))
Psi=[0]+[Y[0]*Y[1]/R**3+Y[2]/R, Y[2]**2/R**4+1/R, Y[0]/R**3-Y[1]*Y[2]/R**2]
Lie=sp.Matrix(4,4,lambda i,j: dd(Psi[j],i)+dd(Psi[i],j)); S=dh+Lie
h=sp.Function('h')
th,ph=sp.symbols('theta phi')
sub={Y[0]:rho*sp.sin(th)*sp.cos(ph),Y[1]:rho*sp.sin(th)*sp.sin(ph),Y[2]:rho*sp.cos(th)}
# use a concrete polynomial cut-off: eta=1 for |Y|<=1, 0 for >=2, C^3
t=rho-1; et=1-(35*t**4-84*t**5+70*t**6-20*t**7); etR=et.subs(rho,R)
bad=0; cnt=0
def integrate_ball(F):
    F=sp.expand(sp.simplify(F.subs(sub)*rho**2*sp.sin(th)))
    F=sp.expand(sp.integrate(sp.expand(sp.expand_trig(F)),(ph,0,2*sp.pi)))
    F=sp.integrate(sp.expand(F),(th,0,sp.pi))
    return sp.simplify(sp.integrate(sp.expand(sp.simplify(F)),(rho,1,2)))
import itertools
tot=[]
for (i,j) in [(0,0)]+[(a,b) for a in range(1,4) for b in range(a,4)]:
    for q in range(4):
        k=sp.zeros(4,4); k[i,j]=k[j,i]=(1 if q==0 else Y[q-1])
        E=DEin(etR*k)
        F=sum(gi[a]*gi[b]*E[a,b]*S[a,b] for a in range(4) for b in range(4))
        lhs=-B*integrate_ball(F); rhs=-8*sp.pi/B*(p[q-1] if (i,j)==(0,0) and q>0 else 0)
        ok=sp.simplify(lhs-rhs)==0; cnt+=1; bad+=(not ok)
        if not ok or (i,j)==(0,0): print((i,j),q,lhs,rhs,ok,flush=True)
print('tested',cnt,'failures',bad)
