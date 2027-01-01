"""Exact tests (rational arithmetic, random 2-jets at a point, dimension 3) of the identities used in Section 15:
 (a) conformal change (15.1)-(15.3): Ric(z^2 g), Hessian and Laplacian of Gamma=1/z, Hodge star;
 (b) formula (15.24) of DeTurck and Shi for Ric(g)-1/2 L_V g;
 (c) divergence identities of Lemma 15.1: B(Ric)=0 is the Bianchi identity; B(L_V g) = Delta V + Ric(V) (tested with 3-jets: polynomial metrics and fields)."""
import random; from fractions import Fraction as Fr; import numpy as np; import sympy as sp
if not __debug__: raise SystemExit("do not run with python -O or PYTHONOPTIMIZE: the inequalities are enforced by assert")
random.seed(5); n=3; R=range(n); es=lambda s,*a: np.einsum(s,*a,optimize=False)
def rnd(*sh,k=9,d=7): return np.array([Fr(random.randint(-k,k),random.randint(1,d)) for _ in range(int(np.prod(sh)))],dtype=object).reshape(sh)
def sym(a,i=0,j=1): return (a+np.swapaxes(a,i,j))/2
I=np.array([[Fr(int(i==j)) for j in R] for i in R],dtype=object)
def inv(g):
    c=np.array([[g[(j+1)%3,(i+1)%3]*g[(j+2)%3,(i+2)%3]-g[(j+1)%3,(i+2)%3]*g[(j+2)%3,(i+1)%3] for j in R] for i in R],dtype=object); return c/sum(g[0,k]*c[k,0] for k in R)
def geom(g,dg,ddg):
    """g_ij, dg[k,i,j], ddg[k,l,i,j] -> inverse, Christoffel G^c_ab, dG[e,c,a,b], Ricci, Riemann R_{ab}{}^c{}_d"""
    H=inv(g); L=(np.einsum('adb->dab',dg)+np.einsum('bda->dab',dg)-dg)/2; G=es('cd,dab->cab',H,L); dH=-es('ca,eab,bd->ecd',H,dg,H); dL=(np.einsum('eadb->edab',ddg)+np.einsum('ebda->edab',ddg)-ddg)/2; dG=es('ecd,dab->ecab',dH,L)+es('cd,edab->ecab',H,dL)
    Rm=np.einsum('acbd->abcd',dG)-np.einsum('bcad->abcd',dG)+es('cae,ebd->abcd',G,G)-es('cbe,ead->abcd',G,G); return H,G,dG,es('abad->bd',Rm),Rm       # R_ab^c_d
def jets(): return sym(rnd(3,3))/6+2*I,sym(rnd(3,3,3),1,2),sym(sym(rnd(3,3,3,3),2,3),0,1)
eps=np.zeros((3,3,3),dtype=int); eps[0,1,2]=eps[1,2,0]=eps[2,0,1]=1; eps[0,2,1]=eps[2,1,0]=eps[1,0,2]=-1
def test_conf():
    g,dg,ddg=jets(); z=Fr(random.randint(2,9),5); dz=rnd(3); ddz=sym(rnd(3,3)); H,G,dG,Ric,Rm=geom(g,dg,ddg); hess=lambda df,ddf,G: ddf-es('cab,c->ab',G,df)
    ga=z*z*g; dga=2*z*es('k,ij->kij',dz,g)+z*z*dg; ddga=2*es('k,l,ij->klij',dz,dz,g)+2*z*es('kl,ij->klij',ddz,g)+2*z*(es('k,lij->klij',dz,dg)+es('l,kij->klij',dz,dg))+z*z*ddg
    H2,G2,_,Ric2,_=geom(ga,dga,ddga); dph=-dz/z; ddph=-ddz/z+es('a,b->ab',dz,dz)/z**2; Hp=hess(dph,ddph,G); Lp=es('ab,ab->',H,Hp); n2=es('ab,a,b->',H,dph,dph); pp=es('a,b->ab',dph,dph)
    a=(Ric2==Ric+Hp+pp+(Lp-n2)*g).all(); dGa=-dz/z**2; ddGa=-ddz/z**2+2*es('a,b->ab',dz,dz)/z**3; HG=hess(dGa,ddGa,G2); b=(z*HG==Hp+3*pp-n2*g).all(); c=es('ab,ab->',H2,HG)==Lp/z**3
    # star_gamma A = z star_g A (as 2-forms: sqrt(det gamma) gamma^{-1} = z^3 z^{-2} sqrt(det g) g^{-1}), and |A|_gamma^2 = z^{-2}|A|_g^2
    d=(H2*z*z==H).all(); return a and b and c and d
