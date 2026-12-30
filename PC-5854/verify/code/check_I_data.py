"""I. Smooth axisymmetric Maxwell data, compactly supported in r, with non-zero horizon charge Q (solution.md, Section 12). |a| = M = 1, near H+.
Coordinates (t~*, x, c = cos theta, phi~*), t~* = v - r + const: dt = dt~* - ((r^2+1)/De-1) dr, dphi = dphi~* - dr/De, dtheta = -dc/s.
Self-dual form (Section 11.4): F = f1 (n^l + m^mb) + f2 l^m + f0 mb^n with ups = ka^2 f1, phi = Psi_-/r = De^-1 alpha^[-1] = 2 ka^2 f2/De,
A := De f0 (a constant multiple of De alpha^[+1]).  60-digit arithmetic at random angles; derivatives by mp.diff.
(I1) closedness of the pull-back of F to the slice is, up to a factor, ((r^2+1) d_x + i sin d_theta + Z) ups = terms in alpha^[+-1] only: it is of Cauchy-Riemann type,
     not an ODE in the radial direction. (Used only for the remark on Prop. 3.11 of [BT]; the proof does not need it.)
(I2) eta = (x^2/sqrt2) { (1/2) sin (1+i cos) dtheta + i sin^2/(1-i cos) dphi~* }: the self-dual F with pull-back d eta has ups = O(x^2), A = O(x^2), phi = x sin + O(x^2).
(I3) the T-derivatives at x = 0 given by dF = 0: T ups = T A = T phi = 0; so Q = 4 int sin^2 dsigma = 32 pi/3."""
import mpmath as mp, random
mp.mp.dps=60; random.seed(3); J=mp.mpc(0,1); rt2=mp.sqrt(2); ok=True
def chk(n,b):
    global ok; ok&=bool(b); print(('PASS ' if b else 'FAIL ')+n,flush=True)
KEYS=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def basis(x,c):
    """the three 2-forms that multiply ups, phi, A; every singular combination (De l, n/De) is written out by hand and is regular at x = 0"""
    r=1+x; s=mp.sqrt(1-c*c); De=x*x; Sg=r*r+c*c; ka=r-J*c; kb=r+J*c
    L=[De,De-2*Sg,0,-De*s*s]                                         # De*l : -(r^2+1)+De-Sg+s^2 = De-2 Sg
    N=[1/(2*Sg),1/(2*Sg),0,-s*s/(2*Sg)]                              # n/De : (-(r^2+1)/De+1)/(2Sg) + 1/(2De) + s^2/(2 Sg De) = 1/(2Sg)
    m=[J*s/(rt2*kb),J*s/(rt2*kb),Sg/(rt2*kb*s),-J*(r*r+1)*s/(rt2*kb)]
    b=[-J*s/(rt2*ka),-J*s/(rt2*ka),Sg/(rt2*ka*s),J*(r*r+1)*s/(rt2*ka)]
    W=lambda p,q:{(i,j):p[i]*q[j]-p[j]*q[i] for i,j in KEYS}
    nl,mb,lm,bn=W(N,L),W(m,b),W(L,m),W(b,N)
    return [{k:(nl[k]+mb[k])/ka**2 for k in KEYS},{k:lm[k]/(2*ka**2) for k in KEYS},bn]
def coframe_ok(x,c):                                                 # compare with the Boyer-Lindquist expressions of check_F_pairing.py
    r=1+x; s=mp.sqrt(1-c*c); De=x*x; Sg=r*r+c*c; ka=r-J*c; kb=r+J*c; dt=[1,1-(r*r+1)/De,0,0]; dr=[0,1,0,0]; dth=[0,0,-1/s,0]; dp=[0,-1/De,0,1]
    f=lambda a,b,q,d:[a*dt[i]+b*dr[i]+q*dth[i]+d*dp[i] for i in range(4)]
    l=f(1,-Sg/De,0,-s*s); n=f(De/(2*Sg),mp.mpf(1)/2,0,-De*s*s/(2*Sg)); m=f(J*s/(rt2*kb),0,-Sg/(rt2*kb),-J*(r*r+1)*s/(rt2*kb)); b=f(-J*s/(rt2*ka),0,-Sg/(rt2*ka),J*(r*r+1)*s/(rt2*ka))
    W=lambda p,q:{(i,j):p[i]*q[j]-p[j]*q[i] for i,j in KEYS}; nl,mb,lm,bn=W(n,l),W(m,b),W(l,m),W(b,n); B=basis(x,c)
    return max(max(abs(B[0][k]-(nl[k]+mb[k])/ka**2),abs(B[1][k]-De*lm[k]/(2*ka**2)),abs(B[2][k]-bn[k]/De)) for k in KEYS)
