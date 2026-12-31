"""Part (2),(3) of sec5_linear.py in multiprecision (theta1=theta2 suffers cancellation in double precision)."""
import mpmath as mp
mp.mp.dps = 50
def sym(k, al):
    a = -mp.sqrt(mp.pi)*mp.gamma(al-mp.mpf(1)/2)/mp.gamma(al)
    p = 2*mp.gamma(1-2*al)*mp.sin(mp.pi*al)*k**(2*al-1)
    q = 2*mp.sqrt(mp.pi)/mp.gamma(al)*(k/2)**(al-mp.mpf(1)/2)*mp.besselk(mp.mpf(1)/2-al, k)
    return a,p,q
def norm2(E):
    G = E.H*E; tr = mp.re(G[0,0]+G[1,1]); d = mp.re(G[0,0]*G[1,1]-G[0,1]*G[1,0]); return mp.sqrt((tr+mp.sqrt(max(tr*tr-4*d,0)))/2)
print("theta1=theta2=1: ||flow at original time t||_2 / (t n^(2al)), mean gap 3/n^2, k=n")
for al in (mp.mpf(1)/20, mp.mpf(1)/10, mp.mpf(1)/6):
    for t in (mp.mpf(1)/10, mp.mpf(1)):
        out=[]
        for e in (2,3,4,5,6,8,10):
            n = mp.mpf(10)**e; gap = 3/n**2; tau = t*gap**(-2*al); k = 3/n; a,p,q = sym(k,al)
            s2 = q*q-(p-a)**2; s = mp.sqrt(s2); n0 = p-a
            N = mp.matrix([[n0,-q],[q,-n0]]); E = mp.cosh(k*s*tau)*mp.eye(2)-1j*mp.sinh(k*s*tau)/s*N
            out.append(norm2(E)/(t*n**(2*al)))
        print(f" al={float(al):.3f} t={float(t):.1f}:", " ".join(mp.nstr(x,5) for x in out), "  limit 2*(kap-normalised) 2 p(1)=", mp.nstr(2*sym(mp.mpf(1),al)[1],6))
print("\nconserved form with cross term, A symmetric w.r.t. G; positive definite iff s^2<0")
for al in (mp.mpf(1)/10, mp.mpf(1)/6):
    for th in ((1,2),(1,mp.mpf('1.1')),(1,1)):
        for n in (10**2,10**4,10**6):
            t1,t2 = th; k = mp.mpf(3)/n; a,p,q = sym(k,al); c = -2*mp.mpf(t1)*t2/(t1+t2)*q/(p-a)
            A = mp.matrix([[t1*p,-t2*q],[t1*q,-t2*p+(t1+t2)*a]]); G = mp.matrix([[t1,c],[c,t2]]); S = G*A
            det = t1*t2-c*c; s2 = t1*t2*q*q-mp.mpf(t1+t2)**2*(p-a)**2/4
            print(f" al={float(al):.3f} th=({t1},{mp.nstr(t2,3)}) n={n:>8d}: |GA-(GA)^T|={mp.nstr(abs(S[0,1]-S[1,0])/abs(S[0,1]),3)}  det G={mp.nstr(det,5)}  sign(s^2)={int(mp.sign(s2))}")
