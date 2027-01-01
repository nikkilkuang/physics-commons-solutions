"""Section 10 (one U(1)): exact checks.   usage: check7_one_u1_reduction.py [a|b|c|s]   (default: all)
(a) data with a Killing field K=d_tau without zeros: gam=V^2(dtau+om)^2+h, h=E(dX^2+dY^2), A=al(dtau+om)+a (e=1).  With a=-(Gam/2V)*_B d al, d om=kap vol_h,
    kap=(k0-3al^2)/(Gam V^3), every component of (1.7)-(1.9) is a linear combination of F1..F4, Re H, Im H.  Tested exactly on random rational 2-jets [a]
    and proved symbolically [s]: the same code run on the 28 indeterminate jet coefficients (FLINT polynomials over Q; all denominators are monomials in V,Gam,E).
(b) restriction V=m sech r, al=m tanh r, k0=-m^2, Gam=e^t cosh r, E=e^S cosh r:  F1..F4 <=> G1..G3; form of H; identity for d_zbar H.  Symbolic (rational functions of jets).
(c) the background on S^3 (Section 10.2): g_0 = round + ..., scalar curvature of g^, D^ = Lap_{S^3}-(p-q)^2 d_th^2, divergence of grad ln L, integral of d theta_0, eigenfunctions, volume of D(Gam+,Gam-,E)."""
import sympy as sp, random, sys, time
from fractions import Fraction as Fr
t0=time.time()
# ---------- symbolic coefficients: P/(V^a G^b E^c), P a polynomial over Q in the 28 jet coefficients
from flint import fmpq_mpoly_ctx,Ordering,fmpq
NM=[a+str(i) for a in ('V','G','E','a') for i in range(6)]+['W0','W1','W2','k0']; CT=fmpq_mpoly_ctx.get(NM,Ordering.degrevlex); GN=dict(zip(NM,CT.gens())); B3=[GN['V0'],GN['G0'],GN['E0']]
class L:
    def __init__(s,P,e=(0,0,0)): s.P,s.e=P,e
    @staticmethod
    def of(o): return o if isinstance(o,L) else L(CT.constant(fmpq(Fr(o).numerator,Fr(o).denominator)))
    def lift(s,e):
        P=s.P
        for b,x,y in zip(B3,e,s.e):
            if x>y: P=P*b**(x-y)
        return P
    def __add__(s,o): o=L.of(o); e=tuple(map(max,s.e,o.e)); return L(s.lift(e)+o.lift(e),e)
    __radd__=__add__
    def __neg__(s): return L(-s.P,s.e)
    def __sub__(s,o): return s+(-L.of(o))
    def __rsub__(s,o): return L.of(o)+(-s)
    def __mul__(s,o): o=L.of(o); return L(s.P*o.P,tuple(x+y for x,y in zip(s.e,o.e)))
    __rmul__=__mul__
    def inv(s):                                      # only for c*V0^i G0^j E0^k
        d=s.P.to_dict(); assert len(d)==1; (mon,c),=d.items(); ex=(mon[0],mon[6],mon[12]); assert sum(mon)==sum(ex); P=CT.constant(1/c); net=tuple(x-y for x,y in zip(ex,s.e))
        for b,x in zip(B3,net):
            if x<0: P=P*b**(-x)
        return L(P,tuple(max(x,0) for x in net))
    def __truediv__(s,o): return s*L.of(o).inv()
    def __rtruediv__(s,o): return L.of(o)*s.inv()
    def __eq__(s,o): return (s-L.of(o)).P==0
