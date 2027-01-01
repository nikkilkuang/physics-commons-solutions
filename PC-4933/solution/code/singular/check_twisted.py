"""Program 3: C and W_1 of the twisted codes, independent of Program 2 (own string operators, Singular instead of Macaulay2).

usage: check_twisted.py model n c spec k      model = aniso | xcube;  spec = one letter of {0,d,e,b} per orientation (aniso: x,y; xcube: x,y,z)
In every k-th plane of an orientation a with a letter, the planon c*q_a is condensed: q_a = d_a (electric), e_a (magnetic), b: d_a + e_a.
Conventions: Pauli operator p = (p_X | p_Z) in R^(2q), R = Z_n[x^+-,y^+-,z^+-]; syndrome eps(p) = conj(sigma_X)^T p_Z - conj(sigma_Z)^T p_X.
The string operators h[a][b] (moving q_a by v_b) are written down by hand below.  Checked: their syndromes are (1-v_b) q_a;  d_a and e_a generate
Z_n x Z_n modulo local excitations.  Everything else (L cap J^perp, L' = L'^perp, S = Ext^1(P/L',R), S_a, K_a, C, W_1) is done in Singular over Z_n.
"""
import itertools, os, shutil, subprocess, sys, tempfile

# --- Laurent polynomials: dict {(i,j,k): coefficient}
def P(*terms):                       # P((c,(i,j,k)), ...)
    d = {}
    for c, e in terms: d[e] = d.get(e, 0) + c
    return {e: c for e, c in d.items() if c}
def add(f, g): return P(*[(c, e) for e, c in f.items()], *[(c, e) for e, c in g.items()])
def mul(f, g): return P(*[(c*d, tuple(a+b for a, b in zip(e, h))) for e, c in f.items() for h, d in g.items()])
def scal(s, f): return P(*[(s*c, e) for e, c in f.items()])
def conj(f): return {tuple(-a for a in e): c for e, c in f.items()}
def modn(f, n): return {e: c % n for e, c in f.items() if c % n}
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
one, zero = P((1, (0, 0, 0))), {}
def m(*e): return P((1, tuple(e)))
def om(i): return P((1, (0, 0, 0)), (-1, E[i]))                          # 1 - v_i
def omi(i): return conj(om(i))                                           # 1 - v_i^-1
neg = lambda f: scal(-1, f)

def model_data(model):
    """sigma (list of columns), number q of qudits, string operators h[letter][a][b] and planons q_a[letter][a] (syndrome vectors)"""
    vec = lambda q, **kw: [kw.get(f"X{i+1}", zero) for i in range(q)] + [kw.get(f"Z{i+1}", zero) for i in range(q)]
    if model == "aniso":
        q = 2
        sigma = [vec(q, Z1=neg(om(2)), Z2=mul(om(0), om(1))), vec(q, X1=neg(mul(omi(0), omi(1))), X2=neg(omi(2)))]
        h = {"d": {}, "e": {}}; pl = {"d": {}, "e": {}}
        for a in (0, 1):
            b = 1 - a
            h["d"][a] = {b: vec(q, X2=scal(-1, m(1, 1, 0))), 2: vec(q, X1=mul(scal(-1, m(0, 0, 1)), om(a)))}; pl["d"][a] = [om(a), zero]
            h["e"][a] = {b: vec(q, Z1=neg(one)), 2: vec(q, Z2=neg(om(a)))}; pl["e"][a] = [zero, om(a)]
        return sigma, q, h, pl, 2
    q = 3
    sigma = [vec(q, Z2=neg(om(1)), Z3=om(2)), vec(q, Z1=neg(om(0)), Z3=om(2)),
             vec(q, X1=neg(mul(omi(1), omi(2))), X2=neg(mul(omi(2), omi(0))), X3=neg(mul(omi(0), omi(1))))]
    h = {"d": {}, "e": {}}; pl = {"d": {}, "e": {}}
    for a in range(3):
        h["d"][a] = {b: vec(q, **{f"Z{3-a-b+1}": neg(one)}) for b in range(3) if b != a}; pl["d"][a] = [zero, zero, om(a)]
    x, y, z = m(1, 0, 0), m(0, 1, 0), m(0, 0, 1)
    # lineons: e_1 moves along y, e_2 along x, e_1+e_2 along z
    pl["e"][0] = [om(0), zero, zero]; pl["e"][1] = [zero, om(1), zero]; pl["e"][2] = [zero, om(2), zero]
    h["e"][0] = {1: vec(q, X2=neg(mul(y, om(0)))), 2: vec(q, X3=mul(z, om(0)), X1=mul(x, om(2)))}
    h["e"][1] = {0: vec(q, X1=neg(mul(x, om(1)))), 2: vec(q, X3=mul(z, om(1)), X2=mul(y, om(2)))}
    h["e"][2] = {0: vec(q, X1=neg(mul(x, om(2)))), 1: vec(q, X3=mul(z, om(1)), X2=mul(y, om(2)))}
    return sigma, q, h, pl, 3

