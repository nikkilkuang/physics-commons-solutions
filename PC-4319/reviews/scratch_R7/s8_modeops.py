# Derive the full ODE systems of L_S k = DEin(k)-1/2 Lie_{div k} g_S  for (A,B,I,J,G) and (P,Q), symbolic L. Save as picklable strings.
import sympy as sp, io, contextlib, pickle
src=open('s1_modes.py').read().split("# ---- (4.5)")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
def LS_op(k):
    T={(i,j):k[i,j] for i in range(4) for j in range(4)}; d1=cov(T,2)
    w=[sp.expand(sum(gi[a,a]*d1[(a,b,a)] for a in range(4))) for b in range(4)]
    R=alt_dric(k); DR=sum(gi[i,i]*R[i,i] for i in range(4))
    return R-DR*g/2-Lie(w)/2
def coef(e,s): return sp.simplify(sp.diff(sp.expand(e),s))
# even
k=build(A=F('A',0),B=F('B',0),I=F('I',0),J=F('J',0),G=F('G',0)); E=LS_op(k)
ev={}
ev['A']=coef(E[0,0],Y(0,0))/(2*f); ev['B']=coef(E[1,1],Y(0,0))*f; ev['I']=coef(E[1,3],Y(0,1))
ev['G']=coef(E[2,3],Y(1,1))/r**2; ev['J']=coef(E[3,3],Y(0,0))/(r**2*S**2)
rec=build(A=ev['A'],B=ev['B'],I=ev['I'],J=ev['J'],G=ev['G'])
import random
def num0(e):
    sub={s:sp.Rational(random.randint(-50,50),random.randint(1,30)) for s in e.free_symbols}; sub[r]=sp.Rational(47,10); sub[th]=sp.Rational(11,10); sub[L]=sp.Rational(29,3); return abs(sp.N(e.subs(sub),25))
print('even reconstruction error:',max(num0(sp.sympify(E[i,j]-rec[i,j])) for i in range(4) for j in range(i,4)))
k=build(P=F('P',0),Q=F('Q',0)); E=LS_op(k)
od={}; od['P']=coef(E[1,3],Y(1,0))/S
c0=coef(LieS[0,1],Y(0,2)); od['Q']=sp.simplify(coef(E[2,3],Y(0,2))/r**2/c0)
rec=build(P=od['P'],Q=od['Q'])
print('odd reconstruction error:',max(num0(sp.sympify(E[i,j]-rec[i,j])) for i in range(4) for j in range(i,4)))
def mats(d,names):
    M=[]
    for n_ in names:
        row=[]
        for m_ in names: row.append([str(sp.simplify(sp.diff(sp.expand(d[n_]),F(m_,q)))) for q in range(3)])
        M.append(row)
    return M
pickle.dump({'even':mats(ev,['A','B','I','J','G']),'odd':mats(od,['P','Q'])},open('modeops.pkl','wb'))
for n_ in ev: print(n_,sp.simplify(ev[n_]))
for n_ in od: print(n_,sp.simplify(od[n_]))
