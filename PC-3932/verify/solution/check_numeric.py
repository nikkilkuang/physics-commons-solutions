"""Independent high-precision checks from the Boyer-Lindquist metric, using mpmath."""
import functools
import mpmath as mp


def curvature(metric, dim, x0, y0):
    """Coordinate Ricci tensor; only the last two coordinates enter the metric."""
    def deriv(fun, x, y, i):
        if i < dim-2:
            return mp.mpf(0)
        return (mp.diff(lambda q: fun(q,y), x) if i == dim-2
                else mp.diff(lambda q: fun(x,q), y))

    @functools.lru_cache(None)
    def christ(x,y):
        g=metric(x,y)
        ig=g**-1
        partial=[mp.matrix(dim) for _ in range(dim-2)]
        for index in (dim-2,dim-1):
            dg=mp.matrix(dim)
            for i in range(dim):
                for j in range(i,dim):
                    dg[i,j]=dg[j,i]=deriv(lambda X,Y: metric(X,Y)[i,j],x,y,index)
            partial.append(dg)
        return [[[sum(ig[k,l]*(partial[i][j,l]+partial[j][i,l]-partial[l][i,j])
                      for l in range(dim))/2 for j in range(dim)] for i in range(dim)] for k in range(dim)]
    ga=christ(x0,y0)
    ric=mp.matrix(dim)
    for i in range(dim):
        for j in range(dim):
            for k in range(dim):
                ric[i,j]+=deriv(lambda x,y: christ(x,y)[k][i][j],x0,y0,k)
                ric[i,j]-=deriv(lambda x,y: christ(x,y)[k][i][k],x0,y0,j)
                ric[i,j]+=sum(ga[k][i][j]*ga[l][k][l]-ga[l][i][k]*ga[k][j][l] for l in range(dim))
    return ric,ga


