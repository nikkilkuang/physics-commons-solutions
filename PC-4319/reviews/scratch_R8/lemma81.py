# Lemma 8.1 for all 28 monomial affine static tensors, eta radial with eta=1+O(r^6), rapidly decaying; exact integration.
# Also the pairing with Lie_Psi g_fl for a test 1-form Psi.
import sympy as sp
x,y,z=sp.symbols('x y z',real=True); B=sp.symbols('B',positive=True)
r,th,ph=sp.symbols('r theta phi',positive=True)
X=[x,y,z]
rho=sp.sqrt(x**2+y**2+z**2)
def DEin_flat(k00,k):   # static tensor k00 dtau^2 + k_ij dx dx at B^2 dtau^2+|dx|^2; coordinates orthonormal in space
    tr=k00/B**2+sum(k[i,i] for i in range(3))
    div=[sum(sp.diff(k[i,j],X[i]) for i in range(3)) for j in range(3)]
    lap=lambda F: sum(sp.diff(F,q,2) for q in X)
    R00=-lap(k00)/2
    R=sp.Matrix(3,3,lambda i,j: (-lap(k[i,j])-sp.diff(tr,X[i],X[j])+sp.diff(div[j],X[i])+sp.diff(div[i],X[j]))/2)
    S=-lap(tr)+sum(sp.diff(div[j],X[j]) for j in range(3))
    return R00-S*B**2/2, sp.Matrix(3,3,lambda i,j: R[i,j]-(S/2 if i==j else 0))
sph={x:r*sp.sin(th)*sp.cos(ph),y:r*sp.sin(th)*sp.sin(ph),z:r*sp.cos(th)}
def integrate(F):
    F=sp.expand(sp.simplify(F.subs(sph)))
    F=sp.expand(sp.expand_trig(F*r**2*sp.sin(th)))
    F=sp.integrate(F,(ph,0,2*sp.pi)); F=sp.integrate(sp.simplify(F),(th,0,sp.pi))
    return sp.simplify(sp.integrate(sp.expand(sp.simplify(F)),(r,0,sp.oo)))
eta=sp.exp(-(x**2+y**2+z**2)**3)
h00=sp.diff(-2*B**2/rho,z); hij=sp.diff(2/rho,z)*sp.eye(3)
bad=0;n=0
for mon,dz in ((sp.Integer(1),0),(x,0),(y,0),(z,1)):
    for comp in ['tt',(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]:
        k00=sp.Integer(0); k=sp.zeros(3,3)
        if comp=='tt': k00=mon
        else:
            k[comp]=mon; k[comp[::-1]]=mon
        E0,E=DEin_flat(eta*k00,eta*k)
        F=(E0*h00/B**4+sum(E[i,i]*hij[i,i] for i in range(3)))
        val=-B*integrate(F)
        want=-8*sp.pi/B*(dz if comp=='tt' else 0)
        n+=1
        if sp.simplify(val-want)!=0: bad+=1; print('MISMATCH',mon,comp,val,want)
print('Lemma 8.1:',n,'monomials,',bad,'mismatches')
# orthogonality to Lie_Psi for one non-trivial Psi (Psi=(z/r^2) dx + (xy/r^3) dz, singular at 0 only) and k=z dtau^2 + z|dx|^2
Psi=[z/rho**2,0,x*y/rho**3]
k00=z; k=z*sp.eye(3)
E0,E=DEin_flat(eta*k00,eta*k)
L=sp.Matrix(3,3,lambda i,j: sp.diff(Psi[j],X[i])+sp.diff(Psi[i],X[j]))
F=sum(E[i,j]*L[i,j] for i in range(3) for j in range(3))
print('pairing with Lie_Psi:',integrate(F))
