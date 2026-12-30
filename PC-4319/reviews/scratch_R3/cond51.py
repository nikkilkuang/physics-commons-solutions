# second smallness condition 4 r1 <= beta D  <=> D <= sigma beta^2/16. Then R+2 beta D <= (2+2beta) sigma beta^2/16. All admissible families:
# regular n-gons, tetra, octa, cube, icosa, dodeca, cuboctahedron, icosidodecahedron (orbits of rotation axes of finite subgroups of O(3))
import numpy as np
def ngon(n): 
    k=np.arange(1,n); return (1/(4*np.sin(np.pi*k/n))).sum(), 2*np.sin(np.pi/n)/8
mx=0
for n in list(range(3,2000))+[10**4,10**5,10**6]:
    s,b=ngon(n); mx=max(mx,(2+2*b)*s*b*b/16)
print('n-gons, n=3..10^6: max of R+2 beta D =',mx)
# balls: B(x) of radius c0 w and also 2B(x), c0=1/16 : inclusions used in Step 1 of Prop 6.1 (mu=m(1+O(D^2)), coordinate length <= (1+O(D^2)) metric length)
m=1.0;mu=1.0
for fac in (1,2):
    print('factor',fac,': rho=6mu -> min rho',6*mu-fac*(m+6*mu)/16*1.01,'>=4 ; rho=8mu -> max rho',8*mu+fac*(m+8*mu)/16*1.01,'<=16')
