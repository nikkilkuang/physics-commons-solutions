"""Corollary 12.6 (sections that are not assumed to be spheres; 1-3) and Proposition 12.7 (further Killing fields; 4-6): the algebra of the proofs.
1. For an arbitrary 2-metric gamma, 1-form Z and function Gamma > 0 (no symmetry, no equation) and h = (Z - dGamma)/Gamma:
      h h/2 - sym D h  =  Z Z/(2 Gamma^2) + D dGamma/Gamma - dGamma dGamma/(2 Gamma^2) - sym D Z/Gamma ,
   so for a Killing field Z the horizon equation Ric = h h/2 - sym D h + Lambda gamma takes the form used in the proof.
2. The data (0.1), all z: they satisfy the horizon equation with these signs; with Gamma = B the 1-form Z = B h + dB is dual to a Killing field;
   Gamma is maximal at the poles, where Z = 0.
3. (1.1), (1.2) are invariant under (x,phi) -> (-x,phi+pi), which has no fixed points on the sphere (sections RP^2).
4. The identities behind (12.26) and (12.27), on H, for an arbitrary metric in Gaussian null coordinates; the third Killing field of (1.1) as an example.
5. The change of the transversal derivative dot mu under a change of the cut, (11.1), for an arbitrary metric and an arbitrary (not axisymmetric) cut.
6. The tangential part of L_xi g on H for an arbitrary metric and vector field; F on the axis; the third Killing field also for E = 0.
usage: check_compact.py"""
import sympy as sp
x,ph=sp.symbols('x phi',real=True); z=sp.symbols('z',positive=True); co=[x,ph]; sym=lambda M:(M+M.T)/2
def christoffel(g):
    gi=g.inv(); return [[[sum(gi[i,l]*(sp.diff(g[l,a],co[b])+sp.diff(g[l,b],co[a])-sp.diff(g[a,b],co[l])) for l in (0,1))/2 for b in (0,1)] for a in (0,1)] for i in (0,1)]