def sym(a): return J({i:L(GN[a+str(n)]) for n,i in enumerate(IDX)})
# ---------- truncated Taylor arithmetic in (X,Y) up to total order 2 (exact rationals)
IDX=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
class J:
    def __init__(s,c): s.c=c
    @staticmethod
    def const(a): return J({i:((a if isinstance(a,L) else Fr(a)) if i==(0,0) else Fr(0)) for i in IDX})
    def _l(s,o): return o if isinstance(o,J) else J.const(o)
    def __add__(s,o): o=s._l(o); return J({i:s.c[i]+o.c[i] for i in IDX})
    __radd__=__add__
    def __neg__(s): return J({i:-s.c[i] for i in IDX})
    def __sub__(s,o): return s+(-s._l(o))
    def __rsub__(s,o): return s._l(o)-s
    def __mul__(s,o):
        o=s._l(o); r={i:Fr(0) for i in IDX}
        for a in IDX:
            for b in IDX:
                k=(a[0]+b[0],a[1]+b[1])
                if k in r: r[k]+=s.c[a]*o.c[b]
        return J(r)
    __rmul__=__mul__
    def inv(s):
        a=s.c[(0,0)]; n=J({i:(s.c[i]/a if i!=(0,0) else Fr(0)) for i in IDX}); return (J.const(1)-n+n*n)*J.const(1/a)
    def __truediv__(s,o): return s*s._l(o).inv()
    def __rtruediv__(s,o): return s._l(o)*s.inv()
    def d(s,k): # derivative (order drops by one; missing coefficients set to 0 and never used)
        r={i:Fr(0) for i in IDX}
        for i in IDX:
            j=(i[0]+(k==1),i[1]+(k==2))
            if j in s.c: r[i]=s.c[j]*(j[0] if k==1 else j[1])
        return J(r)
    def v(s): return s.c[(0,0)]
def rnd(pos=False):
    c={i:Fr(random.randint(-9,9),random.randint(1,7)) for i in IDX}
    if pos: c[(0,0)]=Fr(random.randint(2,9),random.randint(1,5))
    return J(c)
