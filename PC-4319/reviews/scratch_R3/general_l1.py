# CAS: l=1 even mode operators on a general static spherical background n dtau^2 + h drho^2 + p Omega
# k = k0 Y dtau^2 + k1 Y drho^2 + k2 (drho dY + dY drho) + k3 Y Omega.   Output python functions for D(Ein+3) and L=D(Ein+3)-1/2 Lie_{div k}
import sympy as sp, pickle, time
from lin import lin_einstein
t0=time.time()
ta,x,th,ph=sp.symbols('tau rho theta phi',positive=True)
n,h,p=[sp.Function(q)(x) for q in 'nhp']
ks=[sp.Function('k%d'%i)(x) for i in range(4)]
Y=sp.cos(th); Yt=-sp.sin(th); s=sp.sin(th)
X=[ta,x,th,ph]
g=sp.diag(n,h,p,p*s**2)
def T(k0,k1,k2,k3):
    k=sp.zeros(4,4); k[0,0]=k0*Y;k[1,1]=k1*Y;k[1,2]=k[2,1]=k2*Yt;k[2,2]=k3*Y;k[3,3]=k3*Y*s**2; return k
k=T(*ks)
_,_,_,_,dE=lin_einstein(g,k,X)
S=dE+3*k
gi=g.inv()
Gam=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[m])+sp.diff(g[l,m],X[j])-sp.diff(g[j,m],X[l])) for l in range(4))/2 for m in range(4)] for j in range(4)] for i in range(4)]
def cov(i,j,m): return sp.diff(k[i,j],X[m])-sum(Gam[l][i][m]*k[l,j]+Gam[l][j][m]*k[i,l] for l in range(4))
div=[sp.simplify(sum(gi[i,i]*cov(i,j,i) for i in range(4))) for j in range(4)]
a=sp.simplify(div[1]/Y); b=sp.simplify(div[2]/Yt)
print('div free of theta:',a.has(th),b.has(th),div[0],div[3])
def Lie(a,b):
    xi=[0,a*Y,b*Yt,0]
    L=sp.zeros(4,4)
    for i in range(4):
        for j in range(4): L[i,j]=sp.diff(xi[j],X[i])+sp.diff(xi[i],X[j])-2*sum(Gam[l][i][j]*xi[l] for l in range(4))
    return L
def comps(S):
    e0=sp.simplify(S[0,0]/Y); e1=sp.simplify(S[1,1]/Y); e2=sp.simplify(S[1,2]/Yt); e3=sp.simplify(S[2,2]/Y)
    assert not any(e.has(th) for e in (e0,e1,e2,e3)),[e.has(th) for e in (e0,e1,e2,e3)]
    return [e0,e1,e2,e3]
eD=comps(S)
al,be=sp.Function('al')(x),sp.Function('be')(x)
eLie=comps(Lie(al,be))
eG=[sp.expand((eD[i]-eLie[i].subs(al,a).subs(be,b).doit()/2)) for i in range(4)]
eD=[sp.expand(e) for e in eD]
# coefficient tables
names=[n,h,p]
syms={}
def tosym(e):
    for o in (3,2,1):
        for q,nm in zip(names,'nhp'): e=e.subs(sp.diff(q,x,o),sp.Symbol('%s%d'%(nm,o)))
    for q,nm in zip(names,'nhp'): e=e.subs(q,sp.Symbol(nm+'0'))
    return e
def table(eqs):
    tab=[]
    for e in eqs:
        row=[]
        for u in ks:
            c2=e.coeff(sp.diff(u,x,2)); c1=e.coeff(sp.diff(u,x)); c0=e.subs(sp.diff(u,x,2),0).subs(sp.diff(u,x),0).coeff(u)
            row.append([sp.together(tosym(c)) for c in (c0,c1,c2)])
        tab.append(row)
    return tab
liet=[]
for e in eLie:
    e=sp.expand(e); row=[]
    for u in (al,be): row.append([sp.together(tosym(e.subs(sp.diff(u,x),0).coeff(u))),sp.together(tosym(e.coeff(sp.diff(u,x))))])
    liet.append(row)
pickle.dump((table(eD),table(eG),liet),open('general_l1.pkl','wb'))
print('time',time.time()-t0)
