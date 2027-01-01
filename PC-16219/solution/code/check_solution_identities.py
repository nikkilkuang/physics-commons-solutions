"""Symbolic check of (E3)-(E8) (from (E1), (E2) and the wave equation, which are the input; for these see check_section6.py and
check_cauchy_local.py), of the ledger (4.1), of the flux forms used in Lemma 3, of the identity (3.1) in its second proof and of the affine-length remark.
Method: r, phi, m are functions of (u,v). First and mixed derivatives are replaced by the field equations
   r_u=nu, r_v=lam, m_v=(1/2) f lam theta^2, m_u=(1/2) f nu zeta^2, phi_v=lam theta/r, phi_u=nu zeta/r,
   (r phi)_uv = (mu/(f r)) lam nu phi,  lam_u=nu_v=(mu/(f r)) lam nu.
theta_v and zeta_u stay free symbols. Everything must simplify to 0."""
import sys, site
sys.path.append(site.getusersitepackages())
import sympy as sp
r, m, lam, nu, th, ze, ph, c, th_v, ze_u, lam_v = sp.symbols('r m lam nu theta zeta phi c theta_v zeta_u lam_v', real=True)
k = sp.symbols('k', real=True)
f = 1-2*m/r; mu = 2*m/r
kap, gam = lam/f, -nu/f
lam_u = nu_v = mu/(f*r)*lam*nu
m_v, m_u = f*lam*th**2/2, f*nu*ze**2/2
ph_v, ph_u = lam*th/r, nu*ze/r
# theta_u and zeta_v follow from (r phi)_uv: d_u(lam*(theta+phi)) = lam_u*phi
th_u = sp.simplify((lam_u*ph - lam_u*(th+ph) - lam*ph_u)/lam)
ze_v = sp.simplify((nu_v*ph - nu_v*(ze+ph) - nu*ph_v)/nu)
def du(X): return (sp.diff(X,r)*nu+sp.diff(X,m)*m_u+sp.diff(X,lam)*lam_u+sp.diff(X,th)*th_u+sp.diff(X,ze)*ze_u+sp.diff(X,ph)*ph_u)
def dv(X): return (sp.diff(X,r)*lam+sp.diff(X,m)*m_v+sp.diff(X,nu)*nu_v+sp.diff(X,lam)*lam_v+sp.diff(X,th)*th_v+sp.diff(X,ze)*ze_v+sp.diff(X,ph)*ph_v)
al, be = th+ph, ze+ph
ds = lambda X: du(X)*(-r/nu)      # along ingoing rays, s=-log r
dr_out = lambda X: dv(X)/lam      # along outgoing cones
alp = dr_out(al)                  # alpha' = d_r alpha
# d_s(r alpha'): alpha' contains theta_v; its u-derivative needs d_u theta_v = d_v(theta_u)
al_u = du(al)
d_u_alv = dv(al_u)                # d_u d_v alpha = d_v d_u alpha
d_u_alp = d_u_alv/lam - dv(al)*lam_u/lam**2
E5 = (-r/nu)*(nu*alp + r*d_u_alp) + (1-2*mu/f)*r*alp - th*(th**2-3*mu)/f
F = lambda X: sp.simplify(sp.together(X))
G = (r/2)*(1-f*sp.exp(-(ph-c)**2))
ddt = lambda X: du(X)/gam + dv(X)/kap    # d/dt along r=const (r-derivative cancels: nu/gam+lam/kap=0)
Gt = ddt(G)
checks = {
 'r const along dt': nu/gam+lam/kap,
 'E3 gamma': dv(sp.log(gam))-lam*th**2/r, 'E3 kappa': du(sp.log(kap))-nu*ze**2/r,
 'E4 beta': r*dr_out(be)+(mu/f)*ze, 'E4 alpha': ds(al)-(mu/f)*th, 'E4 r theta': dr_out(r*th)-r*alp,
 'E5': E5,
 'E6a': du(lam*th)+lam/r*nu*ze, 'E6b': dv(nu*ze)+nu/r*lam*th,
 'E7': du(r**2*ph_v)+dv(r**2*ph_u),
 'E8': dv(lam_u/lam)-(lam*nu/(r**2*f))*(th**2-2*mu),
 'ledger G': Gt-sp.exp(-(ph-c)**2)*f**2*((al-c)**2-(be-c)**2)/2,
 'ledger N': ddt(r*(ph-c))-f*(al-be),
 'gap (a) d_r(r(-nu))=gamma': dr_out(r*(-nu))-gam,
 'gap (b) d_r W': dr_out(nu*ze)-(-nu)/r*th,
 'gap (c) P=W^2/(2 gamma)': -m_u-(nu*ze)**2/(2*gam),
 'gap (d)': du(f)-(2*(-m_u)-(1-f)*(-nu))/r,
 'affine: d_u r/Omega^2=-1/(4 kappa)': nu/(-4*lam*nu/f)+1/(4*kap),
 'flux form on r=const': (lam*th)**2/kap/kap-f**2*th**2,
 'second proof of Lemma 3, (3.1)': (du(r**k*lam*th**2)+dv(r**k*nu*ze**2))/r**(k-1)-lam*nu*((k-mu/f)*(th**2+ze**2)-4*th*ze),
}
bad = [k for k,v in checks.items() if F(v)!=0]
for name in checks: print(("ok   " if name not in bad else "FAIL ")+name)
print('ALL OK' if not bad else 'FAILED: '+str(bad)); sys.exit(bool(bad))
