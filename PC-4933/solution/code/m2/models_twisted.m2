-- usage: M2 --script models_twisted.m2 model n c "spec" k
--   model: aniso | xcube;  spec: one letter per orientation out of {0,d,e,b}  (aniso: 2 letters, planes yz, xz; xcube: 3 letters, yz, xz, xy)
-- Start from the Z_n code L of the model.  In every k-th plane of orientation a condense c*q_a, where q_a = d_a (electric dipole planon),
-- e_a (magnetic dipole planon) or b_a = d_a + e_a, and c^2 = 0 mod n, so that all condensed string operators commute.  New code:
--     L' = (L \cap J^perp) + J,   J = span of the short string operators of the condensed planons.
-- Letter b gives a non-CSS ("twisted") Pauli code.
-- Everything (LAG, S = Ext^1(P/L',R_n), S_a, K_a, C, W_1) is computed from the new stabilizer map alone, with safe.m2 only.
-- Shortcut: if the products (1-g)(1-h), g and h in different coordinate directions of the planes, kill S (checked), all kernels are
-- computed over the quotient ring by these products.
load "safe.m2"
args = scriptCommandLine;
model = args#1; n = value args#2; c = value args#3; spec = args#4; k = value args#5;
if (c*c) % n != 0 then error "need c^2 = 0 mod n";
R = laurent n; use R; t0 = cpuTime();
tick = s -> (stderr << "   [" << round(1, cpuTime() - t0) << " s] " << s << endl << flush);
v = {x, y, z};
bar = map(R, R, {R_1,R_0,R_3,R_2,R_5,R_4});
dag = m -> F0 transpose bar m;
if model == "aniso" then (
    sigma0 = F0 transpose matrix{{0,0,-(1-z),(1-x)*(1-y)},{-(1-X)*(1-Y),-(1-Z),0,0}};
    oris = {0,1};
    el = a -> {{1 - v#a},{0_R}}; ma = a -> {{0_R},{1 - v#a}}      -- the two excitations are lineons along z; (1-v_a) makes planons
) else (
    sigma0 = F0 transpose matrix{{0,0,0, 0,-(1-y),(1-z)}, {0,0,0, -(1-x),0,(1-z)}, {-(1-Y)*(1-Z),-(1-Z)*(1-X),-(1-X)*(1-Y), 0,0,0}};
    oris = {0,1,2};
    el = a -> {{0_R},{0_R},{1 - v#a}};
    -- lineons: e_1 moves along y, e_2 along x, e_1+e_2 along z;  ma a = (lineon that moves inside the planes a) times (1 - v_a)
    ma = a -> {{{1 - x},{0_R},{0_R}}, {{0_R},{1 - y},{0_R}}, {{1 - z},{0_R},{0_R}}}#a);
q0 = numgens target sigma0 // 2; m0 = numcols sigma0;
symp = q -> matrix {{map(R^q,R^q,0), id_(R^q)}, {-id_(R^q), map(R^q,R^q,0)}};
-- coarse graining by k in all directions listed in dirs: x_i^k becomes the new variable x_i
coarse1 = (M, i) -> ( -- multiplication by a Laurent polynomial on the basis 1, x_i, .., x_i^(k-1)
    blk := f -> (tot := mutableMatrix map(R^k, R^k, 0);
        F := lift(f, ambient R);
        scan(terms F, tm -> (e := first exponents tm; co := (leadCoefficient tm); s := e#(2*i) - e#(2*i+1);
            rest := co_R * product(6, j -> if j == 2*i or j == 2*i+1 then 1_R else (R_j)^(e#j));
            scan(k, b -> (tgt := (b + s) % k; w := (b + s - tgt) // k;
                tot_(tgt, b) = tot_(tgt, b) + rest * (if w >= 0 then (R_(2*i))^w else (R_(2*i+1))^(-w))))));
        matrix tot);
    F0 matrix apply(numRows M, r -> apply(numColumns M, s -> blk M_(r,s))));
letters = apply(#oris, i -> spec#i);
dirs = select(oris, a -> letters#a != "0");
coarse = M -> (for i in dirs do M = coarse1(M, i); M);
-- symplectic form is compatible with coarse graining only blockwise: keep the order (all X parts, then all Z parts)
sigma = coarse sigma0; q = numgens target sigma // 2; Jm = symp q;
eps = F0(dag sigma * Jm); eps0 = F0(dag sigma0 * symp q0);
if coarse eps0 != eps then error "coarse graining inconsistent";
-- the planons d_a, e_a generate Z_n x Z_n in S: (n/p)(i d_a + j e_a) is not a local excitation for (i,j) != (0,0) mod p
for a in dirs do for pe in toList factor n do (p := pe#0; for i from 0 to p-1 do for j from 0 to p-1 do if (i,j) != (0,0) then
    if inside(map(R^m0, R^1, (n//p)*(i*el a + j*ma a)), eps0) then error("trivial planon for orientation " | toString a));
hops = {};
for a in dirs do (
    l := letters#a;
    qa := map(R^m0, R^1, if l == "d" then el a else if l == "e" then ma a else el a + ma a);
    for b in {0,1,2} do if b != a then (
        h := ((1 - v#b)*qa) // eps0;            -- short string operator moving q_a by v_b
        if eps0*h != (1 - v#b)*qa then error("no string operator for orientation " | toString a);
        H := coarse F0(c*h);                    -- columns: translates by v_i^j, i in dirs, 0 <= j < k
        -- keep the planes x_a = 0 mod k only, all in-plane translates
        cols := select(numcols H, j -> (digits := j; pos := position(dirs, i -> i == a); s := #dirs; ((digits // k^(s-1-pos)) % k) == 0));
        hops = append(hops, H_cols)));
tick "string operators";
none = zeroCols(R, 2*q);
sig2 = if #hops == 0 then sigma else (
    Jg := F0 fold((p, r) -> p | r, hops);
    if dag Jg * Jm * Jg != 0 then error "J not isotropic";
    Kj := F0 syz F0(dag Jg * Jm * sigma);        -- L \cap J^perp = sigma(ker)
    hc(F0(sigma*Kj), Jg));
sig2 = reduceGens(sig2, none);
tick("L' has " | numcols sig2 | " generators on " | q | " qudits per cell");
lag = isLagS sig2; tick("LAG=" | toString lag);
css = all(numcols sig2, i -> inside(map(R^(2*q), R^1, apply(2*q, j -> {if j < q then sig2_(j,i) else 0_R})), sig2)); tick("CSS=" | toString css);
name = model | " c=" | c | " spec=" | spec | " k=" | k | (if css then " (CSS)" else " (not CSS)");
if not lag then (<< name << "  n=" << n << "  LAG=false   (" << round(1, cpuTime() - t0) << " s)" << endl; exit 0);
d2 = F0 syz sig2; tick("ker sigma: " | numcols d2); d2 = reduceGens(d2, zeroCols(R, numcols sig2)); tick("ker sigma: reduced to " | numcols d2);
sT = F0 transpose sig2;
G = F0 syz F0 transpose d2; tick("ker d2^T: " | numcols G);
gensI = if model == "aniso" then {(1-x)*(1-y), 1-z} else {(1-x)*(1-y), (1-y)*(1-z), (1-z)*(1-x)};
killed = all(gensI, f -> inside(f*G, sT)); tick("I0 S = 0: " | toString killed);
if not killed then error "I0 does not kill S";
G = reduceGens(G, sT); tick("S: " | numcols G | " generators");
rel0 = mod2(G, sT); tick("S: " | numcols rel0 | " relations");
A0 = ambient R / (ideal R + ideal apply(gensI, f -> lift(f, ambient R)));
use R;
rel = F0 map(A0^(numcols G), , entries sub(lift(rel0, ambient R), A0));
rel = reduceGens(rel, zeroCols(A0, numcols G)); tick("S over the quotient ring: " | numcols rel | " relations");
ord = min select(toList(1..n), m -> n % m == 0 and inside(m * Id(A0, numcols G), rel));
vv = {A0_0, A0_2, A0_4};
oth = a -> select({0,1,2}, b -> b != a);
-- T_a is generated by v_b, b != a.  alpha_a = product over the other orientations b of (1 - v_a): v_a lies in T_b and is transverse to a
inv = apply(oris, a -> apply(oth a, b -> 1 - vv#b));
alp = apply(oris, a -> toList(#oris - 1 : 1 - vv#a));
ans = invariantsOf(rel, inv, alp, n); tick("PMOD=" | toString ans#0 | " TRIV=" | toString ans#1);
fin = noFiniteOver(rel, n, R); tick("FIN=" | toString fin);
<< name << " exponent(S)=" << ord << "  n=" << n << "  LAG=" << lag << " FIN=" << fin << " PMOD=" << ans#0 << " TRIV=" << ans#1;
if ans#0 and ans#1 and fin then (
    gC = groupTypeP(ans#2, n); gW = groupTypeP(ans#3, n);
    << "  C = " << show2 gC << "   W1 = " << show2 gW << "   iso: " << (gC == gW)
) else << "  (certificate failed)";
<< "   (" << round(1, cpuTime() - t0) << " s)" << endl;
