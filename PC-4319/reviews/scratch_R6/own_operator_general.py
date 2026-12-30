"""Reviewer R6: L of (3.2) for k of type l=1 even on a GENERAL static spherical metric  g = a(r) dtau^2 + dr^2/F(r) + r^2 dOmega  (E need not vanish).
k_tt = 2A a Y, k_rr = B Y/F, k_r. = I dY, k_S2 = r^2 J Y Omega, B = 2A + F C.   Output: coefficient functions of (r,a0,a1,a2,F0,F1,F2)."""
import sympy as sp, pickle, os
r, th = sp.symbols('r theta', positive=True); t, ph = sp.symbols('tau varphi'); X=[t,r,th,ph]
a, F = sp.Function('a')(r), sp.Function('F')(r); Y=sp.cos(th)
A,C,I,J=[sp.Function(n)(r) for n in 'ACIJ']; B=2*A+F*C
g=sp.diag(a,1/F,r**2,r**2*sp.sin(th)**2); gi=sp.diag(1/a,F,1/r**2,1/(r**2*sp.sin(th)**2))
k=sp.zeros(4); k[0,0]=2*A*a*Y; k[1,1]=B*Y/F; k[1,2]=k[2,1]=I*sp.diff(Y,th); k[2,2]=r**2*J*Y; k[3,3]=r**2*J*Y*sp.sin(th)**2
d=lambda e,i: sp.diff(e,X[i])
G0=[[[sp.simplify(sum(gi[p,e]*(d(g[e,b],c)+d(g[e,c],b)-d(g[b,c],e)) for e in range(4))/2) for c in range(4)] for b in range(4)] for p in range(4)]
kup=gi*k
G1=[[[sp.expand(sum(gi[p,e]*(d(k[e,b],c)+d(k[e,c],b)-d(k[b,c],e)) for e in range(4))/2-sum(kup[p,e]*G0[e][b][c] for e in range(4))) for c in range(4)] for b in range(4)] for p in range(4)]
ric0=lambda b,c: sp.simplify(sum(d(G0[p][b][c],p)-d(G0[p][p][b],c) for p in range(4))+sum(G0[p][p][e]*G0[e][b][c]-G0[p][c][e]*G0[e][p][b] for p in range(4) for e in range(4)))
ric1=lambda b,c: sp.expand(sum(d(G1[p][b][c],p)-d(G1[p][p][b],c) for p in range(4))+sum(G1[p][p][e]*G0[e][b][c]+G0[p][p][e]*G1[e][b][c]-G1[p][c][e]*G0[e][p][b]-G0[p][c][e]*G1[e][p][b] for p in range(4) for e in range(4)))
R0=sp.Matrix(4,4,lambda b,c: ric0(b,c)); R1=sp.Matrix(4,4,lambda b,c: ric1(b,c))
R=sum(gi[i,i]*R0[i,i] for i in range(4))
DR=sum(gi[i,i]*R1[i,i] for i in range(4))-sum(gi[i,i]*gi[j,j]*k[i,j]*R0[i,j] for i in range(4) for j in range(4))
DEin=R1-DR*g/2-R*k/2
div=[sp.expand(sum(gi[i,i]*(d(k[i,j],i)-sum(G0[e][i][i]*k[e,j]+G0[e][i][j]*k[i,e] for e in range(4))) for i in range(4))) for j in range(4)]
Lie=sp.Matrix(4,4,lambda i,j: d(div[j],i)+d(div[i],j)-2*sum(G0[e][i][j]*div[e] for e in range(4)))
L=DEin+3*k-Lie/2
syms=sp.symbols('a0 a1 a2 F0 F1 F2')
def sub(e):
    e=e.subs({sp.diff(a,r,2):syms[2],sp.diff(F,r,2):syms[5]}); e=e.subs({sp.diff(a,r):syms[1],sp.diff(F,r):syms[4]}); return e.subs({a:syms[0],F:syms[3]})
comp=[L[0,0]/(a*Y),L[1,1]*F/Y,L[1,2]/sp.diff(Y,th),L[2,2]/(r**2*Y)]
co=[]
for e in comp:
    e=sp.expand(sp.expand_trig(sp.expand(e))); row=[]
    for u in (A,C,I,J):
        cs=[]
        for q in (2,1,0):
            tgt=sp.diff(u,r,q) if q else u
            z=e
            # linear operator: put all functions except u to zero by differentiation with respect to the symbol
            for v in (A,C,I,J):
                if v!=u: z=z.subs(v,0).doit()
            z=z.doit()
            s2,s1,s0=sp.symbols('s2 s1 s0'); z=z.subs(sp.diff(u,r,2),s2).subs(sp.diff(u,r),s1).subs(u,s0)
            c=sp.diff(z,{2:s2,1:s1,0:s0}[q]); c=sp.simplify(sub(sp.simplify(c))); cs.append(c)
        cs=cs[::-1]; assert not any(c.has(th) for c in cs),(u,cs); row.append(cs)
    co.append(row)
pickle.dump([[[sp.srepr(z) for z in c] for c in row] for row in co],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_operator_general.pkl'),'wb'))
E=[sp.simplify(sub(sp.simplify(z))) for z in ((R0[0,0]-R*g[0,0]/2+3*g[0,0])/a,(R0[1,1]-R*g[1,1]/2+3*g[1,1])*F,(R0[2,2]-R*g[2,2]/2+3*g[2,2])/r**2)]
pickle.dump([sp.srepr(z) for z in E],open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_E_general.pkl'),'wb'))
print('E_tt/a, E_rr*F, E_S2/r^2 =',E)
# test against the exact SdS operator
own=[[[sp.sympify(z) for z in c] for c in row] for row in pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'own_operator.pkl'),'rb'))]
m=sp.symbols('m',positive=True); f=1-2*m/r-r**2; val=[f,sp.diff(f,r),sp.diff(f,r,2)]*2
print('difference to SdS operator (all 0):',{sp.simplify(co[i][j][q].subs(dict(zip(syms,val)))-own[i][j][q]) for i in range(4) for j in range(4) for q in range(3)})
print('E on SdS:',[sp.simplify(z.subs(dict(zip(syms,val)))) for z in E])
