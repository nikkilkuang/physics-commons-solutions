# independent test of (B0.1),(B0.2): orbit metric from a rotation invariant metric; parity; Q=beta~^2 at t=0
import sympy as sp
x,y,d,t,ph=sp.symbols('x y d t phi',real=True)
s=x**2+y**2
# generic smooth invariant coefficients, functions of s=t^2 and d
a=1+sp.Rational(3,10)*s+sp.Rational(2,10)*d+sp.Rational(1,10)*s*d
bb=sp.Rational(4,10)-sp.Rational(3,10)*s+d*sp.Rational(1,5)
c=sp.Rational(5,10)+s*sp.Rational(1,7)-d*sp.Rational(1,9)
Y=sp.Matrix([x,y]); Yp=sp.Matrix([-y,x])
h=a*sp.eye(2)+bb*Y*Y.T+c*(Y*Yp.T+Yp*Y.T)
# invariance under rotation
R=sp.Matrix([[sp.cos(ph),-sp.sin(ph)],[sp.sin(ph),sp.cos(ph)]])
hr=(R.T*h.subs({x:R[0,0]*x+R[0,1]*y,y:R[1,0]*x+R[1,1]*y},simultaneous=True)*R)
print('invariant:',sp.simplify(hr-h)==sp.zeros(2))
et=Yp; er=Y/t
sub={x:t*sp.cos(ph),y:t*sp.sin(ph)}
htt=sp.simplify((er.T*h*er)[0].subs(sub)); htp=sp.simplify((er.T*h*et)[0].subs(sub)); hpp=sp.simplify((et.T*h*et)[0].subs(sub))
A=a.subs(sub).simplify();B=bb.subs(sub).simplify();Cc=c.subs(sub).simplify()
print('h_tt-(a+b t^2)=',sp.simplify(htt-(A+B*t**2)),' h_tphi-c t^3=',sp.simplify(htp-Cc*t**3),' h_phiphi-a t^2=',sp.simplify(hpp-A*t**2))
Q=sp.simplify(htt-htp**2/hpp)
print('Q-(a+b t^2-c^2 t^4/a)=',sp.simplify(Q-(A+B*t**2-Cc**2*t**4/A)),' Q even in t:',sp.simplify(Q-Q.subs(t,-t))==0,' Q(0)-beta~(0)^2=',sp.simplify(Q.subs(t,0)-A.subs(t,0)))
# parity of qbar=q+N^2 df^2 for f smooth function of (t^2,d), f=T at d=0
F=sp.Function('F'); f=2-d*(1+sp.Rational(1,3)*t**2+sp.Rational(1,4)*d+sp.Rational(1,5)*t**2*d)
N=sp.symbols('N',positive=True)
ft,fd=sp.diff(f,t),sp.diff(f,d)
q_tt=Q+N**2*ft**2; q_td=N**2*ft*fd; q_dd=1+N**2*fd**2
print('qbar_tt even:',sp.simplify(q_tt-q_tt.subs(t,-t))==0,' qbar_td odd:',sp.simplify(q_td+q_td.subs(t,-t))==0,' qbar_td(d=0)=',sp.simplify(q_td.subs(d,0)),' qbar_td(t=0)=',sp.simplify(q_td.subs(t,0)))
