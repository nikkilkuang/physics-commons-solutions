"""Part D: the algebraically special frame of arXiv:2512.08917, |a| = M = 1.
D1 orthonormality; D2 the rotation form gamma(X) = g(nabla_X e1, e2) for X = e3, e4 (Koszul formula from brackets);
D3 (4.2): Phi^[-1] versus Tbar(alphabar), and the meaning of 'Tbar(r alphabar)'; D4 e3, e4 in the coordinates of the paper near H+
and near scri+; D5 trchi/2 - e4(r)/r."""
import sympy as sp
t,r,th,ph=sp.symbols('t r theta phi',real=True); X=[t,r,th,ph]
S,C=sp.sin(th),sp.cos(th); Dl=(r-1)**2; Sg=r**2+C**2
e={4:[(r**2+1)/Sg,Dl/Sg,0,1/Sg],3:[(r**2+1)/Dl,-1,0,1/Dl],1:[S*C/Sg,0,r/Sg,C/(Sg*S)],2:[r*S/Sg,0,-C/Sg,r/(Sg*S)]}
g=sp.zeros(4); g[0,0]=(-Dl+S**2)/Sg; g[0,3]=g[3,0]=(Dl*S**2-S**2*(r**2+1))/Sg; g[3,3]=(-Dl*S**4+S**2*(r**2+1)**2)/Sg; g[1,1]=Sg/Dl; g[2,2]=Sg
ip=lambda u,v:sp.simplify(sum(g[i,j]*u[i]*v[j] for i in range(4) for j in range(4)))
ok=True
def chk(n,x):
    global ok; v=sp.simplify(x)==0; ok&=v; print(('PASS ' if v else 'FAIL ')+n,flush=True)
chk('D1 g(e1,e1)=g(e2,e2)=1, g(e1,e2)=0, g(e3,e4)=-2, others 0',sum(sp.Abs(1)*q**2 for q in [ip(e[1],e[1])-1,ip(e[2],e[2])-1,ip(e[1],e[2]),ip(e[3],e[4])+2,ip(e[3],e[3]),ip(e[4],e[4]),ip(e[1],e[3]),ip(e[1],e[4]),ip(e[2],e[3]),ip(e[2],e[4])]))
br=lambda u,v:[sum(u[i]*sp.diff(v[k],X[i])-v[i]*sp.diff(u[k],X[i]) for i in range(4)) for k in range(4)]
# Koszul: 2 g(nabla_X Y, Z) = g([X,Y],Z) - g([Y,Z],X) + g([Z,X],Y) for constant inner products
gam=lambda x:sp.simplify((ip(br(x,e[1]),e[2])-ip(br(e[1],e[2]),x)+ip(br(e[2],x),e[1]))/2)
g3=gam(e[3]); g4=gam(e[4]); print('    gamma(e3) =',sp.factor(g3),'   gamma(e4) =',sp.factor(g4))
chk('D2 gamma(e3) + 2 cos/Sigma or 0-type closed form (value printed above) is smooth: Sigma*gamma(e3) polynomial',sp.simplify(sp.diff(Sg*g3,r)))
trchi=2*r*Dl/Sg**2; eps=2*Dl*C/Sg**2; omh=-2*((1-r)*C**2+r-r**2)/Sg**2
# horizontal one-form w with complex component w_mb = w(e1) - i w(e2); star acts by  (*w)_A = eps_A^B w_B, so (*w)_mb = (w2 + i w1) = i w_mb
F=sp.Function('F')(t,r,th,ph)           # F = alphabar(e1) - i alphabar(e2)
D4=lambda f:sum(e[4][i]*sp.diff(f,X[i]) for i in range(4))
D3=lambda f:sum(e[3][i]*sp.diff(f,X[i]) for i in range(4))
I=sp.I
# (nabla_4 w)(mb) = e4(w_mb) - w(nabla_4 mb), nabla_4 (e1 - i e2) = i gamma(e4)(e1 - i e2)
def Tbar(f): return Sg/2*(D4(f)-I*g4*f+trchi/2*f+eps/2*(I*f)*sig+omh*f)
kap=r-I*C
for sig in (1,-1):
    phi=Dl*(r**2+1)**sp.Rational(-1,2)*kap**2/(sp.sqrt(2)*Sg)*F
    Phi=(r**2+1)/Dl*Sg*D4(phi)
    rhs=kap**2*sp.sqrt(r**2+1)/(sp.sqrt(2)*Sg)*(Tbar(F)*2/1*sp.Rational(1,2)*c if False else 0)
    # solve Phi = c1 * [ Tbar(F) + c2 F ] for c1, c2
    a=sp.simplify(sp.expand(Phi).coeff(sp.Derivative(F,t))/sp.expand(Tbar(F)).coeff(sp.Derivative(F,t)))
    b=sp.simplify((Phi-a*Tbar(F)).subs({sp.Derivative(F,t):0,sp.Derivative(F,r):0,sp.Derivative(F,ph):0}).doit()/F/a)
    print('    star sign %+d: Phi^[-1] = [%s] * ( Tbar(alphabar) + [%s] alphabar )'%(sig,sp.factor(a),sp.factor(b)))
chk('D5 trchi/2 - e4(r)/r = -Delta cos^2/(r Sigma^2)',trchi/2-Dl/Sg/r+Dl*C**2/(r*Sg**2))
# D4: near H+: tstar = v - r, phistar = ingoing;  d_r|BL = d_r|reg + ((r^2+1)/Dl - 1) T + Z/Dl
T,Z,R=sp.symbols('T Z R')
dr_H=R+((r**2+1)/Dl-1)*T+Z/Dl; e4H=((r**2+1)*T+Dl*dr_H+Z)/Sg; e3H=(r**2+1)/Dl*T-dr_H+Z/Dl
chk('D4 H+: Sigma e4 = 4(T+Z/2) + (r-1)[2(r+1)-(r-1)] T + (r-1)^2 d_r',sp.expand(Sg*e4H)-sp.expand(4*(T+Z/2)+((r-1)*(2*(r+1)-(r-1)))*T+(r-1)**2*R))
chk('D4 H+: e3 = T - d_r',e3H-(T-R))
Fp=1+2/r+3/r**2; dr_I=R-Fp*T; e4I=((r**2+1)*T+Dl*dr_I+Z)/Sg; e3I=(r**2+1)/Dl*T-dr_I+Z/Dl
print('    scri+: Sigma e4 = [',sp.factor(sp.simplify(Sg*e4I.subs({R:0,Z:0,T:1}))),'] T + Delta d_r + Z;  e3 = [',sp.factor(sp.simplify(e3I.subs({R:0,Z:0,T:1}))),'] T - d_r + Z/Delta')
print('PART D','ALL PASS' if ok else 'FAILED')
