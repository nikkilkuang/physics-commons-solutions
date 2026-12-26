"""metric of the balanced black ring with two spins, transcribed from Pomeransky-Sen'kov, arXiv:hep-th/0612005; tested in check_doubly_spinning_ring.py (vacuum equation, det g=-rho^2)"""
import mpmath as mp
from verify_highprec import outer
def funcs(la,nu,k):
    G=lambda x:(1-x*x)*(1+la*x+nu*x*x)
    H=lambda x,y:1+la**2-nu**2+2*la*nu*(1-x*x)*y+2*x*la*(1-y*y*nu*nu)+x*x*y*y*nu*(1-la**2-nu**2)
    J=lambda x,y:2*k**2*(1-x*x)*(1-y*y)*la*mp.sqrt(nu)/((x-y)*(1-nu)**2)*(1+la**2-nu**2+2*(x+y)*la*nu-x*y*nu*(1-la**2-nu**2))
    F=lambda x,y:2*k**2/((x-y)**2*(1-nu)**2)*(G(x)*(1-y*y)*(((1-nu)**2-la**2)*(1+nu)+y*la*(1-la**2+2*nu-3*nu**2))
        +G(y)*(2*la**2+x*la*((1-nu)**2+la**2)+x*x*((1-nu)**2-la**2)*(1+nu)+x**3*la*(1-la**2-3*nu**2+2*nu**3)-x**4*(1-nu)*nu*(-1+la**2+nu**2)))
    def g(x,y):                                                    # mostly plus, basis (d_t, m_1=d_phi, m_2=d_psi)
        pre=-2*k*la*mp.sqrt((1+nu)**2-la**2)/H(y,x); Ops=pre*(1-x*x)*y*mp.sqrt(nu); Oph=pre*(1+y)/(1-la+nu)*(1+la-nu+x*x*y*nu*(1-la-nu)+2*nu*x*(1-y))
        h=H(y,x)/H(x,y); om=[mp.mpf(1),Oph,Ops]; M=-h*outer(om,om)
        M[2,2]+=F(y,x)/H(y,x); M[1,1]-=F(x,y)/H(y,x); M[1,2]-=J(x,y)/H(y,x); M[2,1]-=J(x,y)/H(y,x); return M
    rho2=lambda x,y:-4*k**4*G(x)*G(y)/((x-y)**4*(1-nu)**2); z=lambda x,y:k**2*(1-x*y)*(2+(x+y)*la+2*x*y*nu)/((x-y)**2*(1-nu))
    return G,g,rho2,z
