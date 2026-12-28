"""Exact check of the Gaussian-null Ricci formulas (R1)-(R4) of solution.md.
A random (non-axisymmetric) metric g = 2 dv dr + r^2 F dv^2 + 2 r dv h_a dx^a + mu_ab dx^a dx^b with polynomial
coefficients in (r,x,y) is evaluated in exact rational arithmetic; the full 4D Ricci tensor is compared with the formulas."""
import random, sympy as sp, itertools, sys
from fractions import Fraction as Fr
r,x,y=sp.symbols('r x y'); V=[None,r,x,y]          # coordinates (v,r,x,y); nothing depends on v
def rnd(deg,c0=0):
    e=sp.Integer(c0)
    for i,j,k in itertools.product(range(deg+1),repeat=3):
        if i+j+k<=deg: e+=sp.Rational(random.randint(-9,9),random.randint(5,12))*r**i*x**j*y**k
    return e
def run(seed):
    random.seed(seed)
    F=rnd(3); h=[rnd(3),rnd(3)]; m=[[rnd(3,4),rnd(3)],[None,rnd(3,5)]]; m[1][0]=m[0][1]
    pt={r:sp.Rational(1,3),x:sp.Rational(1,5),y:sp.Rational(-1,4)}
    g=sp.zeros(4); g[0,1]=g[1,0]=1; g[0,0]=r**2*F
    for a in range(2):
        g[0,2+a]=g[2+a,0]=r*h[a]
        for b in range(2): g[2+a,2+b]=m[a][b]
    d1=lambda e,i: sp.Integer(0) if i==0 else sp.diff(e,V[i])
    ev=lambda e: sp.Rational(sp.sympify(e).subs(pt))
    G=g.applyfunc(ev); Gi=G.inv()
    dG=[[[ev(d1(g[a,b],c)) for c in range(4)] for b in range(4)] for a in range(4)]
    ddG=[[[[ev(d1(d1(g[a,b],c),d)) for d in range(4)] for c in range(4)] for b in range(4)] for a in range(4)]
    R4=range(4)
    Gam=[[[sum(Gi[a,e]*(dG[e][b][c]+dG[e][c][b]-dG[b][c][e]) for e in R4)/2 for c in R4] for b in R4] for a in R4]
    dGi=[[[-sum(Gi[a,e]*dG[e][f][c]*Gi[f,b] for e in R4 for f in R4) for c in R4] for b in R4] for a in R4]
    dGam=lambda a,b,c,d: sum(dGi[a][e][d]*(dG[e][b][c]+dG[e][c][b]-dG[b][c][e])+Gi[a,e]*(ddG[e][b][c][d]+ddG[e][c][b][d]-ddG[b][c][e][d]) for e in R4)/2
    Ric=sp.zeros(4)
    for b in R4:
        for c in range(b,4):
            Ric[b,c]=Ric[c,b]=sum(dGam(a,b,c,a)-dGam(a,b,a,c) for a in R4)+sum(Gam[a][a][e]*Gam[e][b][c]-Gam[a][c][e]*Gam[e][b][a] for a in R4 for e in R4)
    # ---- formulas, delta = r d/dr, all angular operations with mu_r
    X=[x,y]; dl=lambda e: r*sp.diff(e,r)
    M=sp.Matrix(2,2,lambda a,b:m[a][b]); Mi=M.inv(); R2=range(2)
    det=M.det(); 
    Ch=[[[sum(Mi[a,e]*(sp.diff(M[e,b],X[c])+sp.diff(M[e,c],X[b])-sp.diff(M[b,c],X[e])) for e in R2)/2 for c in R2] for b in R2] for a in R2]
    Bl=M.applyfunc(dl)/2; Bm=Mi*Bl                 # B_ab , B^a_b
    H=Bm.trace(); BB=(Bm*Bm).trace()
    hl=sp.Matrix(h); hu=Mi*hl; hh=(hl.T*hu)[0]; w=F-hh
    J=hl.applyfunc(lambda e: dl(e)+e)-2*Bl*hu
    divB=[sum(sp.diff(Bm[c,a],X[c]) for c in R2)+sum(Ch[c][c][e]*Bm[e,a]-Ch[e][c][a]*Bm[c,e] for c in R2 for e in R2) for a in R2]
    Rrr=-(dl(H)-H)-BB
    Rra=[(dl(J[a])+H*J[a])/2+divB[a]-sp.diff(H,X[a]) for a in R2]
    dh=hl.applyfunc(lambda e: dl(e)+e); P=dl(F)+2*F-(hu.T*dh)[0]
    dhu=Mi*dh; divdh=sum(sp.diff(dhu[a],X[a])+sum(Ch[c][c][a] for c in R2)*dhu[a] for a in R2)
    Rvr=(dl(P)+P+H*P+divdh)/2
    Dh=sp.Matrix(2,2,lambda a,b: sp.diff(h[b],X[a])-sum(Ch[c][a][b]*h[c] for c in R2))   # nabla_a h_b
    Q=Dh+Dh.T+2*w*Bl
    divh=sum(sp.diff(hu[a],X[a])+sum(Ch[c][c][a] for c in R2)*hu[a] for a in R2)
    DB=lambda c,a,b: sp.diff(Bl[a,b],X[c])-sum(Ch[e][c][a]*Bl[e,b]+Ch[e][c][b]*Bl[a,e] for e in R2)
    # Gauss curvature of mu
    dCh=lambda a,b,c,d: sp.diff(Ch[a][b][c],X[d])
    RicM=sp.Matrix(2,2,lambda b,c: sum(dCh(a,b,c,a)-dCh(a,b,a,c) for a in R2)+sum(Ch[a][a][e]*Ch[e][b][c]-Ch[a][c][e]*Ch[e][b][a] for a in R2 for e in R2))
    S=Bm.T*Dh; BBl=Bl*Mi*Bl
    ok=True
    def cmp(name,lhs,rhs):
        nonlocal ok
        d=sp.Rational(lhs)-ev(rhs); ok&=(d==0)
        if d!=0: print('  MISMATCH',name,d)
    r0=pt[r]
    cmp('rr',r0**2*Ric[1,1],Rrr)
    for a in R2: cmp('r%d'%a,r0*Ric[1,2+a],Rra[a])
    cmp('vr',Ric[0,1],Rvr)
    for a in R2:
        for b in range(a,2):
            E=RicM[a,b]+(dl(Q[a,b])+Q[a,b]+H*Q[a,b])/2+divh*Bl[a,b]+sum(hu[c]*DB(c,a,b) for c in R2)-J[a]*J[b]/2-(S[a,b]+S[b,a])-2*w*BBl[a,b]
            cmp('%d%d'%(a,b),Ric[2+a,2+b],E)
    # tracefree part: compact form (R4'), J from (R2): sym nabla J - JJ/2 + 2 h.nabla B + w dl(B) + (w+dl w+div h+H w)B + H sym nabla h + 2 sym B^c_a (dh)_bc - 2 w BB
    DJ=sp.Matrix(2,2,lambda a,b: sp.diff(J[b],X[a])-sum(Ch[c][a][b]*J[c] for c in R2)); curl=Dh-Dh.T        # curl_bc = nabla_b h_c - nabla_c h_b
    star=(DJ+DJ.T)/2-J*J.T/2+sp.Matrix(2,2,lambda a,b: 2*sum(hu[c]*DB(c,a,b) for c in R2)+w*dl(Bl[a,b]))+(w+dl(w)+divh+H*w)*Bl+H*(Dh+Dh.T)/2-2*w*BBl
    star+=sp.Matrix(2,2,lambda a,b: sum(Bm[c,a]*curl[b,c]+Bm[c,b]*curl[a,c] for c in R2))
    diff=star.applyfunc(ev)-Ric[2:,2:]; M0=M.applyfunc(ev); tf=diff-(M0.inv()*diff).trace()/2*M0
    ok&=(tf==sp.zeros(2)); print('  tracefree equation (R4\') exact:',tf==sp.zeros(2))
    return ok
if __name__=='__main__':
    for s in range(1,int(sys.argv[1])+1 if len(sys.argv)>1 else 3): print('seed',s,'all components agree exactly:',run(s),flush=True)
