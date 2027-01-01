"""Check, at random rational points and for random polynomial data, the scalar curvature and mean curvature of
 g=(t al)^2 ds^2 + gam_s(dx+t P ds, dx+t P ds)   (coordinates s,x,y)
against  R = 2K(gam_s) - H^2 - |A|^2 - (2/(t al)) * ( t Lap al + d_s H - t P(H) ),
         A = (1/(2 t al)) (d_s gam - t L_P gam),  H = tr A = -(div P)/al when d_s(det gam)=0,
where N=(d_s - tP)/(t al).
usage: check_collar_formula.py [trial]   (trial = 0, 1, 2; without argument all three; the data do not depend on the argument)"""
import sympy as sp, random, sys
only=int(sys.argv[1]) if len(sys.argv)>1 else None
s,x,y=sp.symbols('s x y'); X=(s,x,y); random.seed(5)
def rnd(vs,deg=2):
    e=sp.Rational(random.randint(-3,3),7)
    for a in vs:
        e+=sp.Rational(random.randint(-3,3),11)*a
        for b in vs: e+=sp.Rational(random.randint(-3,3),13)*a*b
    return e
def riem_scalar(g,co):
    n=len(co); gi=g.inv(); 
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],co[k])+sp.diff(g[l,k],co[j])-sp.diff(g[j,k],co[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    return G,gi
def scalar_at(g,co,pt):
    n=len(co); G,gi=riem_scalar(g,co); 
    Gv=[[[G[i][j][k].subs(pt) for k in range(n)] for j in range(n)] for i in range(n)]
    dG=lambda i,j,k,l: sp.diff(G[i][j][k],co[l]).subs(pt)
    R=0; giv=gi.subs(pt)
    for j in range(n):
        for k in range(n):
            if giv[j,k]==0: continue
            r=0
            for i in range(n):
                r+=dG(i,j,k,i)-dG(i,j,i,k)+sum(Gv[i][i][l]*Gv[l][j][k]-Gv[i][k][l]*Gv[l][j][i] for l in range(n))
            R+=giv[j,k]*r
    return R
for trial in range(3):
    t=sp.Rational(1,3)
    al=2+rnd((x,y))/5; P=[rnd((x,y)),rnd((x,y))]
    if trial<2: gam=sp.Matrix([[2+rnd(X)/5,rnd(X)/9],[0,2+rnd(X)/5]]); gam[1,0]=gam[0,1]
    else:   # constant area form: g11=e, g12=b, g22=(c^2+b^2)/e with c=c(x,y)
        e=2+rnd(X)/5; b=rnd(X)/9; c=2+rnd((x,y))/5; gam=sp.Matrix([[e,b],[b,(c**2+b**2)/e]])
    if only is not None and trial!=only: continue      # after the random draws, so that the data stay the same
    Pl=[sum(gam[i,j]*P[j] for j in range(2)) for i in range(2)]
    g=sp.zeros(3,3); g[0,0]=(t*al)**2+t**2*sum(P[i]*Pl[i] for i in range(2))
    for i in range(2):
        g[0,i+1]=g[i+1,0]=t*Pl[i]
        for j in range(2): g[i+1,j+1]=gam[i,j]
    co2=(x,y)
    LP=sp.Matrix(2,2,lambda i,j: sum(P[k]*sp.diff(gam[i,j],co2[k])+gam[k,j]*sp.diff(P[k],co2[i])+gam[i,k]*sp.diff(P[k],co2[j]) for k in range(2)))
    A=(gam.diff(s)-t*LP)/(2*t*al); gi=gam.inv()
    H=(gi*A).trace(); A2=((gi*A)*(gi*A)).trace()
    sq=sp.sqrt(gam.det()); lap=sum(sp.diff(sq*sum(gi[i,j]*sp.diff(al,co2[j]) for j in range(2)),co2[i]) for i in range(2))/sq
    pt={s:sp.Rational(1,5),x:sp.Rational(2,7),y:sp.Rational(-1,4)}
    twoK=scalar_at(gam,co2,pt)
    rhs=(twoK-H**2-A2-(2/(t*al))*(t*lap+sp.diff(H,s)-t*sum(P[k]*sp.diff(H,co2[k]) for k in range(2)))).subs(pt)
    lhs=scalar_at(g,X,pt)
    print("trial",trial,"R direct",sp.N(lhs,15)," formula",sp.N(rhs,15)," diff",sp.N(lhs-rhs,5))
    if trial==2:
        div=sum(sp.diff(sq*P[k],co2[k]) for k in range(2))/sq
        print("  constant area form: H + div P/al =",sp.simplify((H+div/al).subs(pt)))
