#!/usr/bin/env python3
"""Outgoing null expansion of a section S={v=v0, z=zeta(x)} for the metric (6.1), and of S={v=v0, s=rho(theta)} in polar form.
(a) l=d_v+alpha d_z+lam d_x,  lam=U+E zeta', alpha=-F/2+E zeta'^2/2, E=exp(chi-2B):  l null, normal to S,
    theta_+ = (d/dx+tau) lam - 2 alpha/zeta   (d/dx along S).
(b) g=f(-dv^2+2dv ds+J1^2 dth^2+J2^2 dph^2), S={s=rho(th)}: with mu=J1 J2:
    theta_+ = (1+rho'^2/J1^2)/2 * d_s log(mu) - Lap_{h_S} rho + l(log f),   theta_- = -d_s log(mu f)."""
import sympy as sp
def chris(g,X):
    gi=g.inv(); n=4
    return [[[sum(gi[a,e]*(sp.diff(g[e,b],X[c])+sp.diff(g[e,c],X[b])-sp.diff(g[b,c],X[e])) for e in range(n))/2 for c in range(n)] for b in range(n)] for a in range(n)]
def theta(g,X,e1,e2,l,par,emb):
    """h^{ij} g(nabla_{e_i} l,e_j); e1 depends on par (coordinate X[par] parametrizes), emb = substitution for the surface"""
    G=chris(g,X); on=lambda q: q.subs(emb).doit()
    gg=g.applyfunc(on); E=[e1,e2]; h=sp.Matrix(2,2,lambda i,j:sum(E[i][a]*gg[a,b]*E[j][b] for a in range(4) for b in range(4)))
    hi=h.inv(); res=0
    for i in range(2):
        for j in range(2):
            if hi[i,j]==0: continue
            nab=[ (sp.diff(l[a],X[par]) if i==0 else 0)+sum(on(G[a][b][c])*E[i][b]*l[c] for b in range(4) for c in range(4)) for a in range(4)]
            res+=hi[i,j]*sum(gg[a,b]*nab[a]*E[j][b] for a in range(4) for b in range(4))
    return res, [sp.simplify(sum(gg[a,b]*l[a]*w[b] for a in range(4) for b in range(4))) for w in (l,e1,e2)]
v,z,x,y=sp.symbols('v z x y',positive=True); X=[v,z,x,y]
chi,F,U,B=[sp.Function(n)(v,z,x) for n in ('chi','F','U','B')]; c=sp.Function('c',positive=True)(x); ze=sp.Function('zeta',positive=True)(x)
gh=sp.zeros(4); gh[0,0]=-sp.exp(chi)*F+sp.exp(2*B)*U**2; gh[0,1]=gh[1,0]=-sp.exp(chi); gh[0,2]=gh[2,0]=-sp.exp(2*B)*U; gh[2,2]=sp.exp(2*B); gh[3,3]=sp.exp(-2*B)*c**2
on=lambda q: q.subs(z,ze).doit(); d=sp.diff
E=on(sp.exp(chi-2*B)); lam=on(U)+E*d(ze,x); al=-on(F)/2+E*d(ze,x)**2/2
th,orth=theta(gh/z**2,X,[0,d(ze,x),1,0],[0,0,0,1],[1,al,lam,0],2,{z:ze})
form=d(lam,x)+d(c,x)/c*lam-2*al/ze
print('(a) l null and normal:',orth,'  theta_+ - formula =',sp.simplify(sp.expand(sp.simplify(th-form))))
s,t,p=sp.symbols('s theta phi',positive=True); X=[v,s,t,p]; fn=lambda n:sp.Function(n)(t)
f=fn('f0')+s*fn('f1'); J1=fn('A0')+s*fn('A1'); J2=fn('B0')+s*fn('B1')   # generic first jets (the identity only involves first derivatives of f,J1,J2)
r=sp.Function('rho',positive=True)(t)
g=f*sp.Matrix([[-1,1,0,0],[1,0,0,0],[0,0,J1**2,0],[0,0,0,J2**2]]); on=lambda q:q.subs(s,r).doit()
j1,j2=on(J1),on(J2); al=(1-d(r,t)**2/j1**2)/2; la=-d(r,t)/j1**2
th,orth=theta(g,X,[0,d(r,t),1,0],[0,0,0,1],[1,al,la,0],2,{s:r})
mu=J1*J2; lap=d(j2/j1*d(r,t),t)/(j1*j2)
form=(1+d(r,t)**2/j1**2)/2*on(d(sp.log(mu),s))-lap+al*on(d(sp.log(f),s))+la*on(d(sp.log(f),t))
print('(b) l null and normal:',orth,'  theta_+ - formula =',sp.simplify(th-form))
thm,_=theta(g,X,[0,d(r,t),1,0],[0,0,0,1],[0,-1,0,0],2,{s:r}); print('    theta_- (k=-d_s) + d_s log(mu f) =',sp.simplify(thm+on(d(sp.log(mu*f),s))))
