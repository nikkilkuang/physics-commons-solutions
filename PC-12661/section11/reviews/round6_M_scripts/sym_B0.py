# (B0.1), (B0.2): derive G, Q, b from the general invariant tensor
import sympy as sp
t,s,d,ph=sp.symbols('t s d phi',positive=True)
y1,y2=sp.symbols('y1 y2',real=True)
a,b,c=sp.symbols('a b c')          # smooth functions of t^2 (values at the point)
y=sp.Matrix([y1,y2]); yp=sp.Matrix([-y2,y1])
h=a*sp.eye(2)+b*y*y.T+c*(y*yp.T+yp*y.T)
J=sp.Matrix([[sp.cos(ph),-t*sp.sin(ph)],[sp.sin(ph),t*sp.cos(ph)]])   # d(y1,y2)/d(t,phi)
hp=sp.simplify(J.T*h.subs({y1:t*sp.cos(ph),y2:t*sp.sin(ph)})*J)
print('h_tt,h_tphi,h_phiphi =',[sp.factor(hp[0,0]),sp.factor(hp[0,1]),sp.factor(hp[1,1])])
Q=sp.simplify(hp[0,0]-hp[0,1]**2/hp[1,1]); print('Q =',sp.expand(Q),'  minus claimed:',sp.simplify(Q-(a+b*t**2-c**2*t**4/a)))
# axis chart: general invariant metric in Cartesian normal coordinates (y1,y2,s), Gauss lemma: g(d_t,.)=dt
E,H1,H2,A,B,Cc=sp.symbols('E H1 H2 A B C')
# g = E ds^2 + 2 ds (H1 y.dy + H2 yp.dy) + A |dy|^2 + B (y.dy)^2 + 2 C (y.dy)(yp.dy)
g=sp.zeros(3,3)
gy=A*sp.eye(2)+B*y*y.T+Cc*(y*yp.T+yp*y.T)
for i in range(2):
    for j in range(2): g[i,j]=gy[i,j]
    g[i,2]=g[2,i]=(H1*y+H2*yp)[i]
g[2,2]=E
J3=sp.Matrix([[sp.cos(ph),-t*sp.sin(ph),0],[sp.sin(ph),t*sp.cos(ph),0],[0,0,1]])  # (t,phi,s)
gp=sp.simplify(J3.T*g.subs({y1:t*sp.cos(ph),y2:t*sp.sin(ph)})*J3)
print('axis chart components (t,phi,s):'); sp.pprint(gp)
# Gauss lemma: g_tt=1, g_tphi=0, g_ts=0 => A+B t^2=1, C=0, H1=0
gg=gp.subs({Cc:0,H1:0,B:(1-A)/t**2}); gg=sp.simplify(gg); sp.pprint(gg)
# gamma_ss=E, gamma_sphi=H2, gamma_phiphi=A
Gs=sp.simplify(gg[2,2]-gg[1,2]**2/gg[1,1]); print('G =',Gs,' claimed gamma_ss - t^2 gamma_sphi^2/gamma_phiphi: diff',sp.simplify(Gs-(E-t**2*H2**2/A)),'  b^2 =',gg[1,1])
# orbit metric by projection: q(X,Y)=g(X,Y)-g(X,eta)g(Y,eta)/|eta|^2, eta=d_phi
et=sp.Matrix([0,1,0]); fl=gg*et; q=sp.simplify(gg-fl*fl.T/(et.T*gg*et)[0]); print('q ='); sp.pprint(q)
