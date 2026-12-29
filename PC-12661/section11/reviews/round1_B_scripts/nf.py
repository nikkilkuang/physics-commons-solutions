# B0: normal forms.  (1) converse direction: g = dd^2+Q dt^2+t^2 bt^2 dphi^2 is smooth at t=0 iff Q(0,d)=bt(0,d)^2
import sympy as sp
y1,y2,d=sp.symbols('y1 y2 d',real=True); t=sp.sqrt(y1**2+y2**2)
q0,q1,b0,b1=sp.symbols('q0 q1 b0 b1',positive=True)
Q=q0+q1*t**2; B=b0+b1*t**2     # Q=Q(t^2,d), beta=beta(t^2,d) at fixed d
# metric components in cartesian y: Q dt^2 + t^2 B^2 dphi^2
dt=[y1/t,y2/t]; dp=[-y2/t**2,y1/t**2]
h11=sp.simplify(Q*dt[0]**2+t**2*B**2*dp[0]**2)
r,a=sp.symbols('r a',positive=True)
lim=sp.simplify(sp.limit(h11.subs({y1:r*sp.cos(a),y2:r*sp.sin(a)}),r,0))
print('h_11 at t->0 along direction a:',sp.simplify(lim),' -> direction independent iff q0=b0^2')
# (2) the true normal form satisfies the relation: Q=a+b t^2-c^2 t^4/a, beta^2=a
A,Bb,C,T=sp.symbols('A B C T',positive=True)
print('Q(0)-beta(0)^2 =',sp.simplify((A+Bb*T-C**2*T**2/A).subs(T,0)-A))