def D(w,G): return sp.Matrix(2,2,lambda a,b:sp.diff(w[b],co[a])-sum(G[m][a][b]*w[m] for m in (0,1)))                      # D_a w_b
def ricci(G): return sp.Matrix(2,2,lambda b,d:sum(sp.diff(G[a][b][d],co[a])-sp.diff(G[a][b][a],co[d])+sum(G[a][a][m]*G[m][b][d]-G[a][d][m]*G[m][b][a] for m in (0,1)) for a in (0,1)))
zero=lambda M:sp.simplify(M)==sp.zeros(2,2)
f=lambda n:sp.Function(n)(x,ph)
g=sp.Matrix([[f('g11'),f('g12')],[f('g12'),f('g22')]]); G=christoffel(g); Z=[f('Z1'),f('Z2')]; Ga=f('Gam'); dG=[sp.diff(Ga,c) for c in co]
h=[(Z[i]-dG[i])/Ga for i in (0,1)]; out=lambda u,v:sp.Matrix(2,2,lambda a,b:u[a]*v[b])
lhs=out(h,h)/2-sym(D(h,G)); rhs=lambda c:c*out(Z,Z)/Ga**2+D(dG,G)/Ga-out(dG,dG)/(2*Ga**2)-sym(D(Z,G))/Ga
print('1. identity for an arbitrary metric, 1-form and function:',zero(lhs-rhs(sp.Rational(1,2))))
print('   control, factor 1 instead of 1/2 (must be False):',zero(lhs-rhs(1)))
lam=3*(1-z)/(3+z); q=lam*z/3; j=(3+z)/(3-z); w=sp.sqrt(z); k0=2*w/j; B=1+z*x**2; p0=(1-x**2)*(1+q*x**2)
g=sp.diag(B/p0,j**2*p0/B); G=christoffel(g); h=[-sp.diff(B,x)/B,-j**2*p0*k0/B**2]
print('2. data (0.1): Ric = h h/2 - sym D h + Lambda gamma:',zero(ricci(G)-out(h,h)/2+sym(D(h,G))-lam*g))
Z=[sp.simplify(B*h[i]+sp.diff(B,co[i])) for i in (0,1)]
print('   Z = B h + dB is Killing:',zero(sym(D(Z,G))),'; Z = -k0 d/dphi:',Z[0]==0 and sp.simplify(Z[1]+k0*g[1,1])==0,'; Z = 0 at the poles, where B is maximal:',sp.simplify(Z[1].subs(x,1))==0==sp.simplify(Z[1].subs(x,-1)))
print('   not static, d h != 0:',sp.simplify(sp.diff(h[1],x))!=0)
r=sp.symbols('r',positive=True); dv,dr,dp,dx=sp.symbols('dv dr dphi dx'); E=z-lam; M=(1+z)**2/(3+z)
gNH=2*B*dv*dr-E*B*r**2*dv**2+j**2*p0/B*(dp-k0*r*dv)**2+B/p0*dx**2
De=(r**2+z)*(1-lam*r**2/3)-2*M*r; rh=r**2+z*x**2; vp=B*dv+w*j/(1+z)*(1-x**2)*dp
gK=-De/rh*vp**2+2*vp*dr+rh/p0*dx**2+p0/rh*(j*(r**2+z)/(1+z)*dp-w*(r**2-1)*dv)**2
print('3. (x,phi) -> (-x,phi+pi) preserves the near-horizon metric and Kerr-(A)dS:',all(sp.simplify(m-m.subs({x:-x,dx:-dx},simultaneous=True))==0 for m in (gNH,gK)))
v=sp.symbols('v',real=True); c4=[v,r,x,ph]; a4=range(4); F,hx,hp,m1,m2,m3=(sp.Function(n)(r,x,ph) for n in ('F','hx','hp','mu11','mu12','mu22')); r0=lambda e:sp.simplify(e.doit().subs(r,0).doit())
g=sp.Matrix([[r**2*F,1,r*hx,r*hp],[1,0,0,0],[r*hx,0,m1,m2],[r*hp,0,m2,m3]]); hh=[0,None,hx,hp]; T=(0,2,3)                 # any metric in GNC, K = d/dv; T: directions tangent to H
xi=[sp.Function('xi%d'%i)(v,r,x,ph) for i in a4]; eta=sum(g[0,c]*xi[c] for c in a4)
LK=lambda b:sum(xi[c]*sp.diff(g[0,b],c4[c])+g[c,b]*sp.diff(xi[c],v)+g[0,c]*sp.diff(xi[c],c4[b]) for c in a4)               # (L_xi g)(K,.)
print('4. any metric in GNC, any xi, X tangent to H: g([K,xi],X) + X(eta) + h(X) eta = (L_xi g)(K,X) on H:',all(r0(sum(g[X,c]*sp.diff(xi[c],v) for c in a4)+sp.diff(eta,c4[X])+hh[X]*eta-LK(X))==0 for X in T))
g0=g.subs(r,0); det=g0[2,2]*g0[3,3]-g0[2,3]**2; gi=sp.Matrix([[0,1,0,0],[1,0,0,0],[0,0,g0[3,3]/det,-g0[2,3]/det],[0,0,-g0[2,3]/det,g0[2,2]/det]]); dg=[[[sp.diff(g[a,b],c4[c]).doit().subs(r,0).doit() for c in a4] for b in a4] for a in a4]
G=[[[sum(gi[i,l]*(dg[l][a][b]+dg[l][b][a]-dg[a][b][l]) for l in a4)/2 for b in a4] for a in a4] for i in a4]                 # Christoffel symbols on H
f0=sp.Function('f')(v,x,ph); H0=[0,None,hx.subs(r,0),hp.subs(r,0)]
def second(V):
    N=[[sp.diff(V[i],c4[a])+sum(G[i][a][c]*V[c] for c in a4) if a!=1 else None for i in a4] for a in a4]
    return lambda a,b,i:sp.diff(N[b][i],c4[a])+sum(G[i][a][c]*N[b][c] for c in a4)-sum(G[c][a][b]*N[c][i] for c in T)       # G[1][a][b]=0 for a,b in T: H is totally geodesic