def part_a(seed,mut=Fr(3)):
    if seed is None: V,G,E,al=[sym(a) for a in ('V','G','E','a')]; k0=J.const(L(GN['k0'])); W=J({i:Fr(0) for i in IDX}); W.c[(0,0)],W.c[(0,1)],W.c[(0,2)]=[L(GN['W%d'%i]) for i in range(3)]
    else: random.seed(seed); V,G,E=rnd(True),rnd(True),rnd(True); al=rnd(); k0=Fr(random.randint(-20,-1),3); W=rnd()
    d=lambda F,k: F.d(k) if k else J.const(0)
    kap=(k0-mut*al*al)/(G*V*V*V); WX=kap*E; W.c[(1,0)]=WX.c[(0,0)]; W.c[(2,0)]=WX.c[(1,0)]/2; W.c[(1,1)]=WX.c[(0,1)]     # W_X=kap E to first order
    one,z=J.const(1),J.const(0); om=[one,z,W]; g=[[V*V*om[i]*om[j]+(E if i==j and i>0 else z) for j in range(3)] for i in range(3)]
    iV=1/(V*V); iE=1/E; gi=[[iV+W*W*iE,z,-(W*iE)],[z,iE,z],[-(W*iE),z,iE]]; c=G/(2*V); a=[z,c*d(al,2),-(c*d(al,1))]; A=[al*om[i]+a[i] for i in range(3)]
    R3=range(3); Gam=[[[sum((gi[i][l]*(d(g[l][j],k)+d(g[l][k],j)-d(g[j][k],l)) for l in R3),z)*Fr(1,2) for k in R3] for j in R3] for i in R3]
    Ric=[[sum((d(Gam[i][j][k],i)-d(Gam[i][j][i],k)+sum((Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][j][i] for l in R3),z) for i in R3),z) for k in R3] for j in R3]
    u=sum((gi[i][j]*A[i]*A[j] for i in R3 for j in R3),z); hs=lambda i,j: d(d(G,j),i)-sum((Gam[l][i][j]*d(G,l) for l in R3),z)
    Rh=lambda i,j: hs(i,j)/G-d(G,i)*d(G,j)/(2*G*G)+(1+8*u)/(2*G*G)*g[i][j]-6*A[i]*A[j]/(G*G)
    D=[[(Ric[i][j]-Rh(i,j)) for j in R3] for i in R3]; w=W
    # frame e0=d_tau/V, e1~d_X, e2~(d_Y-W d_tau); components in units: E_ij multiplied by E (no square roots)
    E00=(D[0][0]*iV).v(); E01=D[0][1].v(); E02=(D[0][2]-w*D[0][0]).v(); E11=(D[1][1]*iE).v(); E12=((D[1][2]-w*D[0][1])*iE).v(); E22=((D[2][2]-2*w*D[0][2]+w*w*D[0][0])*iE).v()
    ip=lambda F,H:(d(F,1)*d(H,1)+d(F,2)*d(H,2))*iE; Lap=lambda F:(d(d(F,1),1)+d(d(F,2),2))*iE; gx=lambda F,H: ip(F,H)/(F*H); Ll=lambda F: Lap(F)/F-gx(F,F)   # Ll=Lap ln F
    kk=k0-3*al*al; G2=G*G; gg,gv,vv=gx(G,G),gx(G,V),gx(V,V); aa=ip(al,al)
    F1=Ll(G)+gg+gv-(-2/G+2/G2+4*al*al/(G2*V*V))-aa*iV
    F2=Ll(V)+gv+vv-(kk*kk/(2*G2*V*V*V*V)-1/(2*G2)+2*al*al/(G2*V*V))+aa*iV
    F3=Lap(al)+ip(G,al)/G-ip(V,al)/V-(2*al*kk/(G2*V*V)-4*al/G2)
    F4=Ll(E)-gg*Fr(1,2)-2*gv+aa*iV*Fr(1,2)+Fr(3,2)*kk*kk/(G2*V*V*V*V)+Fr(5,2)/G2+14*al*al/(G2*V*V)-2/G      # scalar curvature of h = -Lap ln E
    T=G*V; dq=lambda F,H: d(F,1)*d(H,1)-d(F,2)*d(H,2); ds=lambda F,H: d(F,1)*d(H,2)+d(F,2)*d(H,1)
    HR=(d(d(T,1),1)-d(d(T,2),2)-dq(E,T)*iE-2*dq(G,V)-T*Fr(1,2)*dq(G,G)/G2+Fr(3,2)*G/V*dq(al,al))*iE       # 4H = E(HR - i HI)
    HI=(2*d(d(T,2),1)-ds(E,T)*iE-2*ds(G,V)-T*Fr(1,2)*ds(G,G)/G2+Fr(3,2)*G/V*ds(al,al))*iE
    F1,F2,F3,F4=[F.v() for F in (F1,F2,F3,F4)]; res=dict(E00=E00+F2,E01=E01,E02=E02,trace=E11+E22+F1+F2+F4,HR=E11-E22+(HR/T).v(),HI=2*E12+(HI/T).v())
    lap3=Lap(G)+ip(V,G)/V; res['Gamma']=((lap3-(-2+2/G*(1+2*u)))/G).v()-F1
    dA=lambda i,j: d(A[j],i)-d(A[i],j); det=V*E; up=[sum((gi[i][j]*A[j] for j in R3),z) for i in R3]; eps=lambda i,j,k: (i-j)*(j-k)*(k-i)//2
    st=lambda i,j: det*sum((eps(k,i,j)*up[k] for k in R3),z); M=[(dA(i,j)-2/G*st(i,j)).v() for i,j in ((0,1),(0,2),(1,2))]
    res['Max01'],res['Max02']=M[0],M[1]; res['Max12']=M[2]+(E*G/(2*V)).v()*F3
    return res,dict(F=(F1,F2,F3,F4))