def run(sign, spin, digits):
    mp.mp.dps = digits
    a = mp.mpf(spin)
    lam = mp.mpf(sign)/36
    mass = mp.mpf(1)
    xi = 1+lam*a*a
    La = 3*lam
    r0, theta0 = mp.mpf(3), mp.pi/3

    def radial(r):
        return (r*r+a*a)*(1-lam*r*r)-2*mass*r

    def angular(theta):
        return 1+lam*a*a*mp.cos(theta)**2

    def metric(r, th):
        # Coordinates (t, phi, r, theta).
        h = r*r+a*a*mp.cos(th)**2
        dr, dt, sin = radial(r), angular(th), mp.sin(th)
        g = mp.matrix(4)
        g[0,0] = (-dr + a*a*dt*sin**2)/h
        g[0,1] = g[1,0] = a*sin**2*(dr-(r*r+a*a)*dt)/(xi*h)
        g[1,1] = sin**2*((r*r+a*a)**2*dt-a*a*dr*sin**2)/(xi**2*h)
        g[2,2] = h/dr
        g[3,3] = h/dt
        return g

    assert radial(r0)>0 and angular(theta0)>0
    ric4, _ = curvature(metric,4,r0,theta0)
    metric0=metric(r0,theta0)
    maxric=max(abs(ric4[i,j]-La*metric0[i,j]) for i in range(4) for j in range(4))

    def area(r,th):
        g=metric(r,th)
        return mp.sqrt(g[0,1]**2-g[0,0]*g[1,1])
    def logarea(r,th):
        return mp.log(area(r,th))
    # dx=dr/sqrt(Delta_r), dy=dtheta/sqrt(Delta_theta).
    area_expected = mp.sqrt(radial(r0)*angular(theta0))*mp.sin(theta0)/xi
    err_area = abs(area_expected-area(r0,theta0))
    mixed = mp.sqrt(radial(r0)*angular(theta0))*mp.diff(logarea,(r0,theta0),(1,1))
    lapW = (radial(r0)*mp.diff(area,(r0,theta0),(2,0)) +
            mp.diff(radial,r0)*mp.diff(area,(r0,theta0),(1,0))/2+
            angular(theta0)*mp.diff(area,(r0,theta0),(0,2)) +
            mp.diff(angular,theta0)*mp.diff(area,(r0,theta0),(0,1))/2)
    h0 = r0**2+a**2*mp.cos(theta0)**2
    reconstructed = -lapW/(2*La*area(r0,theta0))

    # Curvature in a second coordinate chart checks the horizon area against its pole slope.
    # Use p=cos(theta), P=(1-p^2)(1+lam*a^2*p^2), W=sqrt(RP)/xi.
    def poly_p(p):
        return (1-p*p)*(1+lam*a*a*p*p)
    def at_horizon(rh):
        direct = 2*mp.pi*mp.quad(lambda th:
            (rh*rh+a*a)*mp.sin(th)/xi, [0,mp.pi])
        from_pole = 8*mp.pi*(rh*rh+a*a)/abs(mp.diff(poly_p,mp.mpf(1)))
        return abs(direct-from_pole)
    roots = mp.polyroots([-lam,0,1-lam*a*a,-2*mass,a*a],maxsteps=300)
    horizons = [mp.re(q) for q in roots if abs(mp.im(q))<mp.eps**mp.mpf('0.5') and mp.re(q)>0]
    # For a=0 the polynomial has an exact extra root at r=0.
    relevant = sorted(horizons)[-2:] if sign>0 else sorted(horizons)[-1:]
    err_pole=max(at_horizon(q) for q in relevant)
    def lapse(r,th):
        return area(r,th)/mp.sqrt(metric(r,th)[1,1])
    def loglapse(r,th):
        return mp.log(lapse(r,th))
    def shift(r,th):
        g=metric(r,th)
        return -g[0,1]/g[1,1]
    def optical(r,th):
        g=metric(r,th)
        return mp.diag([g[i,i] for i in (1,2,3)])/lapse(r,th)**2
    ric_opt,gamma_opt=curvature(optical,3,r0,theta0)
    point=(r0,theta0)
    N=lapse(*point)
    normal=mp.matrix([0,mp.mpf(3)/(5*mp.sqrt(metric0[2,2])),mp.mpf(4)/(5*mp.sqrt(metric0[3,3]))])
    vel=N*normal
    df=mp.matrix([0,mp.diff(loglapse,point,(1,0)),mp.diff(loglapse,point,(0,1))])
    dw=mp.matrix([0,mp.diff(shift,point,(1,0)),mp.diff(shift,point,(0,1))])
    fpp=mp.mpf(0)
    for i in (1,2):
        for j in (1,2):
            orders=(int(i==1)+int(j==1),int(i==2)+int(j==2))
            fpp+=vel[i]*vel[j]*(mp.diff(loglapse,point,orders)-sum(gamma_opt[k][i][j]*df[k] for k in range(3)))
    wnorm=dw[1]**2/metric0[2,2]+dw[2]**2/metric0[3,3]
    D=(metric0[1,1]/area(*point))**2*(wnorm-mp.fdot(normal,dw)**2)/2
    optical_error=abs((vel.T*ric_opt*vel)[0]-2*fpp+2*mp.fdot(df,vel)**2-N**2*D)
    other=max(err_area,abs(mixed),abs(reconstructed-h0),err_pole,optical_error)
    tol=mp.power(10,12-digits)
    if max(maxric,other)>tol:
        raise AssertionError((digits, sign,spin,maxric,other,tol))
    return maxric, other


if __name__ == "__main__":
    for digits in (40,65):
        for sign in (1,-1):
            for spin in ("0","0.4"):
                e1,e2=run(sign,spin,digits)
                print(f"{digits} dps, Lambda={sign}/12, a={spin}: Ricci residual {mp.nstr(e1,4)}, "
                      f"max scalar/pole/optical residual {mp.nstr(e2,4)}")

    # The equal-area example in (14a), with the effective azimuthal period 2*pi.
    mp.mp.dps=65
    def equal_area(r,p):
        h=1+p**2/4
        R=23*(1-r*r)/36
        P=(1-p*p)*(mp.mpf(13)/9+p*p/12)
        scale=mp.mpf(9)/11
        g=mp.matrix(4)
        g[0,0]=-h*R+P*r*r/h
        g[0,1]=g[1,0]=-scale*P*r/h
        g[1,1]=scale**2*P/h
        g[2,2]=h/R
        g[3,3]=h/P
        return g
    point=(mp.mpf(1)/3,mp.mpf(2)/5)
    ric,_=curvature(equal_area,4,*point)
    residual=max(abs(v) for v in ric-equal_area(*point))
    assert residual<mp.mpf('1e-54')
    print("65 dps, equal-area Lambda=1 example: Ricci residual",mp.nstr(residual,4))