C=[mp.mpf(random.uniform(-.95,.95)) for _ in range(6)]; Xs=[mp.mpf(random.uniform(.05,2)) for _ in range(6)]
chk('I0 the regular 2-forms agree with the Boyer-Lindquist coframe',max(coframe_ok(x,c) for x,c in zip(Xs,C))<1e-50)
# (I1): coefficients of d_x ups, d_c ups, Z ups, ups in d(pull-back) = d_x F_(c phi) - d_c F_(x phi) + d_phi F_(x c)
e1=0
for x,c in zip(Xs,C):
    B=basis(x,c)[0]; r=1+x; a,b,d=B[(2,3)],-B[(1,3)],B[(1,2)]; zero=mp.diff(lambda t:basis(t,c)[0][(2,3)],x)-mp.diff(lambda t:basis(x,t)[0][(1,3)],c)
    e1=max(e1,abs(b/a+J*(1-c*c)/(r*r+1)),abs(d/a-1/(r*r+1)),abs(zero/a))                  # i sin d_theta = -i s^2 d_c
chk('I1 d_x : i sin d_theta : Z of upsilon = (r^2+1) : 1 : 1, no zeroth order term (error %s)'%mp.nstr(e1,2),e1<1e-25)
# (I2)
def data(x,c):
    q=J*(-2*c*(1-J*c)+J*(1-c*c))/(1-J*c)**2; de=[-x*(1+J*c)/rt2, rt2*x*J*(1-c*c)/(1-J*c), x*x/rt2*q]         # d eta: (x c), (x phi), (c phi)
    B=basis(x,c); ks=[(1,2),(1,3),(2,3)]; return mp.lu_solve(mp.matrix([[B[j][k] for j in range(3)] for k in ks]),mp.matrix(de))
et=lambda x,c:-x*x/(2*rt2)*(1+J*c); ep=lambda x,c:x*x/rt2*J*(1-c*c)/(1-J*c)
chk('I2 d eta',max(max(abs(mp.diff(lambda t:et(t,c),x)+x*(1+J*c)/rt2),abs(mp.diff(lambda t:ep(t,c),x)-rt2*x*J*(1-c*c)/(1-J*c)),abs(mp.diff(lambda t:ep(x,t),c)-x*x/rt2*J*(-2*c*(1-J*c)+J*(1-c*c))/(1-J*c)**2)) for x,c in zip(Xs,C))<1e-25)
h=mp.mpf(10)**-20; v=[data(h,c) for c in C]; w=[data(2*h,c) for c in C]
chk('I2 ups = O(x^2)',all(abs(a[0]/h**2-b[0]/(2*h)**2)<1e-15 and abs(a[0])<100*h**2 for a,b in zip(v,w)))
chk('I2 A = O(x^2)',all(abs(a[2]/h**2-b[2]/(2*h)**2)<1e-15 and abs(a[2])<100*h**2 for a,b in zip(v,w)))
chk('I2 phi = x sin(theta) + O(x^2)',all(abs(a[1]/h-mp.sqrt(1-c*c))<100*h for a,c in zip(v,C)))
# (I3): dF = 0: T F_ij = d_i F_0j - d_j F_0i; at x = 0 the fields vanish and only d_x phi = sin(theta) is non-zero, so d_c F_0j = 0 and d_x F_0j = sin * B_phi[(0,j)]
e3=0; dmin=mp.inf
for c in C:
    B=basis(mp.mpf(0),c); s=mp.sqrt(1-c*c); ks=[(1,2),(1,3),(2,3)]; M=mp.matrix([[B[j][k] for j in range(3)] for k in ks]); rhs=mp.matrix([s*B[1][(0,2)],s*B[1][(0,3)],0])
    dmin=min(dmin,abs(mp.det(M))); e3=max(e3,max(abs(q) for q in mp.lu_solve(M,rhs)))
chk('I3 T ups = T phi = T A = 0 at x = 0 (max %s, |det| >= %s)'%(mp.nstr(e3,2),mp.nstr(dmin,3)),e3<1e-50 and dmin>1e-3)
Q=2*mp.pi*mp.quad(lambda c:4*(1-c*c),[-1,1]); chk('I3 Q = 4 int sin^2 dsigma = 32 pi/3 = %s'%mp.nstr(Q,12),abs(Q-32*mp.pi/3)<1e-40)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
