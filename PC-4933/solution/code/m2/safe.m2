-- safe.m2 : linear algebra over R = ZZ[vars]/(n, ...) with Groebner bases, syzygies and reduction only.
-- Why: in Macaulay2 1.26.11 `mingens` and `trim` can return a set that does not generate, for inhomogeneous input
-- over rings built as ZZ[..]/(n,..), n prime or composite (see bug_mingens.m2).  Nothing in this file calls them.  (`syz` calls `mingens` for homogeneous
-- input only, Core/matrix2.m2; the rings used here are not homogeneous, so this branch is never reached.)
-- A module M is given by a relation matrix rel (r rows): M = R^r/im(rel).
-- A submodule of M is given by a matrix of generators (r rows).  Degrees are always forgotten.
F0 = m -> map((ring m)^(numgens target m), , entries m)
zeroCols = (R, r) -> map(R^r, R^0, 0)
hc = (A, B) -> if numcols A == 0 then F0 B else if numcols B == 0 then F0 A else F0(F0 A | F0 B)       -- columns side by side
inside = (A, B) -> if numcols A == 0 then true else if numcols B == 0 then F0 A == 0 else (F0 A) % (gb F0 B) == 0   -- im A in im B ?
mod2 = (A, B) -> F0 modulo(F0 A, F0 B)                                      -- { v : A v in im B }
Id = (R, r) -> id_(R^r)
onTop = L -> F0 fold((p, q) -> p || q, apply(L, F0))
dsum = L -> F0 directSum apply(L, F0)

-- generators of (im A + im B)/im B : a subset of the columns of A, found greedily; at the end all columns of A reduce to 0
reduceGens = (A, B) -> (
    A = F0 A; R := ring A; r := numgens target A; keep := zeroCols(R, r); G := gb F0 B; todo := A;
    while true do (
        todo = if numcols todo == 0 then todo else F0(todo % G);
        nz := positions(toList(0..numcols todo - 1), j -> todo_{j} != 0);
        if #nz == 0 then break;
        j := first sort(nz, j -> sum(flatten entries todo_{j}, f -> size f));
        keep = hc(keep, todo_{j}); todo = todo_nz;
        G = gb hc(keep, B));
    if not inside(A, hc(keep, B)) then error "reduceGens failed";
    keep)

-- isomorphism type of a finite Z_n-module M = R^r/im P.  For a prime p with p^k || n:
--   d_i = dim_{F_p} p^i M / p^(i+1) M = dim_{F_p} M/(pM + (0:p^i)),  computed over the field F_p.
fieldDim = (P, p) -> (
    R := ring P; r := numgens target P; if r == 0 then return 0;
    A := ambient R; B := (ZZ/p)[Variables => numgens A, MonomialOrder => GRevLex]; f := map(B, A, gens B);
    J := select(first entries f gens ideal R, g -> g != 0);
    N := map(B^r, , entries f lift(F0 P, A)) | map(B^r, , entries((matrix{J}) ** B^r));
    lt := leadTerm gens gb N;
    if dim coker lt > 0 then error "module is not finite";
    numgens source basis coker lt)
