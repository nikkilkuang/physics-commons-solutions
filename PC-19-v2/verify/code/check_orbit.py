"""Symbolic checks for Theorem 2.  Circle-symmetric solution g=h+N^2 dtheta^2 on the disk D, h=e^{2A}(dx^2+dy^2), of u(Ric-lam g)=2 Hess u.
hhat=h/N^2 (curvature k), f=1/(N u^2), F=log f, L=log u, q=|dL|^2_hhat, S=N^2(mu/u^2-lam).
Every residual is asserted to be exactly 0; exit code 1 otherwise.  (Cotton tensor of g and the value k=-1 on the axis: check_static.py.)
(1) off shell: (Hess_hhat f + k f hhat - 6 f dL^2)_ij / f = E_ij - E_N h_ij with E the components of (Ric-lam g) - (2/u) Hess u and E_N its value on the unit vector along the circle;
    Lap_hhat L-<dF,dL>-S = N^2/u^2 times (first integral (1.1) minus mu);  k-[3q-|dF|^2+N^2(mu/u^2-3lam/2)] = N^2[tr_D E/2 - 3E_N/2] + the same (1.1) term.
(2) on shell (free 2-jets): dk = 6[q dF-2<dF,dL>dL+dq/2-S dL];  Lap k = <dlog q + 2<dF,dL>dL/q - dF, dk> where dL != 0;
(3) at dL=0: Hess k = -6 det(Hess L) hhat."""
import sympy as sp, sys
BAD=[]
def zero(name,xs):
    xs=[sp.simplify(z) for z in (xs if isinstance(xs,(list,tuple)) else [xs])]; print(name,xs,flush=True); BAD.extend([name] if any(z!=0 for z in xs) else [])
x,y=sp.symbols('x y'); lam,mu=sp.symbols('lambda mu',positive=True)
A,N,u=[sp.Function(n)(x,y) for n in 'ANu']; d=sp.diff; V=(x,y)
def G2(w):  # Christoffel symbols of e^{2w}(dx^2+dy^2)
    wx,wy=d(w,x),d(w,y); return {(0,0,0):wx,(0,0,1):wy,(0,1,1):-wx,(1,0,0):-wy,(1,0,1):wx,(1,1,1):wy}
def hess(f,w,i,j):
    G=G2(w); i,j=min(i,j),max(i,j); return d(f,V[i],V[j])-sum(G[(k,i,j)]*d(f,V[k]) for k in (0,1))
