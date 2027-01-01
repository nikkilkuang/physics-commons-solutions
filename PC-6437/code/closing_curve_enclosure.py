"""Rigorous enclosure (interval arithmetic, mpmath.iv) of the closing curve of Section 3.4, in units of eps.
With s = -z:  r'' = chi(s)(1+r'^2)/r,  r(4.7) = 1, r'(4.7) = 0,  chi = e^{-1/x}/(e^{-1/x}+e^{-1/(1-x)}), x = (s-4.7)/0.6, chi = 0 for s <= 4.7, chi = 1 for s >= 5.3 (exact catenoid), up to r = 10;
then the arc with centre (a_1,z_c) and radius a_1, then the flat top.
Method on [4.7,5.3]: chi is increasing, r and p = r' are nondecreasing.  If r in [rm,rp], p in [pm,pp] at s, then on [s,s+h]
   p <= P, where P > pp is any number with  pp + h chi(s+h)(1+P^2)/rm <= P;   hence  r <= rp + h P,   p >= pm + (.)chi(s)(1+pm^2)/(rp+hP),   r >= rm + (.)pm.
This gives the enclosures at s+h.  All operations are interval operations, so rounding errors are included.   Usage: python3 closing_curve_enclosure.py [number of steps]"""
import sys, time
from mpmath import iv
iv.dps = 20
t0 = time.time(); n = int(sys.argv[1]) if len(sys.argv) > 1 else 24000
I = iv.mpf; one = I(1); lo = lambda x: I(x.a); hi = lambda x: I(x.b)
A = I(47)/10; h = I(6)/(10*n)                       # interval of length 0.6
def chi(i):
    if i <= 0: return I(0)
    if i >= n: return I(1)
    x = I(i)/n; return 1/(1+iv.exp(1/x-1/(1-x)))
rm = rp = one; pm = pp = I(0); c0 = I(0); star = None; ok = True
def test(name, cond):
    global ok
    ok = ok and bool(cond); print(("PASS  " if cond else "FAIL  ")+name)
for i in range(n):
    c1 = chi(i+1); P = hi(pp+2*h*hi(c1)*(1+pp*pp)/rm+I('1e-15'))
    pn = hi(pp+h*c1*(1+P*P)/rm)
    if not pn.b <= P.b: raise SystemExit("a priori bound failed")
    R = hi(rp+h*P)
    pm, rm = lo(pm+h*c0*(1+pm*pm)/R), lo(rm+h*pm)
    rp, pp, c0 = R, pn, c1
    if star is None and (-rp+(A+(i+1)*h)*pm).a > 0:  # -r+s r' is nondecreasing in s; it is positive from here on
        star = (i+1, hi(-(1-c1)/(rp*iv.sqrt(1+pp*pp))))
s = I(53)/10; r = I([rm.a, rp.b]); p = I([pm.a, pp.b])
print("steps", n, " time %.1f s" % (time.time()-t0)); print("r(5.3) in", r, "  r'(5.3) in", p)
ash = lambda x: iv.log(x+iv.sqrt(x*x+1)); ach = lambda x: iv.log(x+iv.sqrt(x*x-1))
c = r/iv.sqrt(1+p*p); s1 = s+c*(ach(10/c)-ash(p))    # catenoid r = c cosh((s-s_0)/c), sinh((5.3-s_0)/c) = p
S0 = -c/10; C0 = iv.sqrt(1-S0*S0); a1 = 10/(1+S0); zc = -s1+a1*C0; m = C0/(1+S0)
for name, v in (("z_1", -s1), ("beta at the start of the arc", S0), ("a_1", a1), ("z_c", zc), ("largest slope of a ray", m)): print("%-30s in" % name, v)
test("|z_1+8.00| < 0.01, |a_1-11.12| < 0.01, |z_c-3.06| < 0.01", max(abs(-s1+8).b, abs(a1-I('11.12')).b, abs(zc-I('3.06')).b) < 0.01)
test("beta > -0.11", S0.a > -0.11); test("slope <= 1.11", m.b < I('1.11').a)
test("rays: r >= 0.9|z|+2.7 for z <= 0", (1/m).a > 0.9 and (zc/m).a > 2.7)
print("<x,n_O> > 0 for s >= 4.7+0.6*%d/%d;  before that H_O <= %s" % (star[0], n, star[1].b))
test("H_O < -0.005 where <x,n_O> <= 0 on part 1 (chi, r, r' are nondecreasing, so the bound at the last such point suffices)", star[1].b < -0.005)
# on the arc x = (a_1(1+S), z_c-a_1 cos t), n_O = (S,-cos t), S = sin t, so <x,n_O> = a_1(1+S)-z_c cos t; its derivative a_1 cos t+z_c sin t is > 0 at the start and changes sign once: minimum at an end
test("<x,n_O> > 0 on the arc and on the flat top", (a1*(1+S0)-zc*C0).a > 0 and (a1*C0+zc*S0).a > 0 and zc.a > 0)
test("the arc stays above z = -9", (zc-a1).a > -9)
print("ALL PASS" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
