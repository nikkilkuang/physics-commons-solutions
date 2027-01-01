"""Symbolic check of the reduction g = V^2 da^2 + e^{2u}(dx^2+dy^2), phi=phi(x,y): Ric = (3/2) dphi dphi + P(phi) g, Lap phi = Q = P'/3 ; and of the holomorphic differential Phi = V_ww-2u_wV_w+(3/2)V phi_w^2 (NOTES.md). Last line ALL OK."""
import sympy as sp
x,y,a=sp.symbols('x y a'); V,u,p=[sp.Function(n)(x,y) for n in ('V','u','p')]; P=sp.Function('P'); 
X=[a,x,y]; g=sp.diag(V**2,sp.exp(2*u),sp.exp(2*u)); gi=g.inv()
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
def ric(j,k): return sp.simplify(sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(3)) for i in range(3)))
L=lambda f: sp.diff(f,x,2)+sp.diff(f,y,2); D=lambda f,h: sp.diff(f,x)*sp.diff(h,x)+sp.diff(f,y)*sp.diff(h,y)
R=sp.Matrix(3,3,lambda j,k: ric(j,k))
E=[R[i,j]-sp.Rational(3,2)*sp.diff(p,X[i])*sp.diff(p,X[j])-P(p)*g[i,j] for i in range(3) for j in range(i,3)]
E1=L(V)+P(p)*sp.exp(2*u)*V; E3=L(u)+P(p)*sp.exp(2*u)/2+sp.Rational(3,4)*D(p,p)
ok=[]
def zero(t,*e): e=[sp.simplify(q) for q in e]; ok.append(all(q==0 for q in e)); print('%s = %s'%(t,', '.join(map(str,e))),flush=True)
zero('E_aa + V e^{-2u} E1',E[0]+V*sp.exp(-2*u)*E1)
zero('(E_xx+E_yy)/2 + E3 + E1/(2V)',(E[3]+E[5])/2+E3+E1/(2*V)); zero('E_ax, E_ay',E[1],E[2])
Lap=sum(sp.diff(V*sp.exp(2*u)*gi[i,i]*sp.diff(p,X[i]),X[i]) for i in range(3))/(V*sp.exp(2*u)); zero('Lap phi e^{2u} - (L p + DV.Dp/V)',Lap*sp.exp(2*u)-L(p)-D(V,p)/V)
# trace-free part: V*(E_xx-E_yy)/2 , V*E_xy ; Phi = V_ww-2u_wV_w+(3/2)V p_w^2
tf1=sp.simplify(V*(E[3]-E[5])/2); tf2=sp.simplify(V*E[4])
Phi_re=(sp.diff(V,x,2)-sp.diff(V,y,2))/4-(sp.diff(u,x)*sp.diff(V,x)-sp.diff(u,y)*sp.diff(V,y))/2+sp.Rational(3,8)*V*(sp.diff(p,x)**2-sp.diff(p,y)**2)
Phi_im=-sp.diff(V,x,y)/2+(sp.diff(u,x)*sp.diff(V,y)+sp.diff(u,y)*sp.diff(V,x))/2-sp.Rational(3,4)*V*sp.diff(p,x)*sp.diff(p,y)
zero('trace-free part + 2 Phi (real, imaginary part)',tf1+2*Phi_re,tf2-2*Phi_im)
# holomorphic: dbar Phi = 0 modulo the three equations, with Q=P'/3
Vxx=sp.solve(E1,sp.diff(V,x,2))[0]; Lp=sp.exp(2*u)*sp.diff(P(p),p)/3-D(V,p)/V
c1=sp.diff(Phi_re,x)-sp.diff(Phi_im,y); c2=sp.diff(Phi_re,y)+sp.diff(Phi_im,x)
def red(e):
    e=e.doit()
    s3={sp.diff(V,x,3):sp.diff(-P(p)*sp.exp(2*u)*V,x)-sp.diff(V,x,y,y),sp.diff(V,x,2,y):sp.diff(-P(p)*sp.exp(2*u)*V,y)-sp.diff(V,y,3)}
    e=e.subs(s3).doit(); s2={sp.diff(V,x,2):-P(p)*sp.exp(2*u)*V-sp.diff(V,y,2),sp.diff(u,x,2):-P(p)*sp.exp(2*u)/2-sp.Rational(3,4)*D(p,p)-sp.diff(u,y,2),sp.diff(p,x,2):Lp-sp.diff(p,y,2)}
    return sp.simplify(sp.expand(e.subs(s2).doit()))
zero('dbar Phi modulo the equations (real, imaginary part)',red(c1),red(c2)); # on the boundary circle r = 1, where V = 0 and e^u = -V_r (smoothness of the axis): Im(w^2 Phi) = -(1/2) V_r d_psi( ln|V_r| - u ) = 0 ; written in polar coordinates w = r e^{i psi}
r_,q_=sp.symbols('r psi',positive=True); v,U,F=[sp.Function(n)(r_,q_) for n in ('v','U','F')]; W=(1-r_)*v; dw=lambda f: (sp.diff(f,r_)-sp.I*sp.diff(f,q_)/r_)/2        # w d/dw = (r d_r - i d_psi)/2 ; w^2 f_ww = (w d_w)^2 f - w d_w f
T=lambda f: r_*dw(f); w2=T(T(W))-T(W)-2*T(U)*T(W)+sp.Rational(3,2)*W*T(F)**2; im=sp.simplify(sp.expand((w2-w2.subs(sp.I,-sp.I))/(2*sp.I)).doit().subs(r_,1).doit()); Vr=sp.diff(W,r_)
claim=sp.simplify((-Vr*sp.diff(sp.log(-Vr)-U,q_)/2).doit().subs(r_,1).doit()); zero('on r = 1, V = 0: Im(w^2 Phi) + (1/2) V_r d_psi(ln|V_r| - u)',sp.simplify(im-claim)); print('ALL OK' if all(ok) else 'FAILED'); raise SystemExit(0 if all(ok) else 1)
