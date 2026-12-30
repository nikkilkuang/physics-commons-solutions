# Two facts used for the leading-order lapse in max_set.py:
# (1) W = (1/sigma) sum 1/|y-p_b| + |y|^2/2 has Laplacian 3 away from P;
# (2) the lapse of the outer metric is N = 1 - D^2 W + O(D^4) for x = D y, D^3 = sigma m, mass parameter m.
import sympy as sp
x,y,z,a,b,c,s=sp.symbols('x y z a b c s',positive=True)
u=1/sp.sqrt((x-a)**2+(y-b)**2+(z-c)**2)/s+(x**2+y**2+z**2)/2
print('Laplacian of W =',sp.simplify(sum(sp.diff(u,t,2) for t in (x,y,z))))
# lapse of the outer metric to first order: N0 (1-mu H)/(1+mu H), N0=(1-r^2/4)/(1+r^2/4), scaled with x=D y, D^3=sigma m
D,r,q,sig=sp.symbols('D r q sigma',positive=True)   # r=|y|, q=sum_b 1/|y-p_b|
m=D**3/sig; H=q/(2*D)
N=(1-(D*r)**2/4)/(1+(D*r)**2/4)*(1-m*H)/(1+m*H)
print('N =',sp.series(N,D,0,4))
