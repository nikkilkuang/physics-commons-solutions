# Re-test the two items where s1_modes.py printed False: substitute random numbers for all jets.
import random, sympy as sp
src=open('s1_modes.py').read().split("# ---- (4.7)")[0]
import io, contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(src)
def num(e):
    vals=[]
    for t_ in range(4):
        sub={s:sp.Rational(random.randint(-50,50),random.randint(1,30)) for s in e.free_symbols}
        sub[r]=sp.Rational(random.randint(21,90),10); sub[th]=sp.Rational(random.randint(2,29),10); sub[L]=sp.Rational(random.randint(1,300),7)
        vals.append(sp.N(e.subs(sub),30))
    return vals
print('trace Hess + L Y:',num(HessY[0,0]+HessY[1,1]/S**2+L*Y0))
for a in range(2): print('E_r,theta comp',a,num(E[1,2+a]-Ert*dYv[a]))