geo=all(sp.simplify(G[1][a][b])==0 for a in T for b in T); S1,S2=second([f0,0,0,0]),second([1,0,0,0])
Q=lambda a,b:sp.diff(f0,c4[a],c4[b])-sum(G[c][a][b]*sp.diff(f0,c4[c]) for c in T)-(H0[a]*sp.diff(f0,c4[b])+H0[b]*sp.diff(f0,c4[a]))/2
print('   H is totally geodesic:',geo,'; second derivative of f K minus f times that of K is the K-multiple in (12.26):',all(sp.simplify(S1(a,b,i)-f0*S2(a,b,i)-(Q(a,b) if i==0 else 0))==0 for a in T for b in T for i in a4))
C=[v**2/2,-(v*r+1/E),0,-k0*v/E]; pp=j**2*p0/B; gN=sp.Matrix([[-E*B*r**2+pp*k0**2*r**2,B,0,-pp*k0*r],[B,0,0,0],[0,0,B/p0,0],[-pp*k0*r,0,0,pp]])
L=sp.Matrix(4,4,lambda a,b:sum(C[c]*sp.diff(gN[a,b],c4[c])+gN[c,b]*sp.diff(C[c],c4[a])+gN[a,c]*sp.diff(C[c],c4[b]) for c in a4)); e=sp.simplify(sum(gN[0,c]*C[c] for c in a4).subs(r,0))
print('   example: C = v^2/2 d_v - (v r + 1/E) d_r - (k0 v/E) d_phi is a Killing field of (1.1):',sp.simplify(L)==sp.zeros(4,4),'; eta = -B/E:',sp.simplify(e+B/E)==0,'; d eta + eta h = -b (d_phi)^flat with b = -k0/E:',sp.simplify(sp.diff(e,x)+e*h[0])==0==sp.simplify(e*h[1]-k0/E*pp))
fc=sp.Function('f')(x,ph); df=[sp.diff(fc,x),sp.diff(fc,ph)]; gm=g0[2:,2:]; gmi=gi[2:,2:]; up=gmi*sp.Matrix(df); R0=lambda e:e.doit().subs(r,0).doit()      # new cut v = f(x,phi)
N1=[-(sp.Matrix(df).T*up)[0]/2,1,-up[0],-up[1]]; e1=[[df[0],0,1,0],[df[1],0,0,1]]; dot=lambda a,b:sum(g0[i,l]*a[i]*b[l] for i in a4 for l in a4)
nrm=sp.simplify(dot(N1,N1))==0 and sp.simplify(dot(N1,[1,0,0,0]))==1 and all(sp.simplify(dot(N1,t))==0 for t in e1)
L1=[[R0(sum(N1[c]*sp.diff(g[a,b],c4[c])+g[c,b]*sp.diff(N1[c],c4[a])+g[a,c]*sp.diff(N1[c],c4[b]) for c in a4)) for b in a4] for a in a4]
G2=[[[G[i+2][a+2][b+2] for b in (0,1)] for a in (0,1)] for i in (0,1)]; HH=[H0[2],H0[3]]
diff=sp.Matrix(2,2,lambda a,b:sum(L1[i][l]*e1[a][i]*e1[b][l] for i in a4 for l in a4)-R0(sp.diff(g[2+a,2+b],r))+2*D(df,G2)[a,b]-HH[a]*df[b]-HH[b]*df[a])
print('5. (11.1), any metric in GNC, any new cut v = f(x,phi): N\' is the null normal of the cut with g(N\',K) = 1:',nrm,'; dot mu\' = dot mu - 2 D df + h df + df h:',zero(diff))
LT=lambda a,b:sum(xi[c]*sp.diff(g[a,b],c4[c])+g[c,b]*sp.diff(xi[c],c4[a])+g[a,c]*sp.diff(xi[c],c4[b]) for c in a4); be=[xi[2].subs(r,0),xi[3].subs(r,0)]                # tangential part of L_xi g on H
Lb=lambda a,b:sum(be[c]*sp.diff(gm[a,b],co[c])+gm[c,b]*sp.diff(be[c],co[a])+gm[a,c]*sp.diff(be[c],co[b]) for c in (0,1))
print('6. any metric in GNC, any xi: (L_xi g)_ab = eta dot mu_ab + (L_beta gamma)_ab on H:',all(sp.simplify(r0(LT(a+2,b+2))-xi[1].subs(r,0)*r0(sp.diff(g[a+2,b+2],r))-Lb(a,b))==0 for a in (0,1) for b in (0,1)))
print('   (1.1): GNC radius B r, so F = g(K,K)/(B r)^2; on the axis x = 1 F = -E/(1+z):',sp.simplify((gN[0,0]/(B*r)**2).subs(x,1)+E/(1+z))==0)
b0,p1=sp.Function('b')(x),sp.Function('p')(x); ks,Es=sp.symbols('k E'); gG=lambda e:sp.Matrix([[-e*b0*r**2+p1*ks**2*r**2,b0,0,-p1*ks*r],[b0,0,0,0],[0,0,1/p1,0],[-p1*ks*r,0,0,p1]])
lie=lambda m,V:sp.Matrix(4,4,lambda a,b:sum(V[c]*sp.diff(m[a,b],c4[c])+m[c,b]*sp.diff(V[c],c4[a])+m[a,c]*sp.diff(V[c],c4[b]) for c in a4))
print('   third Killing field for arbitrary B(x), gamma(x) and constants k0, E: E /= 0:',sp.simplify(lie(gG(Es),[v**2/2,-(v*r+1/Es),0,-ks*v/Es]))==sp.zeros(4,4),'; E = 0, d_r + k0 v d_phi:',sp.simplify(lie(gG(0),[0,1,0,ks*v]))==sp.zeros(4,4))