def test_shi():
    # reference metric: normal coordinates (value I, first derivatives 0), arbitrary second derivatives; g=ghat+h with arbitrary 2-jet
    ddh0=sym(sym(rnd(3,3,3,3),2,3),0,1); H0,G0,dG0,Rc0,Rm0=geom(I.copy(),0*rnd(3,3,3),ddh0); h=sym(rnd(3,3))/9; dh=sym(rnd(3,3,3),1,2); ddh=sym(sym(rnd(3,3,3,3),2,3),0,1); g=I+h; H,G,dG,Rc,Rm=geom(g,dh,ddh0+ddh)
    # V^c=g^ab(G-G0)^c_ab ; L_V g_ab = V^c d_c g_ab + g_cb d_a V^c + g_ac d_b V^c
    C=G-G0; dC=dG-dG0; dH=-es('ca,eab,bd->ecd',H,dh,H); V=es('ab,cab->c',H,C); dV=es('eab,cab->ec',dH,C)+es('ab,ecab->ec',H,dC); LV=es('c,cab->ab',V,dh)+es('cb,ac->ab',g,dV)+es('ac,bc->ab',g,dV); lhs=Rc-LV/2
    # covariant second derivatives of h at the point: (nabla^2 h)_{ab,ij} = d_a d_b h_ij - (d_a G0^c_bi) h_cj - (d_a G0^c_bj) h_ic   (G0=0 there)
    D2=ddh-es('acbi,cj->abij',dG0,h)-es('acbj,ic->abij',dG0,h); R4=es('abcd->abcd',Rm0)      # R_ab^c_d = R_{abcd} with indices lowered by I: R_ab c d ; Ric_bd=R_{ab a d}
    # K(H)_bp = H^{cd} R_{b c p d} normalised such that K(I)=Ric
    KH=es('cd,cbdp->bp',H,R4); assert (es('cc->',H*0+I)==3) and (es('cd,cbdp->bp',I,R4)==Rc0).all()
    Q=-Fr(1,4)*es('ab,pq,ijabpq->ij',H,H,es('ipa,jqb->ijabpq',dh,dh)+2*es('ajp,qib->ijabpq',dh,dh)-2*es('ajp,biq->ijabpq',dh,dh)-2*es('jpa,biq->ijabpq',dh,dh)-2*es('ipa,bjq->ijabpq',dh,dh))
    rhs=-es('ab,abij->ij',H,D2)/2+(g@KH+KH@g)/2+Q; return (lhs==rhs).all()
def test_div():
    # polynomial metric and vector field with rational coefficients in coordinates x; B(k)_b = nabla^a k_ab - 1/2 d_b tr k
    x=sp.symbols('x0:3'); r=lambda: sp.Rational(random.randint(-4,4),random.randint(2,6)); pol=lambda: sum(r()*x[i]*x[j]*(1+r()*x[k]) for i in R for j in R for k in R)+sum(r()*x[i] for i in R)+r()
    g=sp.Matrix(3,3,lambda i,j: 0); P=[[pol() for j in R] for i in R]
    for i in R:
        for j in R: g[i,j]=(P[i][j]+P[j][i])/10+(2 if i==j else 0)
    V=[pol() for i in R]; at={x[0]:sp.Rational(1,7),x[1]:sp.Rational(-1,5),x[2]:sp.Rational(1,9)}
    H=g.inv(method='ADJ'); Ga=[[[sum(H[c,d]*(sp.diff(g[a,d],x[b])+sp.diff(g[b,d],x[a])-sp.diff(g[a,b],x[d])) for d in R)/2 for b in R] for a in R] for c in R]
    LV=[[sum(V[c]*sp.diff(g[a,b],x[c])+g[c,b]*sp.diff(V[c],x[a])+g[a,c]*sp.diff(V[c],x[b]) for c in R) for b in R] for a in R]
    s=lambda e: sp.sympify(e).subs(at) if hasattr(e,'subs') else e
    Hn=H.subs(at); Gn=[[[s(Ga[c][a][b]) for b in R] for a in R] for c in R]; LVn=[[s(LV[a][b]) for b in R] for a in R]; dLV=[[[s(sp.diff(LV[a][b],x[e])) for b in R] for a in R] for e in R]; dH=[[[s(sp.diff(H[a,b],x[e])) for b in R] for a in R] for e in R]
    div=[sum(Hn[e,a]*(dLV[e][a][b]-sum(Gn[c][e][a]*LVn[c][b]+Gn[c][e][b]*LVn[a][c] for c in R)) for e in R for a in R)-sum(dH[b][a][c]*LVn[a][c]+Hn[a,c]*dLV[b][a][c] for a in R for c in R)/2 for b in R]
    dG=[[[[s(sp.diff(Ga[c][a][b],x[e])) for b in R] for a in R] for c in R] for e in R]; Rm=lambda a,b,c,d: dG[a][c][b][d]-dG[b][c][a][d]+sum(Gn[c][a][e]*Gn[e][b][d]-Gn[c][b][e]*Gn[e][a][d] for e in R); Ric=[[sum(Rm(a,b,a,d) for a in R) for d in R] for b in R]
    Vn=[s(v) for v in V]; dV=[[s(sp.diff(V[c],x[a])) for c in R] for a in R]; ddV=[[[s(sp.diff(V[c],x[a],x[b])) for c in R] for b in R] for a in R]
    D1=[[dV[a][c]+sum(Gn[c][a][e]*Vn[e] for e in R) for c in R] for a in R]
    D2=lambda e,a,c: ddV[e][a][c]+sum(dG[e][c][a][d]*Vn[d]+Gn[c][a][d]*dV[e][d] for d in R)-sum(Gn[d][e][a]*D1[d][c] for d in R)+sum(Gn[c][e][d]*D1[a][d] for d in R)
    lap=[sum(Hn[e,a]*D2(e,a,c) for e in R for a in R) for c in R]; gn=g.subs(at); rhs=[sum(gn[b,c]*lap[c] for c in R)+sum(Ric[b][d]*Vn[d] for d in R) for b in R]; return all(sp.simplify(div[b]-rhs[b])==0 for b in R)
if __name__=='__main__':
    print('conformal change:',all(test_conf() for _ in range(20))); print('formula (15.24):',all(test_shi() for _ in range(20))); print('B(L_V g) = Delta V + Ric(V):',test_div())
