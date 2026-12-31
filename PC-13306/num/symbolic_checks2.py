"""Quadratic invariants of the linearised strip flow dW/dtau = -i xi A W, A = [[t1 p, -t2 q],[t1 q, -t2 p + (t1+t2) a]] (Section 5 of solution.md).
W* H W with real symmetric H is conserved iff H A is symmetric (A real)."""
import sympy as sp
t1,t2,p,q,a=sp.symbols('t1 t2 p q a',real=True)
A=sp.Matrix([[t1*p,-t2*q],[t1*q,-t2*p+(t1+t2)*a]]); asym=lambda H:sp.simplify((H*A)[0,1]-(H*A)[1,0])
H1=sp.diag(t1,-t2); print("(E) t1|W1|^2 - t2|W2|^2 conserved for all t1,t2:", asym(H1)==0)
c=2*t1*t2*q/((t1+t2)*(p-a)); H2=sp.Matrix([[t1,-c],[-c,t2]]); print("(F) t1|W1|^2 + t2|W2|^2 - 2c Re(W1 conj W2), c = 2 t1 t2 q/((t1+t2)(p-a)), conserved:", asym(H2)==0)
s2=t1*t2*q**2-(t1+t2)**2*(p-a)**2/4
print("(G) det H2 = -4 t1 t2 s^2/((t1+t2)^2 (p-a)^2), so for t1,t2>0 the form is positive definite iff s^2<0:", sp.simplify(H2.det()+4*t1*t2*s2/((t1+t2)**2*(p-a)**2))==0)
P=sp.Matrix([[t1,-t2],[t1,-t2]])/(t1-t2); print("(H) limit matrix/(t1-t2) is a projection of rank one:", sp.simplify(P*P-P)==sp.zeros(2) and P.det().simplify()==0)
n2=sp.simplify((P.T*P).trace()); print("    its squared norm:", sp.factor(n2), "; norm^2 - 1 = ((t1+t2)/(t1-t2))^2:", sp.simplify(n2-1-((t1+t2)/(t1-t2))**2)==0)
print("    so max_phase ||(I-P)+e^{i f}P|| = ||P||+sqrt(||P||^2-1) = (sqrt(2(t1^2+t2^2))+|t1+t2|)/|t1-t2| (norm of I-2P)")
import numpy as np
for th in ((1,2),(1,3),(1,1.1)):
    Pn=np.array(P.subs({t1:th[0],t2:th[1]}),float); f=np.linspace(0,2*np.pi,2001); m=max(np.linalg.norm(np.eye(2)-Pn+np.exp(1j*x)*Pn,2) for x in f)
    print(f"    th={th}: max over phase {m:.4f}, formula {(np.sqrt(2*(th[0]**2+th[1]**2))+abs(th[0]+th[1]))/abs(th[0]-th[1]):.4f}")
