"""CHECK 6.  SO(3)-invariant horizons (section 7.4 of solution.md): gam=ds^2+f^2 dOmega^2, Gam=psi^2.
(a) e!=0, F-hat=0: the two second-order equations (7.2) imply, identically (the constraint is not needed),
      U' = -4 f^2 psi^2 psi'^2 (1+2 f'^2),   U = f^2 psi^6 [ (f f')(psi'/psi^3)' - (psi'/psi^3)(f f')' ] ;
    (7.2) are the ss- and tangential components of the covariant equation (1.9) (checked with exact jets on a diagonal chart).
(b) e=0, F-hat=(sqrt3/2) k vol(S^2): (psi^2 f f')' = psi^2 (1-k^2/f^2) and, for f=k, psi''/psi = 1/(4k^2).
(c) numerical illustration: shooting from a smooth pole, U<0 up to the first zero of f and the second pole is never smooth unless psi is constant."""
import sympy as sp, numpy as np, time
from scipy.integrate import solve_ivp
t0=time.time()
f,fp,q,qp,e=sp.symbols('f fp q qp e')
f2=f*((1-fp**2)/f**2-2*qp*fp/(q*f)-e**2/(2*q**4)); q2=q*(-e**2/(4*q**4)-f2/f)
d=lambda X: sp.diff(X,f)*fp+sp.diff(X,fp)*f2+sp.diff(X,q)*qp+sp.diff(X,qp)*q2
X1=f*fp; X2=qp/q**3; U=f**2*q**6*(X1*d(X2)-X2*d(X1))
V_=[]
def P_(*a): V_.extend(v for v in a if isinstance(v,bool)); print(*a)
P_("(a) U' + 4 f^2 psi^2 psi'^2 (1+2f'^2) = 0 identically:",sp.simplify(d(U)+4*f**2*q**2*qp**2*(1+2*fp**2))==0)
con=q*q2+qp**2+2*q*qp*fp/f+1-e**2/q**2
cn=sp.expand(sp.numer(sp.together(con))); P_('    third equation is a preserved constraint:',sp.rem(sp.expand(sp.numer(sp.together(d(con)))),cn,e)==0)
# covariant components: use the generic warped metric with symbolic functions
s,th,ph,k=sp.symbols('s theta phi k'); F=sp.Function('F')(s); P=sp.Function('P')(s); X=(s,th,ph)
g=sp.diag(1,F**2,F**2*sp.sin(th)**2); gi=g.inv(); R=range(3)
Gm=[[[sum(gi[a,l]*(sp.diff(g[l,b],X[c])+sp.diff(g[l,c],X[b])-sp.diff(g[b,c],X[l])) for l in R)/2 for c in R] for b in R] for a in R]
Ric=sp.Matrix(3,3,lambda b,c: sum(sp.diff(Gm[a][b][c],X[a])-sp.diff(Gm[a][b][a],X[c])+sum(Gm[a][a][l]*Gm[l][b][c]-Gm[a][c][l]*Gm[l][b][a] for l in R) for a in R))
G=P**2; Hs=sp.Matrix(3,3,lambda b,c: sp.diff(G,X[b],X[c])-sum(Gm[a][b][c]*sp.diff(G,X[a]) for a in R)); dG=[sp.diff(G,x) for x in X]
def rhs(e2,b): 
    b2=b**2; return sp.Matrix(3,3,lambda i,j: Hs[i,j]/G-dG[i]*dG[j]/(2*G**2)+(e2/(2*G**2)+b2)*g[i,j]-(sp.Rational(3,2)*b2 if i==j==0 else 0))
E=(Ric-rhs(e**2,0)).applyfunc(sp.simplify); Fp,Pp=sp.diff(F,s),sp.diff(P,s)
P_('    ss component  :',sp.simplify(E[0,0]+2*(sp.diff(F,s,2)/F+sp.diff(P,s,2)/P+e**2/(4*P**4)))==0,' tangential:',sp.simplify(E[1,1]-(1-Fp**2-F*sp.diff(F,s,2)-2*Pp*F*Fp/P-e**2*F**2/(2*P**4)))==0,' off-diagonal zero:',all(E[i,j]==0 for i in R for j in R if i!=j))
M=(Ric-rhs(0,k/F**2)).applyfunc(sp.simplify)
P_('(b) tangential:',sp.simplify(M[1,1]*P**2-(P**2*(1-k**2/F**2)-sp.diff(P**2*F*Fp,s)))==0,' ss with f=k:',sp.simplify(M[0,0].subs(F,k).doit()+2*(sp.diff(P,s,2)/P-1/(4*k**2)))==0)
def shoot(p0):
    """e=C=1; start at a smooth pole with psi=p0; integrate to the next zero of f (or to s=60)."""
    a=(-1+1/p0**2)/(3*p0); b=-a/p0-1/(4*p0**4); h=1e-4*min(p0**2,1)
    Q2=lambda y:(-1+1/y[2]**2-y[3]**2-2*y[1]/y[0]*y[2]*y[3])/y[2]
    r=lambda t,y:[y[1],y[0]*(-Q2(y)/y[2]-1/(4*y[2]**4)),y[3],Q2(y)]
    ev=lambda t,y:y[0]-1e-3*min(p0**2,1); ev.terminal=True; ev.direction=-1; ev2=lambda t,y:y[2]-1e-3; ev2.terminal=True
    o=solve_ivp(r,(h,60),[h+b*h**3/6,1+b*h*h/2,p0+a*h*h/2,a*h],events=[ev,ev2],rtol=1e-11,atol=1e-13,method='DOP853'); y=o.y
    U=np.array([yy[0]**2*yy[2]**2*(yy[0]*yy[1]*(yy[2]*Q2(yy)-3*yy[3]**2)-yy[2]*yy[3]*(yy[1]**2+yy[0]**2*(-Q2(yy)/yy[2]-1/(4*yy[2]**4)))) for yy in y.T])
    return U[len(U)//2:].max(), U.min(), y[3,-1], y[1,-1]
P0=np.concatenate([np.logspace(-1.2,-0.02,12),np.logspace(0.02,1.3,12)]); rr=[shoot(p) for p in P0]
P_('(c) %d shots: U<0 on the second half of every trajectory:'%len(P0),all(x[0]<0 for x in rr),"; smallest |psi'|+| |f'|-1 | at the end: %.3g"%min(abs(x[2])+abs(abs(x[3])-1) for x in rr))
print('time %.1fs'%(time.time()-t0))
V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if len(V_)==8 and all(V_) else 'FAILED'); raise SystemExit(0 if len(V_)==8 and all(V_) else 1)