def syndrome(sigma, q, p):
    out = []
    for s in sigma:
        f = zero
        for i in range(q): f = add(f, add(mul(conj(s[i]), p[q+i]), neg(mul(conj(s[q+i]), p[i]))))
        out.append(f)
    return out

# --- coarse graining: x_i^k becomes x_i for i in dirs; a component becomes k^#dirs components
def coarse_vec(vec, shift, dirs, k):
    """column vec * v^shift written in the new basis"""
    boxes = list(itertools.product(*[range(k) if i in dirs else range(1) for i in range(3)]))
    out = [zero]*(len(vec)*len(boxes))
    for i, f in enumerate(vec):
        for e, c in f.items():
            w = [e[j]+shift[j] for j in range(3)]
            r = tuple(w[j] % k if j in dirs else 0 for j in range(3)); d = tuple((w[j]-r[j])//k if j in dirs else w[j] for j in range(3))
            pos = i*len(boxes) + boxes.index(r); out[pos] = add(out[pos], P((c, d)))
    return out

def s_poly(f):
    if not f: return "0"
    names = [("x", "X"), ("y", "Y"), ("z", "Z")]
    return "+".join("*".join([str(c)] + [f"{names[j][0 if e[j] > 0 else 1]}^{abs(e[j])}" for j in range(3) if e[j]]) for e, c in sorted(f.items()))
def s_mod(cols, n): return ",".join("[" + ",".join(s_poly(modn(f, n)) for f in c) + "]" for c in cols)

SING = r'''
option(noredefine);
ring R = (ZZ/%(n)d),(x,X,y,Y,z,Z),dp;
ideal I = x*X-1, y*Y-1, z*Z-1;  int n = %(n)d;  int Q = %(Q)d;
proc F(int r) { return(module(I*freemodule(r))); }
proc bar(def A) { map f = R,X,x,Y,y,Z,z; return(f(A)); }
proc ins(module A, module G) { return(size(reduce(A,G)) == 0); }                 // G a standard basis
proc ker(matrix A, module B) { return(modulo(module(A), B + F(nrows(A)))); }     // { v : A v in B }
proc red(module A, module B, int r) {                                            // columns of A generating A+B mod B (greedy; verified)
  module BB = B + F(r); module keep; module G = std(BB); module todo = simplify(reduce(A,G),2); int i, b;
  while (size(todo) > 0) { b = 1; for (i=2; i<=ncols(todo); i++) { if (size(todo[i]) < size(todo[b])) { b = i; } }
    keep = keep + module(todo[b]); G = std(keep + BB); todo = simplify(reduce(todo,G),2); }
  if (not ins(A, std(keep+BB))) { ERROR("red failed"); }
  return(simplify(keep,2)); }
proc hcat(matrix A, matrix B) { return(matrix(module(A)+module(B), nrows(A), ncols(A)+ncols(B))); }
proc shv(vector v, int s, int r) { vector w = 0; int i; for (i=1; i<=r; i++) { w = w + v[i]*gen(i+s); } return(w); }                   // shift of components
matrix J[2*Q][2*Q]; int i, j; for (i=1; i<=Q; i++) { J[i,Q+i] = 1; J[Q+i,i] = -1; }
module sig0 = %(sig)s;  module hop = %(hop)s;
module eps0 = %(eps0)s;  module loc = std(eps0 + F(%(m0)d));  module tri = %(tri)s;                      // on the original lattice: local excitations; (n/p)(i d_a + j e_a)
for (i=1; i<=ncols(tri); i++) { if (size(tri[i]) > 0 and size(reduce(tri[i], loc)) == 0) { ERROR("trivial planon"); } }
matrix S0 = matrix(sig0, 2*Q, %(ns)d);
module L1;
if (size(hop) > 0) { matrix H = matrix(hop, 2*Q, %(nh)d); matrix com = transpose(bar(H))*J*H;
  if (not ins(module(com), std(F(ncols(H))))) { ERROR("J not isotropic"); }
  module K0 = ker(transpose(bar(H))*J*S0, 0*freemodule(ncols(H)));
  L1 = module(S0*matrix(K0, ncols(S0), ncols(K0))) + hop; } else { L1 = sig0; }
L1 = red(L1, module(0*gen(2*Q)), 2*Q); int mm = ncols(L1); matrix L = matrix(L1, 2*Q, mm);
module stL = std(L1 + F(2*Q));
matrix eps = transpose(bar(L))*J;
int lag = ins(module(eps*L), std(F(mm))) and ins(ker(eps, 0*freemodule(mm)), stL);
module LX; for (i=1; i<=mm; i++) { vector w = 0; for (j=1; j<=Q; j++) { w = w + L[j,i]*gen(j); } LX = LX + module(w); kill w; }
int css = ins(LX, stL);
print("LAG=" + string(lag) + " CSS=" + string(css) + " generators=" + string(mm));
if (lag) {
  matrix LT = transpose(L); module sT = module(LT);
  module d2 = red(ker(L, 0*freemodule(2*Q)), module(0*gen(mm)), mm); 
  matrix D2T = transpose(matrix(d2, mm, ncols(d2)));
  module G = red(ker(D2T, 0*freemodule(ncols(d2))), sT, mm); int r = ncols(G);
  module rel = red(ker(matrix(G, mm, r), sT), module(0*gen(r)), r) + F(r);
  print("S: generators=" + string(r));
  proc grp(module N0, int r) {                    // type of the finite group R^r/(N0 + I F), via dim over F_p of M/(pM + (0:p^i))
    string out = ""; int ee = n; int p = 2; int a, i, k; intvec ds; module Ni; string st;
    while (ee > 1) { if (ee %% p == 0) { k = 0; while (ee %% p == 0) { ee = ee div p; k++; } ds = 0;
        for (i=0; i<k; i++) { if (i == 0) { Ni = N0 + F(r); } else { Ni = N0 + F(r) + ker(matrix(p^i*freemodule(r)), N0); }
          st = string(matrix(Ni, r, ncols(Ni))); a = ncols(Ni);
          ring B = p,(x,X,y,Y,z,Z),dp; execute("matrix N[" + string(r) + "][" + string(a) + "] = " + st + ";");
          ds[i+1] = vdim(std(module(N))); setring R; kill B; if (ds[i+1] < 0) { ERROR("infinite"); } }
        ds[k+1] = 0; for (i=1; i<=k; i++) { if (ds[i] > ds[i+1]) { out = out + " Z_" + string(p^i) + "^" + string(ds[i]-ds[i+1]); } } }
      p++; }
    if (out == "") { out = " 0"; } return(out); }
  list v = x, y, z; int na = %(na)d;  int a, b, c; module sum = rel; list K; module cap; matrix Id = matrix(freemodule(r));
  int triv = 1;
  for (a=1; a<=na; a++) {
    matrix two[2*r][r]; c = 0;
    for (b=1; b<=3; b++) { if (b != a) { for (i=1; i<=r; i++) { two[c*r+i,i] = 1 - v[b]; } c++; } }
    module rr = rel; for (i=1; i<=ncols(rel); i++) { rr = rr + module(shv(rel[i], r, r)); }
    sum = sum + ker(two, rr); kill two, rr;
    // alpha_a = product over the other orientations of (1 - v_a): v_a lies in T_b and is transverse to a
    module Ka = rel; for (b=1; b<na; b++) { Ka = ker(matrix((1 - v[a])*freemodule(r)), Ka) + rel; }
    for (b=1; b<=3; b++) { if (b != a) { if (not ins(module((1 - v[b])*freemodule(r)), std(Ka))) { triv = 0; } } }
    K[a] = Ka; if (a == 1) { cap = Ka; } else { module kk = ker(matrix(cap, r, ncols(cap)), Ka); cap = module(matrix(cap, r, ncols(cap))*matrix(kk, ncols(cap), ncols(kk))) + rel; kill kk; }
    kill Ka; }
  int pm = ins(cap, std(rel));
  module Cm; for (a=1; a<=na; a++) { for (i=1; i<=ncols(K[a]); i++) { Cm = Cm + module(shv(K[a][i], (a-1)*r, r)); } }
  for (i=1; i<=r; i++) { vector w = 0; for (a=1; a<=na; a++) { w = w + gen((a-1)*r+i); } Cm = Cm + module(w); kill w; }
  print("PMOD=" + string(pm) + " TRIV=" + string(triv) + "  C =" + grp(Cm, na*r) + "   W1 =" + grp(sum, r));
}
quit;
'''

def main():
    model, n, c, spec, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    assert (c*c) % n == 0
    sigma, q, h, pl, na = model_data(model)
    for let in "de":                                                       # check the string operators
        for a in h[let]:
            for b, op in h[let][a].items():
                assert syndrome(sigma, q, op) == [mul(om(b), f) for f in pl[let][a]], (let, a, b)
    dirs = [a for a in range(na) if spec[a] != "0"]
    boxes = list(itertools.product(*[range(k) if i in dirs else range(1) for i in range(3)]))
    sig = [coarse_vec(s, bx, dirs, k) for s in sigma for bx in boxes]
    hop = []
    for a in dirs:
        lets = {"d": "d", "e": "e", "b": "de"}[spec[a]]
        for b in range(3):
            if b == a: continue
            op = [zero]*(2*q)
            for let in lets: op = [add(f, g) for f, g in zip(op, h[let][a][b])]
            hop += [coarse_vec([scal(c, f) for f in op], bx, dirs, k) for bx in boxes if bx[a] == 0]     # only the planes v_a = 0 mod k
    eps0 = [syndrome(sigma, q, [one if i == j else zero for i in range(2*q)]) for j in range(2*q)]
    tri = [[scal(n//p, add(scal(i, f), scal(j, g))) for f, g in zip(pl["d"][a], pl["e"][a])]
           for a in dirs for p in range(2, n+1) if n % p == 0 and all(p % r for r in range(2, p)) for i in range(p) for j in range(p) if i or j]
    prog = SING % dict(eps0=s_mod(eps0, n), m0=len(sigma), tri=s_mod(tri, n) if tri else "0*gen(1)", n=n, Q=q*len(boxes), sig=s_mod(sig, n), hop=s_mod(hop, n) if hop else "0*gen(1)", ns=len(sig), nh=max(1, len(hop)), na=na)
    exe = os.environ.get("SINGULAR") or shutil.which("Singular") or os.path.expanduser("~/.local/lib/python3.12/site-packages/sage_wheels/bin/Singular")
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as f: f.write(prog)
    res = subprocess.run([exe, "-q", "--no-rc", f.name], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    os.unlink(f.name)
    print(f"{model} n={n} c={c} spec={spec} k={k}: " + " ".join(res.stdout.split("\n")).strip(), flush=True)
    if res.returncode or "?" in res.stdout or res.stderr.strip(): print(res.stderr.strip()); sys.exit(1)

if __name__ == "__main__":
    main()
