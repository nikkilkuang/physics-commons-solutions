"""Relation between Proposition 4.6 of solution.md and Theorem 8.1 / Proposition 9.1 of
Haefner-Hintz-Vasy (arXiv:1906.00860), sympy only.
(1) u=(r-m)cos(theta) is harmonic on Schwarzschild, for both signatures.
(2) h=delta^*du = Hess u is, for m=1 and after t=-i tau, half of T^(v)=2 Hess((r-1)cos(theta)) (v = unit vector on the axis).
(3) h satisfies the Bianchi gauge AND div h=0 (tr h=0), so both gauges have the same three elements.
(4) condition (4.4) 2A(2)=B(2) is the smoothness across the future horizon of the Lorentzian tensor.
(5) a static tensor has no component of h_{s0} and h_{v1}: their t-odd parts do not vanish."""
import sympy as sp
t,r,th,ph,m=sp.symbols('t r theta phi m',positive=True)
X=[t,r,th,ph]
f=1-2*m/r
def geo(g):
    gi=g.inv()
    G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
    return gi,[[[sp.simplify(G[a][b][c]) for c in range(4)] for b in range(4)] for a in range(4)]
def hess(u,G): return sp.Matrix(4,4,lambda i,j: sp.simplify(sp.diff(u,X[i],X[j])-sum(G[k][i][j]*sp.diff(u,X[k]) for k in range(4))))
def symgrad(w,G): return sp.Matrix(4,4,lambda i,j: sp.simplify((sp.diff(w[i],X[j])+sp.diff(w[j],X[i]))/2-sum(G[k][i][j]*w[k] for k in range(4))))
def div(k,gi,G):
    out=[]
    for j in range(4):
        s=0
        for a in range(4):
            for i in range(4):
                if gi[a,i]==0: continue
                s+=gi[a,i]*(sp.diff(k[i,j],X[a])-sum(G[l][a][i]*k[l,j]+G[l][a][j]*k[i,l] for l in range(4)))
        out.append(sp.simplify(s))
    return out
tr=lambda k,gi: sp.simplify(sum(gi[i,j]*k[i,j] for i in range(4) for j in range(4)))
gL=sp.diag(-f,1/f,r**2,r**2*sp.sin(th)**2); gE=sp.diag(f,1/f,r**2,r**2*sp.sin(th)**2)
u=(r-m)*sp.cos(th)
H={}
for name,g in (('Lorentzian',gL),('Euclidean',gE)):
    gi,G=geo(g); h=hess(u,G); H[name]=h
    print(name,': box u =',tr(h,gi),'; tr h =',tr(h,gi),'; div h =',div(h,gi,G))
# t=-i tau: h_tautau = -h_tt, spatial part equal
hE=H['Lorentzian'].copy(); hE[0,0]=-hE[0,0]
print('Wick rotation of the Lorentzian h minus the Euclidean Hess u:',sp.simplify(hE-H['Euclidean'])==sp.zeros(4))
T=2*hess((r-1)*sp.cos(th),geo(gE.subs(m,1))[1])
print('T^(v) - 2 h at m=1:',sp.simplify(T-2*H['Euclidean'].subs(m,1))==sp.zeros(4))
# (4)
A,B,Y=sp.symbols('A B Y'); dt0,dr=sp.symbols('dt0 dr')
F=sp.symbols('F',positive=True)   # F=f
q=sp.expand(-2*A*Y*F*(dt0-dr/F)**2+B*Y/F*dr**2)
print('Lorentzian tensor in regular coordinates, coefficient of dr^2:',sp.factor(q.coeff(dr,2)),'; dt0 dr:',sp.simplify(q.coeff(dr,1).coeff(dt0,1)),'; dt0^2:',q.coeff(dt0,2))
# (5) omega_s0 = r^{-1}(dt0-dr), t0=t+r_*, so dt0-dr = dt+(1/f-1)dr;  its t-odd part is r^{-1}dt
gi,G=geo(gL)
odd=symgrad([1/r,0,0,0],G)
print('t-odd part of h_s0: tr component',sp.simplify(odd[0,1]),'(nonzero)')
print('h_v1 = 4 m r^{-1}(dt0-dr) (x)_s V: t-odd part 4 m r^{-1} dt (x)_s V is nonzero for V nonzero')