# ---------- (b) symbolic jets
def part_b():
    N=4; P=[(i,j) for n in range(N) for i in range(n,-1,-1) for j in (n-i,)]
    t={ij:sp.Symbol('t%d%d'%ij) for ij in P}; S={ij:sp.Symbol('S%d%d'%ij) for ij in P}; r={ij:sp.Symbol('r%d%d'%ij) for ij in P}
    p,q,w,m=sp.symbols('p q w m',positive=True)       # e^t, e^S, e^r
    def D(F,k):
        out=0
        for base,ex in ((t,p),(S,q),(r,w)):
            step=lambda ij:(ij[0]+(k==1),ij[1]+(k==2))
            out+=sp.diff(F,ex)*ex*base[step((0,0))]
            for ij in P:
                if step(ij) in base and ij!=(0,0): out+=sp.diff(F,base[ij])*base[step(ij)]
        return out
    ch=(w+1/w)/2; sh=(w-1/w)/2; th=sh/ch; c3=(w**3+w**-3)/2; s3=(w**3-w**-3)/2
    grad=lambda base:(base[(1,0)],base[(0,1)]); lap=lambda base: base[(2,0)]+base[(0,2)]; i0=lambda a,b:a[0]*b[0]+a[1]*b[1]
    eA,eB=q/p,q/p**2; G1=lap(t)+i0(grad(t),grad(t))+2*eA-2*eB*c3; G2=lap(r)+i0(grad(t),grad(r))+2*eB*s3; G3=lap(S)-i0(grad(t),grad(t))/2+sp.Rational(3,2)*i0(grad(r),grad(r))-2*eA+4*eB*c3
    # gradients/Laplacians of g=t+ln cosh r, v=ln m-ln cosh r, sg=S+ln cosh r, al=m tanh r
    dl=(th*r[(1,0)],th*r[(0,1)]); Ll=th*lap(r)+i0(grad(r),grad(r))/ch**2; add=lambda a,b,s=1:(a[0]+s*b[0],a[1]+s*b[1])
    gg=add(grad(t),dl); v=(-dl[0],-dl[1]); Lg,Lv,Ls=lap(t)+Ll,-Ll,lap(S)+Ll; da=(m*r[(1,0)]/ch**2,m*r[(0,1)]/ch**2); La=m*(lap(r)/ch**2-2*th/ch**2*i0(grad(r),grad(r)))
    Gg,Vv,a_,es=p*ch,m/ch,m*th,q*ch; kk=-m**2-3*a_**2; ggv=add(gg,v); R=sp.Rational
    F1=Lg+i0(gg,ggv)-es*(-2/Gg+2/Gg**2+4*a_**2/(Gg*Vv)**2)-i0(da,da)/Vv**2
    F2=Lv+i0(v,ggv)-es*(kk**2/(2*Gg**2*Vv**4)-1/(2*Gg**2)+2*a_**2/(Gg*Vv)**2)+i0(da,da)/Vv**2
    F3=La+i0(add(gg,v,-1),da)-es*(2*a_*kk/(Gg*Vv)**2-4*a_/Gg**2)
    F4=Ls-i0(gg,gg)/2-2*i0(gg,v)+i0(da,da)/(2*Vv**2)+es*(R(3,2)*kk**2/(Gg**2*Vv**4)+R(5,2)/Gg**2+14*a_**2/(Gg*Vv)**2-2/Gg)
    z=lambda ex: sp.cancel(sp.together(ex)); out={'F1+F2-G1':z(F1+F2-G1),'F2+tanh(r)G2':z(F2+th*G2),'F3-m sech(r)^2 G2':z(F3-m/ch**2*G2),'F4+F2-G3':z(F4+F2-G3)}
    I=sp.I; Dz=lambda F:(D(F,1)-I*D(F,2))/2; Db=lambda F:(D(F,1)+I*D(F,2))/2; g1=lambda b:(b[(1,0)]-I*b[(0,1)])/2
    tz,Sz,rz=g1(t),g1(S),g1(r); tzz=sp.expand((t[(2,0)]-2*I*t[(1,1)]-t[(0,2)])/4); H=p*(tzz+tz**2/2-Sz*tz+R(3,2)*rz**2)
    T=m*p; lgz=th*rz; Tzz=Dz(Dz(T)); Hg=Tzz-(Sz+lgz)*Dz(T)-2*Dz(Gg)*Dz(Vv)-T*(tz+lgz)**2/2+R(3,2)*Gg*Dz(a_)**2/Vv; out['H(general)-m H']=z(Hg-m*H)
    out['4 d_zbar H-[d_z(p G1)-p(S_z+t_z)G1-p t_z G3+3 p r_z G2], p=e^t']=z(4*Db(H)-(Dz(p*G1)-p*(Sz+tz)*G1-p*tz*G3+3*p*rz*G2))
    return out
