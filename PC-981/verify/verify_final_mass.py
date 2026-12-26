"""Computer algebra for section 9.7 (final Bondi mass).  Fields on the (u,v) plane: r, y=1-2m/r, Z=r_v/y, q=-r_u, w=r phi_v/Z=y Psi (Psi=r phi_v/r_v), f=r phi_u/r_u.
Step 1: the first order system below follows from the double null equations of verify_ends.py; here its integrability (commutation of d_u and d_v on all fields) is checked.
Step 2: the identities used in section 9.7."""
import sympy as sp
r,y,Z,q,w,f,ph,a=sp.symbols('r y Z q w f phi a',positive=True); F=[r,y,Z,q,w,f,ph]
Dv={r:y*Z,y:Z/r*(y*(1-y)-w**2),q:Z/r*(1-y)*q,f:-Z/r*(w+(1-y)*f),ph:w*Z/r}; Du={r:-q,y:q/r*(-1+(1+f**2)*y),Z:-q/r*f**2*Z,w:q/r*(y*f+f**2*w),ph:-f*q/r}
def d(e,D,miss):
    assert not (e.free_symbols&set(miss)),(e,miss); return sum(sp.diff(e,s)*D[s] for s in D)
du=lambda e:d(e,Du,[q]); dv=lambda e:d(e,Dv,[Z,w])
# commutators: r, y, phi (all derivatives known), and rephrased for the products whose derivatives are known
ok=lambda e,n:print('%-86s %s'%(n,'OK' if sp.simplify(sp.expand(e))==0 else 'FAIL '+str(sp.simplify(e))))
Du2=dict(Du); Dv2=dict(Dv); qu,Zv,wv,fu=sp.symbols('q_u Z_v w_v f_u'); Du2.update({q:qu,f:fu}); Dv2.update({Z:Zv,w:wv}); U=lambda e:sum(sp.diff(e,s)*Du2[s] for s in Du2); V=lambda e:sum(sp.diff(e,s)*Dv2[s] for s in Dv2)
for n,s in (('r',r),('y',y),('phi',ph)): ok(U(Dv2[s])-V(Du2[s]),'integrability d_u d_v %s = d_v d_u %s'%(n,n))
m2=r*(1-y); ok(V(m2)-Z*w**2,'(2m)_v = w^2 Z'); ok(U(m2)+y*q*f**2,'(2m)_u = -y f^2 q')
P=w*w*Z; Q=y*f*f*q; ok(U(P)+V(Q),'closed energy form: d(w^2 Z dv - y f^2 q du)=0')
ok(U(P/r**2)-V(Q/r**2)-2*q*Z/r**3*((w+y*f)**2+f**2*w**2),'radial identity: d(r^-2(w^2 Z dv + y f^2 q du)) = 2qZ/r^3 [(w+yf)^2+f^2w^2] du dv')
# along r=const: r_v dv = q du, i.e. dv = q dt/(q Z) .. use dt = Z dv, du = y dt/q
T=lambda e:sp.simplify(V(e)/Z+U(e)*y/q); Psi=w/y; ok(T(r),'dt = Z dv = q du/y along r=const: dr/dt=0')
h=ph+Psi; n=sp.symbols('n'); hv=sp.expand(V(h)/Z)                       # n = r h_r = r h_v/r_v
ht=T(h); nn=r*V(h)/(y*Z); ok(U(h)-q/r*((1-y)/y)*Psi,'h_u = (q/r)(w/y) Psi, w=2m/r (Christodoulou equation)'); ok(ht-(y/r)*(nn+(1-y)/y*Psi),'dh/dt along r=const = (y/r)(n+(2m/r)/y Psi)')
ok(T(ph)-(y/r)*(Psi-f),'dphi/dt along r=const = (y/r)(Psi-f)'); ok(T(m2)-y**2*(Psi**2-f**2),'d(2m)/dt along r=const = y^2(Psi^2-f^2)')
nt=nn+(1-y)/y*Psi; ok(T(m2+r*y*Psi**2)-y**2*(-(Psi-f)**2+2*Psi*nt-Psi**2*(Psi**2-f**2)),'d(2m+r y Psi^2)/dt = y^2[-(Psi-f)^2+2 Psi n~ - Psi^2(Psi^2-f^2)]')
# D=int (1-y)Z/r dv along a cone: f e^D
ok(V(f)+Z/r*(w+(1-y)*f),'f_v = -(Z/r)(w+(1-y)f)')