groupTypeP = (P, n) -> (
    R := ring P; r := numgens target P; out := {};
    for pe in toList factor n do (
        p := pe#0; k := pe#1;
        ds := append(for i from 0 to k-1 list fieldDim(if i == 0 then F0 P else hc(P, mod2(p^i * Id(R, r), P)), p), 0);
        for i from 0 to k-1 do if ds#i != ds#(i+1) then out = append(out, {p^(i+1), ds#i - ds#(i+1)}));
    out)
show2 = L -> if #L == 0 then "0" else demark(" x ", apply(L, t -> "Z_" | toString(t#0) | "^" | toString(t#1)))

-- kernel of f_1 f_2 ... f_m on M = R^r/im rel, one factor after the other
kerProd = (fs, rel) -> (R := ring rel; r := numgens target rel; K := rel; for f in fs do K = hc(mod2(f * Id(R, r), K), rel); K)
interSub = (A, B, rel) -> hc(F0(F0 A * mod2(A, hc(B, rel))), rel)               -- (im A cap im(B|rel)) + im rel

-- no nonzero finite submodule: Ext^3 of S[p] over the regular ring F_p[T] vanishes, for every prime p dividing n.
-- R0 is the Laurent ring Z_n[T]; ring rel is R0 or a quotient of it (same ambient polynomial ring).
noFiniteOver = (rel, n, R0) -> all(toList factor n, pe -> (
    p := pe#0; R := ring rel; r := numgens target rel;
    H := reduceGens(mod2(p * Id(R, r), rel), rel); if numcols H == 0 then return true;
    N := mod2(H, rel);
    A := ambient R; B := (ZZ/p)[Variables => numgens A, MonomialOrder => GRevLex]; f := map(B, A, gens B);
    Bp := B/ideal select(first entries f gens ideal R0, g -> g != 0); fp := (map(Bp, B)) * f;
    d1 := F0 map(Bp^(numcols H), , entries fp lift(N, A)); z := s -> zeroCols(Bp, s);
    J := select(first entries fp gens ideal R, g -> g != 0);
    if #J > 0 then d1 = hc(d1, matrix{J} ** Id(Bp, numgens target d1));
    d1 = reduceGens(d1, z numgens target d1);
    d2 := reduceGens(syz d1, z numcols d1); if numcols d2 == 0 then return true;
    d3 := reduceGens(syz d2, z numcols d2); if numcols d3 == 0 then return true;
    d4 := F0 syz d3; t3 := F0 transpose d3;
    c := if numcols d4 == 0 then Id(Bp, numcols d3) else F0 syz F0 transpose d4;
    inside(c, t3)))
noFinite = (rel, n) -> noFiniteOver(rel, n, ring rel)

-- the invariants.  inv#a = list of elements 1-g (g generating T_a);  alp#a = list of the factors 1-g_ab of alpha_a
invariantsOf = (rel, inv, alp, n) -> (
    rel = F0 rel; R := ring rel; r := numgens target rel; k := #inv; I := Id(R, r);
    Sa := apply(inv, L -> mod2(onTop apply(L, f -> f * I), dsum toList(#L : rel)));
    Ka := apply(alp, L -> kerProd(L, rel));
    X := Ka#0; for a from 1 to k-1 do X = interSub(X, Ka#a, rel);
    pmod := inside(X, rel);
    triv := all(k, a -> all(inv#a, f -> inside(f * I, Ka#a)));
    W1 := fold(hc, prepend(rel, Sa));
    C := hc(dsum Ka, onTop toList(k : I));
    (pmod, triv, C, W1))

-- The same when the given subgroups T_a may be too large by a finite index.  Then the generators g of T_a may act on S/K_a only unipotently, and a subgroup of finite
-- index acts trivially: g = 1+u with u^e = 0 gives g^M = 1 for M = n*(e-1)!.  C and W_1 do not change under this coarsening.  For the smaller subgroups T_a^M the
-- kernel of prod_b (1-g_ab^M) is the stable value of ker prod_b (1-g_ab)^N, N large (proof in code/README.md).  So here:
-- K_a = stable kernel, S_a = intersection of the K_b, b != a (Lemma 1(3)), and TRIV is replaced by the number
-- UNI = smallest e with (1-g)^e S in K_a for all a and all generators g of T_a  (UNI = 1 means that T_a itself acts trivially).
stableKer = (L, rel) -> (K := rel; while true do (Kn := hc(reduceGens(kerProd(L, K), rel), rel); if inside(Kn, K) then return K; K = Kn))
nilp = (f, K, emax) -> (P := Id(ring K, numgens target K); e := 0; while not inside(P, K) do (e = e + 1; if e > emax then return infinity; P = F0(f * P) % (gb K)); e)
invariantsStable = (rel, inv, alp, n) -> (
    rel = F0 rel; R := ring rel; r := numgens target rel; k := #inv; I := Id(R, r);
    Ka := apply(alp, L -> stableKer(L, rel));
    X := Ka#0; for i from 1 to k-1 do X = interSub(X, Ka#i, rel); pmod := inside(X, rel);
    uni := max flatten apply(k, i -> apply(inv#i, f -> nilp(f, Ka#i, 50)));
    Sa := apply(k, i -> (J := select(toList(0..k-1), j -> j != i); if #J == 0 then return I; Y := Ka#(J#0); for j in drop(J, 1) do Y = interSub(Y, Ka#j, rel); Y));
    (pmod, uni, hc(dsum Ka, onTop toList(k : I)), fold(hc, prepend(rel, Sa))))

-- S = Ext^1(P/L, R_n) = ker(d_2^T)/im(sigma^T) for a stabilizer map sigma : returns the relation matrix
sectorsRel = sigma -> (
    d2 := F0 syz F0 sigma; sT := F0 transpose sigma;
    G := reduceGens(if numcols d2 == 0 then Id(ring sigma, numcols sigma) else F0 syz F0 transpose d2, sT);
    if numcols G == 0 then map((ring sigma)^0, (ring sigma)^0, 0) else mod2(G, sT))

-- Ext^2_{R_n}(S, R_n) from a free resolution, S = R^r/im rel : returns a relation matrix
ext2free = rel -> (
    z := s -> zeroCols(ring rel, s); d1 := F0 rel; d2 := reduceGens(syz d1, z numcols d1); d3 := F0 syz d2; t2 := F0 transpose d1;
    G := reduceGens(if numcols d3 == 0 then Id(ring rel, numcols d2) else F0 syz F0 transpose d3, F0 transpose d2);
    if numcols G == 0 then map((ring rel)^0, (ring rel)^0, 0) else mod2(G, F0 transpose d2))

isLagS = sigma -> (              -- L = L^perp ?
    R := ring sigma; q := numgens target sigma // 2;
    J := matrix {{map(R^q,R^q,0), id_(R^q)}, {-id_(R^q), map(R^q,R^q,0)}};
    c := map(R, R, {R_1,R_0,R_3,R_2,R_5,R_4}); s := F0 sigma; eps := F0(c transpose s) * J;
    K := F0 syz F0 eps;
    F0(eps * s) == 0 and inside(K, s) and inside(s, K))

laurent = n -> (A := ZZ[x,X,y,Y,z,Z, MonomialOrder => GRevLex]; A/ideal(n_A, x*X-1, y*Y-1, z*Z-1))
mono = (R, v) -> (f := (p, q, e) -> if e >= 0 then p^e else q^(-e); f(R_0, R_1, v#0) * f(R_2, R_3, v#1) * f(R_4, R_5, v#2))
cross = (u, v) -> {u#1*v#2-u#2*v#1, u#2*v#0-u#0*v#2, u#0*v#1-u#1*v#0}
dot = (u, v) -> sum(3, i -> u#i * v#i)
planeData = (R, planes) -> (   -- planes: list of pairs of vectors generating T_a
    k := #planes; nor := apply(planes, pl -> cross(pl#0, pl#1)); act := v -> 1 - mono(R, v);
    trans := (a, b) -> if dot(planes#b#0, nor#a) != 0 then planes#b#0 else planes#b#1;   -- element of T_b transverse to a
    (apply(planes, pl -> apply(pl, act)), apply(k, a -> apply(select(toList(0..k-1), b -> b != a), b -> act trans(a, b)))))

reportRel = (name, n, rel, planes, t0, lag) -> (
    R := ring rel; r := numgens target rel; t1 := cpuTime();
    if r == 0 then (<< name << "  n=" << n << "  LAG=" << lag << "  S = 0, C = 0, W1 = 0" << endl; return null);
    (inv, alp) := planeData(R, planes);
    res := invariantsOf(rel, inv, alp, n); fin := noFinite(rel, n);
    good := res#0 and res#1 and fin;
    << name << "  n=" << n << "  LAG=" << lag << " FIN=" << fin << " PMOD=" << res#0 << " TRIV=" << res#1;
    if good then (gC := groupTypeP(res#2, n); gW := groupTypeP(res#3, n);
        << "  C = " << show2 gC << "   W1 = " << show2 gW; if lag != "-" then << "   iso: " << (gC == gW)) else << "  (certificate failed)";
    << "   (" << round(1, cpuTime() - t0) << " s)" << endl << flush;
    if good then (gC, gW))
reportCode = (name, n, sigma, planes) -> (t0 := cpuTime(); lag := isLagS sigma; reportRel(name, n, sectorsRel sigma, planes, t0, toString lag))
