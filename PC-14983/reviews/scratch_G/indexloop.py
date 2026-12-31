# index formula 1+1/2 sum(h_v-1) at degenerate vertices allowed by 1.5: loops through a cusp, a saddle-node, a triple nilpotent/semi-hyperbolic saddle
import numpy as np
def total_index(F,curve):
    p=np.array([F(x,y) for x,y in curve]); a=np.unwrap(np.arctan2(p[:,1],p[:,0])); return (a[-1]-a[0])/(2*np.pi)
# 1) cusp loop: H=y^2/2+x^3/3+x^4/4, level 0, vertex 0 (m=2, nilpotent), centre x=-1 inside.  h=1 -> index 1
F=lambda x,y:(y,-(x**2+x**3))
xs=np.linspace(-4/3+1e-9,-1e-3,20000); up=np.sqrt(np.maximum(0,-2*(xs**3/3+xs**4/4)))*0.98
xs2=xs
c=[(x,y) for x,y in zip(xs2,up)]+[(x,-y) for x,y in zip(xs2[::-1],up[::-1])]; c.append(c[0])
print('cusp loop            : index inside =',round(abs(total_index(F,c)),4),'(formula with h=1: 1)')
# 2) triple nilpotent saddle, xdot=y, ydot=x^3-x^5 : H=y^2/2-x^4/4+x^6/6 ; loops around x=+-1 ; vertex 0 with m=3,a>0
F=lambda x,y:(y,x**3-x**5)
b=np.sqrt(1.5); xs=np.linspace(1e-3,b-1e-9,20000); up=np.sqrt(np.maximum(0,2*(xs**4/4-xs**6/6)))*0.98
c=[(x,y) for x,y in zip(xs,up)]+[(x,-y) for x,y in zip(xs[::-1],up[::-1])]; c.append(c[0])
print('triple saddle loop   : index inside =',round(abs(total_index(F,c)),4),'(formula with h=1: 1)')
# 3) saddle-node on the circle r=1: rdot=r(1-r^2)... thdot=1-cos(th) ; vertex (1,0), semi-hyperbolic m=2 ; interior corner: parabolic part + 1 hyperbolic? -> index 1
def F(x,y):
    r=np.hypot(x,y); th=np.arctan2(y,x); rd=r*(1-r); td=1-np.cos(th)+0.0
    return (rd*x/r-y*td, rd*y/r+x*td)
th=np.linspace(0,2*np.pi,20001)
print('saddle-node on circle: index inside =',round(abs(total_index(F,[(0.98*np.cos(t),0.98*np.sin(t)) for t in th])),4),'(h must be 1)')
# 4) big homoclinic loop with the other two separatrices inside: h=3 -> index 2.  H=y^2/2 - x^2/2 + x^4/4 perturbed not needed: use outer loop of a "h=3" vertex:
#    lemniscate-type field: Hamiltonian H=(x^2+y^2)^2-2*(x^2-y^2) has inner loops h=1 ; inversion z->1/z gives a hyperbola; test instead with limacon loop
