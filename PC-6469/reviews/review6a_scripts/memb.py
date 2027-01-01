import sympy as sp, numpy as np
from scipy.optimize import brentq, minimize_scalar
a,b,r=sp.symbols('a b r',positive=True)
Xa=1-a**2;Xb=1-b**2;m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2)
E=sp.pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2)
J1=sp.pi*a*m/(2*Xa**2*Xb);J2=sp.pi*b*m/(2*Xa*Xb**2)
S=sp.pi**2*(r**2+a**2)*(r**2+b**2)/(2*r*Xa*Xb)
kap=r*(1+r**2)*(1/(r**2+a**2)+1/(r**2+b**2))-1/r
O1=a*(1+r**2)/(r**2+a**2);O2=b*(1+r**2)/(r**2+b**2)
e=sp.simplify(O1-1)
lim=lambda x: sp.simplify(sp.limit(sp.simplify(x),a,1))
f=lim(e**2*J1);Se=lim(e*S);Je=lim(e*J2);D=lim(e*(E-J1))
print('f',sp.factor(f));print('Se',sp.factor(Se));print('Je',sp.factor(Je));print('D',sp.factor(D))
print('ratio',sp.factor(sp.simplify(Se*D/(sp.pi*(D**2-Je**2)))))
k=sp.simplify(kap.subs(a,1))
print('D relation',sp.simplify(D-(2*f+k*Se/(2*sp.pi)+O2*Je)))
beta=sp.simplify(Je/D);print('beta',beta)
cond=sp.factor(sp.simplify(f/((1-beta**2)**3*D**2/(sp.pi*(1+beta**2)))))
print('J1/threshold for membranes =',cond)
print('identity (6.4):',sp.simplify((1+r**2)/(2*r)-O2-(1+r**2)*(r-b)**2/(2*r*(r**2+b**2))))
kn=lambda rr,bb: rr+rr*(1+rr**2)/(rr**2+bb**2)-1/rr
def bof(rr,W):  # b<1 with Omega2=W, and b>r^2
    A=W;B=-(1+rr**2);C=W*rr**2
    disc=B*B-4*A*C
    if disc<0: return []
    return [x for x in ((-B-np.sqrt(disc))/(2*A),(-B+np.sqrt(disc))/(2*A)) if 0<=x<1]
rat=lambda rr:2*rr/(1+rr**2)
for W in (1.05,1.1,1.15,1.155,1.165,1.17,1.2,1.25,1.3):
    rs=np.linspace(1e-4,0.9999,400001)
    best=[]
    for s in (0,1):
        disc=(1+rs**2)**2-4*W*W*rs**2
        ok=disc>=0
        bb=np.where(ok,((1+rs**2)+(1 if s else -1)*np.sqrt(np.where(ok,disc,0)))/(2*W),np.nan)
        ok&=(bb<1)
        kk=np.where(ok,kn(rs,np.where(ok,bb,0.5)),-9)
        i=np.argmax(kk);best.append((kk[i],rs[i],bb[i]))
        pos=ok&(kk>=0)
        if pos.any(): print('  W',W,'root',s,'r range with kappa>=0',rs[pos].min(),rs[pos].max(),'ratio max',rat(rs[pos]).max(), 'kappa at ends',kk[pos][0],kk[pos][-1])
    print(W,'kappa_max per root',best,'1/W',1/W, 'ratio at kmax',[rat(x[1]) for x in best],'ratio at kappa=0', rat(np.sqrt(1-W*W/2)))
