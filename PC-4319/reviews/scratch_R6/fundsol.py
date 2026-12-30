"""Line 156: G_ij = -delta_ij/(4 pi |y|) + (1/16 pi) d_i d_j |y| is a fundamental solution of P = Delta + grad div on R^3.  Exact check off 0 and flux check (coefficient of delta)."""
import sympy as sp
y=sp.symbols('y1:4',real=True); R=sp.sqrt(sum(t*t for t in y)); d=sp.eye(3)
G=sp.Matrix(3,3,lambda i,j: -d[i,j]/(4*sp.pi*R)+sp.diff(R,y[i],y[j])/(16*sp.pi))
P=lambda j:[sp.simplify(sum(sp.diff(G[i,j],y[k],2) for k in range(3))+sum(sp.diff(G[k,j],y[k],y[i]) for k in range(3))) for i in range(3)]
print('P G = 0 off the origin:',[P(j) for j in range(3)])
th,ph=sp.symbols('theta phi'); sub={y[0]:sp.sin(th)*sp.cos(ph),y[1]:sp.sin(th)*sp.sin(ph),y[2]:sp.cos(th)}
def flux(i,j):
    n=[t/R for t in y]; e=sum(n[k]*sp.diff(G[i,j],y[k]) for k in range(3))+n[i]*sum(sp.diff(G[k,j],y[k]) for k in range(3))
    e=sp.simplify(e.subs(sub)); return sp.integrate(sp.integrate(sp.expand(e*sp.sin(th)),(ph,0,2*sp.pi)),(th,0,sp.pi))
print('flux matrix (must be the identity):',sp.Matrix(3,3,lambda i,j: sp.simplify(flux(i,j))))
# Schwarzschild is Ricci-flat by the text's own Appendix B: u=1+1/(2|y|), P=1-1/(2|y|), one-centre identity
u,Pn=1+1/(2*R),1-1/(2*R); a=[sp.diff(sp.log(u),t) for t in y]; b=[sp.diff(sp.log(Pn),t) for t in y]; lap=lambda f: sum(sp.diff(f,t,2) for t in y)
E=sp.Matrix(3,3,lambda i,j: sp.simplify(-(sp.diff(u,y[i],y[j])/u+sp.diff(Pn,y[i],y[j])/Pn)+3*(a[i]*b[j]+a[j]*b[i])+d[i,j]*(lap(u)/u+lap(Pn)/Pn-2*sum(p*q for p,q in zip(a,b)))))
print('Ein_ij of g_S from the printed formula of Lemma 5.2(c) without the 3u^4 term:',E,'  Delta u =',sp.simplify(lap(u)))
