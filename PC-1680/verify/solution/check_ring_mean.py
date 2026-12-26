"""Independent numerical boundary-data Jacobians in Chen--Hong--Teo coordinates."""
import mpmath as mp


def data(mu, nu, lam, scale):
    f = 1-lam*mu-lam*nu+mu*nu
    p = mu-lam*nu+mu*nu-lam*mu**2
    x = mu+lam*nu-mu*nu-lam*mu**2
    sep = (mu-nu)/(1-mu*nu)*scale**2
    k = ((mu-nu)*(1-lam)*(1+mu)/(4*scale*(mu+nu)*(1-mu)*x)
         * mp.sqrt(2*(1-mu*nu)*f*p/(lam*(1+lam)*(1-nu))))
    omr = (mp.sqrt((lam-mu)*(1-lam)*(1-lam*mu)*(1-mu*nu)*p/(2*lam*(1+lam)*f*x))
           /(scale*(1-mu)))
    omp = (1+mu)/(scale*(mu+nu))*mp.sqrt(nu*(1-lam)*(1-mu*nu)*p/(2*lam*(1+lam)*f*x))
    cone = (1+mu)/(1-mu)*mp.sqrt((1-lam)*(1+nu)*p/((1+lam)*(1-nu)*x))
    jr = (mp.pi*scale**3*(mu+nu)*(1-mu)*(2*nu*(1-lam)*(1-mu)+(1-nu)*f)
          / ((1-lam)*(1-mu*nu)*p)**mp.mpf('1.5')
          * mp.sqrt(2*lam*(lam-mu)*(1+lam)*(1-lam*mu)*x/f))
    jp = (2*mp.pi*scale**3*(mu+nu)*(1-mu)/(1-mu*nu)**mp.mpf('1.5')
          * mp.sqrt(2*nu*lam*(1+lam)*x/((1-lam)*f*p)))
    return mp.matrix([2*sep, scale**2-sep, jr, jp, k, omr, omp, cone])


def verify():
    mp.mp.dps = 60
    smallest = [mp.inf, mp.inf]
    for m, n, scale in [('0.15', '0.03', '1'), ('0.6', '0.44', '0.7'), ('0.97', '0.9699', '1.1')]:
        m, n, scale = map(mp.mpf, (m, n, scale))
        b = 2*m/(1+m**2)
        w = data(m,n,b,scale)
        assert abs(w[7]-1) < mp.mpf('1e-53')
        # Evaluate the original nonsquared ring quantities and differentiate all
        # four columns. Normalization removes units before the SVD comparison.
        point = mp.matrix([m,n,b,scale])
        jac = mp.mp.jacobian(data, point)
        for group in range(2):
            mat = mp.matrix(4)
            for i in range(4):
                for j in range(4):
                    mat[i,j] = jac[4*group+i,j]*point[j]/w[4*group+i]
            singular = mp.svd(mat, compute_uv=False)
            smallest[group] = min(smallest[group],singular[3])
            assert abs(mp.det(mat)) > mp.mpf('1e-8')
        fixed_m = jac[2:4,0:1]+(1-n*n)/(1-m*m)*jac[2:4,1:2]
        det = fixed_m[0]*jac[3,2]-fixed_m[1]*jac[2,2]
        assert det < 0
        # Recover the dimensionless intensive data from the balanced PS metric.
        t = n/m
        ps_d = mp.sqrt(t)*(1+m*m)/(m*(1+t))
        ps_w = 2*m*(1+t)*mp.sqrt((1-m*m*t*t)/(1-m*m))/((1-t)*(1-m*m*t))
        assert abs(w[6]/w[5]/ps_d-1) < mp.mpf('1e-52')
        assert abs(w[5]/w[4]/ps_w-1) < mp.mpf('1e-52')
    print("Independent unbalanced-rings Jacobians: smallest sampled normalized singular values",
          *(mp.nstr(val, 10) for val in smallest))


if __name__ == "__main__":
    verify()
