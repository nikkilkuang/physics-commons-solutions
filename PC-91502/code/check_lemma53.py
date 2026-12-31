# Lemma 5.3 (matched triples are isolated): numerical test of its key inequality on the 70 known matched triples, with the true Bessel branches sigma_m(lambda,C).
#  d=2: dPsi_{m2}/dC < psi_C(x2) < psi_C(x3) < dPsi_{m3}/dC,   d=3: dPsi_{m2}/dC > H_C(s2) > H_C(s3) > dPsi_{m3}/dC;  signs of psi', H' at the three radii; d sigma_m/dC > 0.
# Also sympy: Psi_C, and the coefficients of the polynomial whose positive roots are the solutions of H(s)=h (at most 3 sign changes).
import mpmath as mp, sympy as sp, os
mp.mp.dps=40
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b0=lambda d,s: mp.besselj(0,s) if d==2 else mp.sin(s)/s
b1=lambda d,s: mp.besselj(1,s) if d==2 else (mp.sin(s)-s*mp.cos(s))/s**2
d1=lambda d,s: s*b0(d,s)/b1(d,s)-(d-1)
w=lambda d,s,C: d*s**d/(s**d+C)-(d-1)
Psi=lambda d,s,l,C: mp.log(s)+(2/(s**2+C)-(1-l)/s**2)/l**2 if d==2 else 1/s-(3/(s**3+C)-2*(1-l)/s**3)/l**2
def sigma(d,s0,l,C): return mp.findroot(lambda s: l*d1(d,s)-w(d,s,C),s0)
for d in (2,3):
    rows=[r.split() for r in open(root+'/data/btriples_d%d.txt'%d)]; bad=0; gap=mp.inf; res=0
    for r in rows:
        l,C=mp.mpf(r[4]),mp.mpf(r[5]); h=mp.mpf('1e-9')*C
        S=[sigma(d,mp.mpf(x),l,C) for x in r[6:9]]; res=max(res,abs(Psi(d,S[0],l,C)-Psi(d,S[1],l,C)),abs(Psi(d,S[1],l,C)-Psi(d,S[2],l,C)))
        dS=[(sigma(d,s,l,C+h)-sigma(d,s,l,C-h))/(2*h) for s in S]
        dP=[(Psi(d,sigma(d,s,l,C+h),l,C+h)-Psi(d,sigma(d,s,l,C-h),l,C-h))/(2*h) for s in S]
        Ps=[mp.diff(lambda t:Psi(d,t,l,C),s) for s in S]                                        # derivative in s
        Pc=[(-2 if d==2 else 3)/(l**2*(s**d+C)**2) for s in S]
        sg=(1,-1,1) if d==2 else (-1,1,-1); e=1 if d==2 else -1
        ok=all(x>0 for x in dS) and all(mp.sign(a)==b for a,b in zip(Ps,sg)) and e*dP[1]<e*Pc[1]<e*Pc[2]<e*dP[2]
        bad+=not ok; gap=min(gap,abs(dP[1]-dP[2])/(abs(dP[1])+abs(dP[2])))
    print('d=%d: %d triples, violations %d, smallest relative gap of dPsi/dC at r2,r3: %s, largest |Psi_i-Psi_j| %s'%(d,len(rows),bad,mp.nstr(gap,4),mp.nstr(res,3)))
s,C,l,h=sp.symbols('s C lambda h',positive=True)
H=1/s-(3/(s**3+C)-2*(1-l)/s**3)/l**2
print('H_C - 3/(lambda^2(s^3+C)^2) =',sp.simplify(sp.diff(H,C)-3/(l**2*(s**3+C)**2)),'; psi_C + 2/(lambda^2(x+C)^2) =',sp.simplify(sp.diff((2/(s+C)-(1-l)/s)/l**2,C)+2/(l**2*(s+C)**2)))
P=sp.Poly(sp.expand(sp.simplify((h-H)*l**2*s**3*(s**3+C))),s); print('lambda^2 s^3(s^3+C)(h-H): powers and coefficients',[(m[0],sp.factor(c)) for m,c in P.terms()])
H0=sp.simplify(H.subs(C,0)); print('C=0, d=3: H =',sp.factor(H0),' zeros of H\' for lambda=1/3:',sp.solve(sp.diff(H0.subs(l,sp.Rational(1,3)),s),s))
