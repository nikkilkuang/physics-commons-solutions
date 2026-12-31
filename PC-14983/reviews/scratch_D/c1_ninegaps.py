# explicit check: at points of T' of the polynomial family given by three parabolas, nine gap differentials
# (Melnikov integrals) on the 15-dim space of monomials of degree<=2 have rank 9, kernel = 6 parameters (a_i,b_i).
import numpy as np
from numpy.polynomial import polynomial as Pl
from scipy.special import roots_jacobi
from scipy.linalg import svdvals
rng=np.random.default_rng(3)
mons=[(a,b,0) for b in range(3) for a in range(5) if a+2*b-1<=2]+[(a,b,1) for b in range(3) for a in range(5) if a+2*b-2<=2]
def gaps_matrix(c,l,g):
    # g[i] = [a_i,b_i,c_i] polynomial coefficients
    rows=[]
    info=[]
    for i in range(3):
        oth=[k for k in range(3) if k!=i]
        rts=[]
        for k in oth:
            r=np.roots((np.array(g[i])-np.array(g[k]))[::-1])
            assert abs(r.imag).max()<1e-12
            for z in r.real: rts.append((z,k))
        rts.sort()
        for (z0,k0),(z1,k1) in zip(rts[:-1],rts[1:]):
            # integrand (N2-g_i' N1) * prod |g_i-g_k|^{l_k/l_i-1}
            e={k:l[k]/l[i]-1 for k in oth}
            # exponents at ends
            be=e[k0]; al=e[k1]   # (1-t)^al (1+t)^be
            if k0==k1: pass
            t,w=roots_jacobi(60,al,be)
            x=(z0+z1)/2+(z1-z0)/2*t
            gi=Pl.polyval(x,g[i]); dgi=Pl.polyval(x,Pl.polyder(g[i]))
            W=np.ones_like(x)
            for k in oth: W*=np.abs(gi-Pl.polyval(x,g[k]))**e[k]
            W/= ((1-t)**al*(1+t)**be)
            row=[]
            for (a,b,comp) in mons:
                N=x**a*gi**b
                row.append(np.sum(w*W*(N if comp==1 else -dgi*N)))
            row=np.array(row); rows.append(row/np.linalg.norm(row)); info.append((i,z0,z1))
    return np.array(rows),info
for trial in range(8):
    c=np.sort(rng.uniform(-2,2,3))
    while min(c[1]-c[0],c[2]-c[1])<0.4: c=np.sort(rng.uniform(-2,2,3))
    l=rng.uniform(0.5,4,3)
    out=[]
    for eps in (0.2,0.05,0.0125):
        # y=c_i x(x-1) + eps*(random affine)
        rs=np.random.default_rng(100+trial)
        while True:
            pert=rs.uniform(-1,1,(3,2))*eps*0.5
            g=[[pert[i,0],-c[i]+pert[i,1],c[i]] for i in range(3)]
            try: M,info=gaps_matrix(c,l,g)
            except AssertionError: continue
            if len(info)==9: break
        s=svdvals(M); out.append((s[8],s[0]))
        # kernel test: derivative of the family w.r.t. a_i,b_i
        # field = sum l_i prod(y-g_j)(1,g_i')
        def coeff(g):
            import sympy as sp
            return None
    print("c",np.round(c,2),"l",np.round(l,2)," smallest/largest singular value of 9x15:",["%.2e/%.2f"%o for o in out])
