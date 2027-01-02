#!/usr/bin/env python3
"""Homogeneous static vacuum 'half spaces' with flat boundary plane and H = 0 (Weyl class).  Remark in Section 1.7 of solution.md.
g = e^{-2U}( e^{2k}(dR^2+R^2 dth^2) + R^2 sin^2 th dphi^2 ), u = e^U, U = al*log(R(1+cos th)), k = 2 al^2 log((1+cos th)/2); region th < th0.
Boundary th = th0: flat plane (cone angle 2 pi) and H = 0 are two equations for (al, th0)."""
import mpmath as mp
mp.mp.dps=30
def th0(al):
    b=2*al*(1-al); return mp.acos(-b/(1-b))                       # H = 0
def gap(al):
    t=th0(al); c=mp.cos(t); return mp.sin(t)*(1-al)-((1+c)/2)**(2*al**2)   # flat plane: sin th0 (1-al) = e^{k}
al=mp.findroot(gap,(mp.mpf('0.78'),mp.mpf('0.81')),solver='anderson'); t=th0(al)
kexp=al/(1-al)
print('alpha =',mp.nstr(al,12),' theta0 =',mp.nstr(t*180/mp.pi,10),'deg ; u ~ r^k with k =',mp.nstr(kexp,12))
print('sign changes of gap on (0,1):',[(float(a),float(a+mp.mpf('0.01'))) for a in [mp.mpf(i)/100 for i in range(1,99) if i not in (49,50)] if gap(a)*gap(a+mp.mpf('0.01'))<0])
# independent check with finite differences of the full metric: vacuum equations at random points, mean curvature, intrinsic curvature, S
def metric(R,th):
    U=al*mp.log(R*(1+mp.cos(th))); k=2*al**2*mp.log((1+mp.cos(th))/2)
    return [mp.exp(2*k-2*U), mp.exp(2*k-2*U)*R**2, mp.exp(-2*U)*R**2*mp.sin(th)**2], mp.exp(U)
def d(f,x,i,h=mp.mpf('1e-8')):
    a=list(x); b=list(x); a[i]+=h; b[i]-=h; return (f(*a)-f(*b))/(2*h)
def chris(R,th):
    g,_=metric(R,th); G=[[[mp.mpf(0)]*3 for _ in range(3)] for _ in range(3)]
    dg=[[d(lambda a,b:metric(a,b)[0][m],(R,th),i) if i<2 else mp.mpf(0) for m in range(3)] for i in range(3)]
    for a in range(3):
        for b in range(3):
            for c in range(3):
                s=mp.mpf(0)
                if a==c: s+=dg[b][a]
                if a==b: s+=dg[c][a]
                if b==c: s-=dg[a][b]
                G[a][b][c]=s/(2*g[a])
    return G
def hess_u(R,th):
    G=chris(R,th); u=lambda a,b:metric(a,b)[1]; H=[[mp.mpf(0)]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            dd=d(lambda a,b:d(u,(a,b),j,mp.mpf('1e-7')),(R,th),i,mp.mpf('1e-7')) if i<2 and j<2 else mp.mpf(0)
            H[i][j]=dd-sum(G[m][i][j]*(d(u,(R,th),m) if m<2 else 0) for m in range(3))
    return H
def ricci(R,th):
    G0=chris(R,th); h=mp.mpf('1e-7'); GR=(chris(R+h,th),chris(R-h,th)); GT=(chris(R,th+h),chris(R,th-h))
    dG=lambda m,a,b,c: ((GR if m==0 else GT)[0][a][b][c]-(GR if m==0 else GT)[1][a][b][c])/(2*h) if m<2 else mp.mpf(0)
    return [[sum(dG(a,a,b,c)-dG(c,a,b,a) for a in range(3))+sum(G0[a][a][m]*G0[m][b][c]-G0[a][c][m]*G0[m][b][a] for a in range(3) for m in range(3)) for c in range(3)] for b in range(3)]
for (R,th) in ((mp.mpf(1),mp.mpf('0.7')),(mp.mpf('1.7'),mp.mpf('1.6')),(mp.mpf('0.6'),t)):
    Ri=ricci(R,th); Hu=hess_u(R,th); g,u=metric(R,th)
    err=max(abs(Hu[i][j]-u*Ri[i][j])/mp.sqrt(g[i]*g[j]) for i in range(3) for j in range(3)); scale=max(abs(Hu[i][i])/g[i] for i in range(3)); tr=abs(sum(Hu[i][i]/g[i] for i in range(3)))
    assert err<1e-9*scale and tr<1e-9*scale
    print('point R=%s th=%s: |Hess u - u Ric| = %s, |Lap u| = %s, size of Hess u %s'%(mp.nstr(R,3),mp.nstr(th,4),mp.nstr(err,3),mp.nstr(tr,3),mp.nstr(scale,3)))
# boundary: second fundamental form A = grad nu, nu = -d_th/|d_th|, principal curvatures; intrinsic radius r
R=mp.mpf(1); g,u=metric(R,t); nth=-1/mp.sqrt(g[1])
A1=nth*d(lambda a,b:metric(a,b)[0][0],(R,t),1)/(2*g[0]); A2=nth*d(lambda a,b:metric(a,b)[0][2],(R,t),1)/(2*g[2])
r=mp.sqrt(g[0])*R/(1-al); circ=mp.sqrt(g[2])
print('boundary: H = %s, r*A = (%s, %s), circle radius / r = %s'%(mp.nstr(A1+A2,3),mp.nstr(r*A1,10),mp.nstr(r*A2,10),mp.nstr(circ/r,12)))
om=nth*d(lambda a,b:metric(a,b)[1],(R,t),1); s=r*A1
assert abs(A1+A2)<1e-10 and abs(circ/r-1)<1e-10 and abs(abs(s)-kexp)<1e-10
print('omega r/u = %s, predicted (k+1) sigma/(k-1) = %s ; |sigma| - k = %s'%(mp.nstr(om*r/u,10),mp.nstr((kexp+1)*s/(kexp-1),10),mp.nstr(abs(s)-kexp,3)))
