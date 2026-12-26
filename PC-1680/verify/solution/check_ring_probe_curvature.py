"""Evaluate the normal acceleration of the neutral-string stress in the full ring metric."""
import mpmath as mp

mp.mp.dps = 55


def ps_metric(x, y, nu, lam, k):
    def H(x,y):
        return (1+lam**2-nu**2+2*lam*nu*(1-x**2)*y+2*x*lam*(1-y**2*nu**2)
                +x**2*y**2*nu*(1-lam**2-nu**2))
    def G(x):
        return (1-x**2)*(1+lam*x+nu*x*x)
    def F(x,y):
        first = (G(x)*(1-y**2)*
                 (((1-nu)**2-lam**2)*(1+nu)+y*lam*(1-lam**2+2*nu-3*nu**2)))
        second = (G(y)*(2*lam**2+x*lam*((1-nu)**2+lam**2)
                       +x**2*((1-nu)**2-lam**2)*(1+nu)+x**3*lam*(1-lam**2-3*nu**2+2*nu**3)
                       -x**4*(1-nu)*nu*(-1+lam**2+nu**2)))
        return 2*k**2*(first+second)/((x-y)**2*(1-nu)**2)
    J = (2*k**2*(1-x**2)*(1-y**2)*lam*mp.sqrt(nu)/((x-y)*(1-nu)**2)
         *(1+lam**2-nu**2+2*(x+y)*lam*nu-x*y*nu*(1-lam**2-nu**2)))
    angular = mp.matrix([[0,0,0],[0,F(x,y),J],[0,J,-F(y,x)]])/H(y,x)
    common = -2*k*lam*mp.sqrt((1+nu)**2-lam**2)/H(y,x)
    azimuth = (common*(1+y)/(1-lam+nu)
               *(1+lam-nu+x*x*y*nu*(1-lam-nu)+2*nu*x*(1-y)))
    polar = common*(1-x*x)*y*mp.sqrt(nu)
    clock = mp.matrix([1,azimuth,polar])
    block = H(y,x)/H(x,y)*clock*clock.T+angular
    transverse = 2*k*k*H(x,y)/((x-y)**2*(1-nu)**2)
    return block,(-transverse/G(x),transverse/G(y))


def exact_ring(x, y, e):
    return ps_metric(x, y, e**4, e*(1+e**2), 1/mp.sqrt(2))


def force(x,y,omega,e,details=False):
    g,normals = exact_ring(x,y,e)
    tangent = mp.matrix([[1,0],[0,1],[0,1]])
    gamma = tangent.T*g*tangent
    K = mp.matrix([1,omega,omega])
    norm = (K.T*g*K)[0]
    stress = K*K.T/norm+tangent*gamma**-1*tangent.T
    accelerations=[]
    for j in (0,1):
        def strain(a):
            gij = exact_ring(a,y,e)[0] if j==0 else exact_ring(x,a,e)[0]
            return sum(stress[A,B]*gij[A,B] for A in range(3) for B in range(3))
        accelerations.append(-mp.diff(strain,(x,y)[j])/(2*normals[j]))
    if details:
        return max(map(abs,accelerations)), -mp.det(gamma), norm
    return tuple(accelerations)


if __name__ == '__main__':
    e = mp.mpf(1)/20
    y = -mp.mpf(6)/5
    for guess in (('-0.88','0.28'),('0.88','1.65')):
        xx,oo = mp.findroot(lambda x,o:force(x,y,o,e),tuple(map(mp.mpf,guess)),tol=mp.mpf('1e-47'))
        residue,tau,norm = force(xx,y,oo,e,True)
        varied = max(map(abs,force(xx+mp.mpf('0.001'),y,oo,e)))
        assert residue<mp.mpf('1e-44') and min(tau,norm)>0 and varied>mp.mpf('1e-6')
        print("full-metric normal force: x=%s, Omega=%s, max residual=%s, displaced residual=%s"
              % tuple(mp.nstr(a,15) for a in (xx,oo,residue,varied)))