# ---------- (c) background
def part_c():
    x,p,q,a1,a2,th=sp.symbols('x p q phi1 phi2 theta',positive=True); y=1-x; L=p*y+q*x; Z=lambda e: sp.simplify(sp.together(sp.expand(e))); out={}
    # metrics on S^3 in (x,phi1,phi2): g0=(y dphi1+x dphi2)^2+g^,  g^=dx^2/(4xy)+(xy/L^2)(q dphi1-p dphi2)^2
    ro=sp.diag(1/(4*x*y),y,x); v=sp.Matrix([0,y,x]); w=sp.Matrix([0,q,-p]); g0=sp.diag(1/(4*x*y),0,0)+v*v.T+x*y/L**2*w*w.T; out['det g0 - det round']=Z(g0.det()-ro.det())
    # (10.4): g0 = round - ((n-1)/L^2) theta_s*( x(1+L) y dphi1 - y(n+L) x dphi2 ), n=p, q=1 : products of the smooth forms y dphi1, x dphi2 with smooth coefficients
    b1=sp.Matrix([0,x*(1+L)*y,-y*(p+L)*x]); df=(g0-ro+(p-1)/(2*L**2)*(v*b1.T+b1*v.T)).subs(q,1); out['g0-round+((n-1)/L^2) theta_s*(...)']=sorted(set(Z(e) for e in df))
    f=sp.Function('f')(x,th)
    Dh=4*sp.diff(x*y*sp.diff(f,x),x)+L**2/(x*y)*sp.diff(f,th,2)
    def lapl(g):                                     # Laplacian on functions f(x,theta), theta=q phi1-p phi2 : chain rule d_phi1=q d_th, d_phi2=-p d_th
        gi=g.inv(); d=lambda u,i: sp.diff(u,x) if i==0 else (q,-p)[i-1]*sp.diff(u,th); sq=sp.Rational(1,2)
        return sum(d(sq*gi[i,k]*d(f,k),i) for i in range(3) for k in range(3))/sq
    out['Lap_{g0} f - D^ f']=Z(lapl(g0)-Dh); out['Lap_{S3} f-(p-q)^2 f_thth - D^ f']=Z(lapl(ro)-(p-q)**2*sp.diff(f,th,2)-Dh)
    # scalar curvature of g^ = E dx^2+G dth^2 :  R=2K=-(2/sqrt(EG)) (  (sqrt G)_x / sqrt E )_x
    sE,sG=1/(2*sp.sqrt(x*y)),sp.sqrt(x*y)/L; out['R(g^)-(16pq/L^2-4(p+q)/L)']=Z(-2/(sE*sG)*sp.diff(sp.diff(sG,x)/sE,x)-(16*p*q/L**2-4*(p+q)/L)); out['sqrt det g^ - 1/(2L)']=Z(sE*sG-1/(2*L))
    out['D^ ln L + 4(p-q)(p y^2-q x^2)/L^2']=Z(4*sp.diff(x*y*sp.diff(sp.log(L),x),x)+4*(p-q)*(p*y**2-q*x**2)/L**2)
    # theta_0=(y dphi1+x dphi2)/L = c + b(x) dth with constant form c, c(K0)=1:  choose c=dphi1/p; then b=-x/(pL)... check and integrate d theta_0 over the orbit space
    b=-x/(p*L); out['theta_0-(dphi1/p+b dth)']=[Z(y/L-(1/p+b*q)),Z(x/L-(-b*p))]; out['int d theta_0 + 2pi/(pq)']=Z(2*sp.pi*(b.subs(x,1)-b.subs(x,0))+2*sp.pi/(p*q))
    out['theta_0(K0)-1']=Z((y*p+x*q)/L-1)
    # eigenfunctions and orthonormality for (p,q)=(5,1),(3,2), a few (j,l)
    bad=[]
    for P,Q in ((5,1),(3,2)):
        for j in range(3):
            for l in range(3):
                a,bb=j*Q,j*P; k=j*(P+Q)+2*l; C=sp.Rational(sp.factorial(l+a+bb)*sp.factorial(l),sp.factorial(l+a)*sp.factorial(l+bb)); X=sp.Symbol('X'); pol=sp.expand(sp.jacobi(l,a,bb,2*X-1))
                r_=sp.sqrt(X)**bb*sp.sqrt(1-X)**a*pol; LL=P*(1-X)+Q*X; ev=4*sp.diff(X*(1-X)*sp.diff(r_,X),X)-j*j*LL**2/(X*(1-X))*r_+(k*(k+2)-j*j*(P-Q)**2)*r_
                if sp.simplify(sp.expand(ev/(sp.sqrt(X)**bb*sp.sqrt(1-X)**a)))!=0: bad.append((P,Q,j,l,'ev'))
                if sp.integrate(sp.expand(C*X**bb*(1-X)**a*pol**2),(X,0,1))!=sp.Rational(1,k+1): bad.append((P,Q,j,l,'norm'))
    out['eigenfunctions/normalisation, failures']=bad
    Gp,Gm,E=sp.symbols('Gp Gm E',positive=True); out['Vol D(G+,G-,E)/(2 pi^2) - 8 E^(3/2)']=sp.simplify(sp.sqrt(16*E**3)*4*sp.pi**2/(2*sp.pi**2)-8*E**sp.Rational(3,2))      # sqrt det gam = sqrt(Gam/(xy)*16E^3xy/Gam)
    # members D(Gp,n Gp,1): |K|^2+A(K)^2=4n for K=n d_phi1+d_phi2   (Remark after Lemma 10.2)
    X=sp.Symbol('X'); n_,Y=p,1-X; gm=n_*Gp; g2=Gp*gm; Gf=Gp*X**2+gm*Y**2+(4*g2-2)*X*Y; P1=Gp**3*X**3+3*Gp**2*X**2*Y+3*Gp*(3*g2-2)*X*Y**2+Y**3; P2=gm**3*Y**3+3*gm**2*X*Y**2+3*gm*(3*g2-2)*X**2*Y+X**3
    KK=(4*Y*P1*n_**2+4*X*P2+2*n_*12*X*Y*(g2-1)*(Gp*X**2+gm*Y**2-X*Y))/Gf**2; AK2=4*(g2-1)*(n_*Y*(2*Gp*X-Y)+X*(2*gm*Y-X))**2/Gf**2; out['|K|^2+A(K)^2-4n on D(Gp,n Gp,1)']=sp.cancel(sp.together(KK+AK2-4*n_))
    return out
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'abcs'; V_=[]; nul=lambda v: all(x==0 for x in v) if isinstance(v,(list,tuple)) else v==0
    if 'b' in w:
        for k,v in part_b().items(): V_.append(nul(v)); print('(b)',k,'=',v); sys.stdout.flush()
    if 'a' in w:
        for s in range(1,7): r,inf=part_a(s); V_+=[x==0 for x in r.values()]; print('(a) seed',s,'all residuals zero:',all(x==0 for x in r.values()),'  [size of F1..F4: %s]'%', '.join('%.3g'%float(x) for x in inf['F'])); 
        r,inf=part_a(1,Fr(14,5)); V_.append(any(x!=0 for x in r.values())); print('(a) negative control (3 -> 14/5 in the twist): nonzero residuals:',[k for k,x in r.items() if x!=0])
    if 'c' in w:
        for k,v in part_c().items(): V_.append(nul(v)); print('(c)',k,'=',v); sys.stdout.flush()
    if 's' in w:
        r,inf=part_a(None); V_+=[bool(x==0) for x in r.values()]; print('(s) symbolic, 28 indeterminates: identities that hold:',{k:bool(x==0) for k,x in r.items()},' [number of terms of F1..F4: %s]'%', '.join(str(len(x.P)) for x in inf['F']))
        r,inf=part_a(None,Fr(14,5)); V_.append(any(not x==0 for x in r.values())); print('(s) negative control (3 -> 14/5 in the twist): identities that fail:',[k for k,x in r.items() if not x==0])
    print('time %.1fs'%(time.time()-t0))
    V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if V_ and all(V_) else 'FAILED'); raise SystemExit(0 if V_ and all(V_) else 1)
