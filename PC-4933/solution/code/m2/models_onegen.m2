-- usage: M2 --script models_onegen.m2 n c k          (c = 0: the code without condensation, k is then ignored)
-- Base code (one qudit and one generator per cell, not CSS): L = R_n (A, B)^T, A = (1-x)(1-y), B = (1-z)(1-w), w = x y z^-1.
-- It is isotropic because Abar = (xy)^-1 A, Bbar = (zw)^-1 B and xy = zw.  S = R_n/(A,B); planons in the planes <x,z>, <x,w>, <y,z>, <y,w>.
-- p = (1-y)(1-w) is a planon of orientation <x,z>.  In every k-th of these planes (labelled by y) condense c p, c^2 = 0 mod n:
--     L' = (L \cap J^perp) + J,   J = span of c * (short string operators of p along x and z) in the planes y = 0 mod k.
-- S' need not be free over Z_n, and C can have mixed exponents: this is the sharpest test of the group structure at composite n.
-- (These codes were first computed by reviewer R4 with other programs, see reviews/R4_final_proof.md.)
load "safe.m2"
args = scriptCommandLine; n = value args#1; c = value args#2; k = if c == 0 then 1 else value args#3;
if (c*c) % n != 0 then error "need c^2 = 0 mod n";
R = laurent n; use R; t0 = cpuTime();
w = x*y*Z; symp = q -> matrix {{map(R^q,R^q,0), id_(R^q)}, {-id_(R^q), map(R^q,R^q,0)}};
bar = map(R, R, {R_1,R_0,R_3,R_2,R_5,R_4}); dag = m -> F0 transpose bar m;
sigma0 = F0 matrix{{(1-x)*(1-y)},{(1-z)*(1-w)}}; eps0 = F0(dag sigma0 * symp 1);
if eps0 * sigma0 != 0 then error "not isotropic";
pl = matrix{{(1-y)*(1-w)}};
-- p is a planon of orientation <x,z> of order n
for v in {x, z} do if not inside(F0((1-v)*pl), eps0) then error "p is not a planon";
for pe in toList factor n do if inside(F0((n//pe#0)*pl), eps0) then error "p does not have order n";
-- coarse graining y^k -> new variable y
coarse = M -> (
    blk := f -> (tot := mutableMatrix map(R^k, R^k, 0);
        scan(terms lift(f, ambient R), tm -> (e := first exponents tm; s := e#2 - e#3; rest := (leadCoefficient tm)_R * product({0,1,4,5}, j -> (R_j)^(e#j));
            scan(k, b -> (tgt := (b + s) % k; u := (b + s - tgt)//k; tot_(tgt, b) = tot_(tgt, b) + rest * (if u >= 0 then (R_2)^u else (R_3)^(-u))))));
        matrix tot);
    F0 matrix apply(numRows M, r -> apply(numColumns M, s -> blk M_(r,s))));
sigma = coarse sigma0; q = k; Jm = symp q; eps = F0(dag sigma * Jm);
if coarse eps0 != eps then error "coarse graining inconsistent";
sig2 = if c == 0 then sigma else (
    hops := apply({x, z}, v -> (h := F0((1-v)*pl) // eps0; if eps0*h != F0((1-v)*pl) then error "no string operator"; (coarse F0(c*h))_{0}));   -- column 0: the plane y = 0 mod k
    J := hc(hops#0, hops#1); if dag J * Jm * J != 0 then error "J not isotropic";
    hc(F0(sigma * F0 syz F0(dag J * Jm * sigma)), J));
sig2 = reduceGens(sig2, zeroCols(R, 2*q));
lag = isLagS sig2; css = all(numcols sig2, i -> inside(map(R^(2*q), R^1, apply(2*q, j -> {if j < q then sig2_(j,i) else 0_R})), sig2));
name = "onegen n=" | n | " c=" | c | " k=" | k | ": generators " | numcols sig2 | " on " | q | " qudits, LAG=" | toString lag | " CSS=" | toString css;
if not lag then (<< name << endl; exit 0);
rel0 = sectorsRel sig2; r = numgens target rel0;
-- shortcut: (1-x)(1-y^k) and (1-z)(1-w^k) kill S' (checked); all kernels are computed over the quotient ring
wk = x^k * y * Z^k; gensI = {(1-x)*(1-y), (1-z)*(1-wk)};
if not all(gensI, f -> inside(f * Id(R, r), rel0)) then error "I0 does not kill S";
A0 = ambient R / (ideal R + ideal apply(gensI, f -> lift(f, ambient R)));
rel = reduceGens(F0 map(A0^r, , entries sub(lift(rel0, ambient R), A0)), zeroCols(A0, r));
-- the subgroups T_a of the coarse lattice <x, y^k, z>:  <x,z>, <x,w^k>, <y^k,z>, <y^k, (x z^-1)^k>.  (x z^-1 = y^-1 w itself fixes the plane charges of the base code,
-- but not always those of the new code: S' has sectors that do not come from S, and x z^-1 can act on them with order k.)
planes = {{{1,0,0},{0,0,1}}, {{1,0,0},{0,1,-k}}, {{0,1,0},{0,0,1}}, {{0,1,0},{k,0,-k}}};
(inv, alp) = planeData(A0, planes); ans = invariantsStable(rel, inv, alp, n); fin = noFiniteOver(rel, n, R);
-- S' is free over Z_n if and only if S'[p] = (n/p) S' for every prime p | n  (Tor_1(S', Z/p) = S'[p]/(n/p)S')
free = all(toList factor n, pe -> inside(mod2((pe#0) * Id(A0, r), rel), hc((n//pe#0) * Id(A0, r), rel)));
<< name << ", S: generators " << r << " free over Z_n: " << free << ", FIN=" << fin << " PMOD=" << ans#0 << " UNI=" << ans#1;
if ans#0 and fin and ans#1 < infinity then (gC = groupTypeP(ans#2, n); gW = groupTypeP(ans#3, n); << "  C = " << show2 gC << "   W1 = " << show2 gW << "   iso: " << (gC == gW)) else << "  (certificate failed)";
<< "   (" << round(1, cpuTime() - t0) << " s)" << endl;
