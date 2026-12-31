# Proposition 6.1(a): scattering coefficients alpha_n of the ball B_s for the plane wave (eps>0): alpha_n = -(lam d_n(s) J - eps s J')/(lam d_n(s) H - eps s H'), J=b_n(eps s), H=h_n(eps s).
# Checks the asymptotics  alpha_n * H/J -> -(lam-1)/(lam+1)  (lam != 1),   alpha_n * H/J * 4 n^2/s^2 -> -(eps^2-1)  (lam = 1).
import mpmath as mp
mp.mp.dps=60
def b(d,n,x): return mp.besselj(n,x) if d==2 else mp.sqrt(mp.pi/(2*x))*mp.besselj(n+mp.mpf(1)/2,x)
def h(d,n,x): return mp.hankel1(n,x) if d==2 else mp.sqrt(mp.pi/(2*x))*mp.hankel1(n+mp.mpf(1)/2,x)
def D(f,d,n,x): return n*f(d,n,x)/x-f(d,n+1,x)            # derivative, valid for J,H in d=2 and j,h in d=3
def ratio(d,n,s,eps,lam):
    dn=s*D(b,d,n,s)/b(d,n,s); x=eps*s; J,H,Jp,Hp=b(d,n,x),h(d,n,x),D(b,d,n,x),D(h,d,n,x)
    return -(lam*dn*J-x*Jp)/(lam*dn*H-x*Hp)*H/J
for d in (2,3):
    for s,eps,lam in ((mp.mpf('3.3'),mp.mpf('0.7'),mp.mpf('0.4')),(mp.mpf('2.1'),mp.mpf('1.8'),mp.mpf('2.5'))):
        print('d=%d lam=%s eps=%s: '%(d,mp.nstr(lam,3),mp.nstr(eps,3)),[mp.nstr(mp.re(ratio(d,n,s,eps,lam)),7) for n in (20,80,320)],' limit',mp.nstr(-(lam-1)/(lam+1),7))
    for s,eps in ((mp.mpf('3.3'),mp.mpf('0.7')),(mp.mpf('2.1'),mp.mpf('1.8'))):
        print('d=%d lam=1 eps=%s: '%(d,mp.nstr(eps,3)),[mp.nstr(mp.re(ratio(d,n,s,eps,mp.mpf(1)))*4*n*n/s**2,7) for n in (20,80,320)],' limit',mp.nstr(-(eps**2-1),7))