def lap(f,w): return sp.exp(-2*w)*(d(f,x,2)+d(f,y,2))
def ip(f,g,w): return sp.exp(-2*w)*(d(f,x)*d(g,x)+d(f,y)*d(g,y))
def curv(w): return -lap(w,w)
Kh=curv(A); dl=lambda i,j: 1 if i==j else 0
E=[[Kh*sp.exp(2*A)*dl(i,j)-hess(N,A,i,j)/N-2*hess(u,A,i,j)/u-lam*sp.exp(2*A)*dl(i,j) for j in (0,1)] for i in (0,1)]
EN=-lap(N,A)/N-2*ip(N,u,A)/(N*u)-lam
Eu=lap(u,A)/u+ip(N,u,A)/(N*u)-(mu-ip(u,u,A))/u**2+lam
w=A-sp.log(N); f=1/(N*u**2); F=-sp.log(N)-2*sp.log(u); L=sp.log(u); k=curv(w); S=N**2*(mu/u**2-lam); e2w=sp.exp(2*A)/N**2
s=lambda z: sp.simplify(sp.expand(sp.simplify(z)))
Z=[[ (hess(f,w,i,j)+k*f*e2w*dl(i,j)-6*f*d(L,V[i])*d(L,V[j]))/f for j in (0,1)] for i in (0,1)]
al,be,ga=sp.symbols('al be ga')
res=[[s(Z[i][j]-(E[i][j]-(EN)*sp.exp(2*A)*dl(i,j))) for j in (0,1)] for i in (0,1)]
zero('(1) Z_ij - [E_ij - E_N h_ij] =',res[0]+res[1]); zero('    Lap L-<dF,dL>-S - N^2 E_u =',s(lap(L,w)-ip(F,L,w)-S-N**2*Eu))
zero('    k - [N^2 K_h + N Lap N - |dN|^2] =',s(k-(N**2*Kh+N*lap(N,A)-ip(N,N,A))))
trE=sp.exp(-2*A)*(E[0][0]+E[1][1])      # trace over D; Eu = (first integral - mu)/u^2
defect=k-(3*ip(L,L,w)-ip(F,F,w)+N**2*(mu/u**2-sp.Rational(3,2)*lam))
zero('    N equation: k-[3q-|dF|^2+N^2(mu/u^2-3lam/2)] - N^2[tr_D E/2 - 3E_N/2 + E_u] =',s(defect-N**2*(trE/2-sp.Rational(3,2)*EN+Eu)))
# ---- on-shell jet calculus in conformal coordinates of hhat ----
Lx,Ly,Fx,Fy,wx,wy,L_,F_,w_,k_,wxx,wxy,Lxx,Lxy,Lxxx,Lxxy=sp.symbols('Lx Ly Fx Fy wx wy L F w k wxx wxy Lxx Lxy Lxxx Lxxy')
e=sp.exp(2*w_); S_=sp.exp(-2*F_)*(mu*sp.exp(-6*L_)-lam*sp.exp(-4*L_))        # N = e^{-F-2L}
Fxx=6*Lx**2-k_*e-Fx**2+wx*Fx-wy*Fy; Fyy=6*Ly**2-k_*e-Fy**2-wx*Fx+wy*Fy; Fxy=6*Lx*Ly-Fx*Fy+wy*Fx+wx*Fy; Lyy=e*S_+Fx*Lx+Fy*Ly-Lxx; wyy=-k_*e-wxx
KX,KY=sp.symbols('KX KY')
def tot(z,v,extra={}):
    D={L_:Lx,F_:Fx,w_:wx,Lx:Lxx,Ly:Lxy,Fx:Fxx,Fy:Fxy,wx:wxx,wy:wxy} if v=='x' else {L_:Ly,F_:Fy,w_:wy,Lx:Lxy,Ly:Lyy,Fx:Fxy,Fy:Fyy,wx:wxy,wy:wyy}
    D={**D,**extra}; return sum(d(z,a)*b for a,b in D.items())
sol=sp.solve([sp.expand(tot(Fxx,'y',{k_:KY})-tot(Fxy,'x',{k_:KX})),sp.expand(tot(Fyy,'x',{k_:KX})-tot(Fxy,'y',{k_:KY}))],[KX,KY],dict=True)[0]
g=lambda a,b: (a[0]*b[0]+a[1]*b[1])/e; Q=g((Lx,Ly),(Lx,Ly)); FL=g((Fx,Fy),(Lx,Ly)); Qx,Qy=tot(Q,'x'),tot(Q,'y')
kx=6*(Q*Fx-2*FL*Lx+Qx/2-S_*Lx); ky=6*(Q*Fy-2*FL*Ly+Qy/2-S_*Ly)
zero('(2) dk from the integrability of (1) minus formula:',[s(sol[KX]-kx),s(sol[KY]-ky)])
Lxyy=tot(Lyy,'x',{Lxx:Lxxx,k_:kx}); ex={Lxx:Lxxx,Lxy:Lxxy,k_:kx}; ey={Lxx:Lxxy,Lxy:Lxyy,k_:ky}
zero('    dk closed:',sp.expand(sp.simplify(tot(kx,'y',ey)-tot(ky,'x',ex))))
lapk=(tot(kx,'x',ex)+tot(ky,'y',ey))/e
zero('    Lap k - drift:',s(sp.expand((lapk-(g((Qx,Qy),(kx,ky))/Q+2*FL*g((Lx,Ly),(kx,ky))/Q-g((Fx,Fy),(kx,ky))))*(Lx**2+Ly**2))))
z={Lx:0,Ly:0}; H=[[tot(kx,'x',ex),tot(kx,'y',ey)],[tot(ky,'x',ex),tot(ky,'y',ey)]]; det=Lxx*Lyy-Lxy**2
zero('(3) at dL=0: dk =',[sp.expand(c.subs(z)) for c in (kx,ky)]); zero('    at dL=0: Hess k + 6 det(Hess L) hhat =',[s((H[i][j]+6*det/e*dl(i,j)).subs(z)) for j in (0,1) for i in (0,1)])
print('ALL ZERO' if not BAD else 'NONZERO: %s'%BAD); sys.exit(bool(BAD))
