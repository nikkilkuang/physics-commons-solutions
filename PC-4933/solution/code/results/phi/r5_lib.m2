-- R5's own program (written from the definitions, does not load safe.m2 and does not use Lemma 1).
-- Base ring A = ZZ[x,X,y,Y,z,Z]; the relations n = 0, xX = yY = zZ = 1 are written out explicitly as relations of every module (no quotient ring).
-- Used from Macaulay2: gb, %, //, syz over ZZ[..].
A = ZZ[x,X,y,Y,z,Z, MonomialOrder => GRevLex];
F = M -> map(A^(numgens target M), , entries M);
none = r -> map(A^r, A^0, 0);
I = r -> id_(A^r);
cat = L -> F fold((a,b) -> a | b, L);
ontop = L -> F fold((a,b) -> a || b, L);
blockdiag = L -> F directSum L;
rl = (n, r) -> F (matrix{{n_A, x*X-1, y*Y-1, z*Z-1}} ** I r);           -- relations of the ring R_n on r rows
mon = v -> product(3, i -> if v#i >= 0 then (A_(2*i))^(v#i) else (A_(2*i+1))^(-v#i));
bar = map(A, A, {X,x,Y,y,Z,z});
dag = M -> F transpose bar M;
Lam = q -> F matrix{{map(A^q,A^q,0), id_(A^q)}, {-id_(A^q), map(A^q,A^q,0)}};   -- commutator form on (X-part | Z-part)

-- a submodule N of R_n^r is kept as a Groebner basis over A of (generators | rl)
sub0 = (n, M) -> gb F(F M | rl(n, numgens target M));
isIn = (M, G) -> numcols M == 0 or F M % G == 0;
-- { v : M v in im N } over R_n
pre = (n, M, N) -> (k := numcols M; big := F(F M | F N | rl(n, numgens target M)); s := syz(big, SyzygyRows => k); red(n, F s, none k));
-- greedy choice of generators of im M modulo im N, every discarded column is verified to lie in the span of the kept ones
red = (n, M, N) -> (
    M = F M; r := numgens target M; keep := none r; G := sub0(n, F(N | none r)); T := M;
    while numcols T > 0 do (
        T = F(T % G); nz := select(numcols T, j -> T_{j} != 0); if #nz == 0 then break;
        T = T_nz; best := first sort apply(numcols T, j -> (sum(flatten entries T_{j}, f -> sum(append(listForm f, ({},0)), t -> 1 + abs(t#1))), sum degree(leadTerm T_{j})_0, j));
        keep = F(keep | T_{best#2}); G = sub0(n, F(keep | N)));
    if not isIn(M, G) then error "red failed";
    keep);
-- solve M = N * h over R_n
solve0 = (n, M, N) -> (k := numcols N; B := F(F N | rl(n, numgens target N)); h := (F M) // (gb(B, ChangeMatrix => true)); if (F M - B*h) != 0 then error "no solution"; F(h^{0..k-1}));

-- finite module R_n^r/im N : integer relation matrix on the standard monomials of the monic part of a Groebner basis; written to a file, Smith form in Python
groupMatrix = (n, N, fil) -> (
    r := numgens target N; G := gens sub0(n, N); cols := toList(0..numcols G - 1);
    lt := apply(cols, j -> (c := leadTerm G_{j}; i := position(flatten entries c, f -> f != 0); f := c_(i,0); (i, leadMonomial f, leadCoefficient f)));
    monic := select(cols, j -> abs(lt#j#2) == 1);
    -- standard monomials
    B := {};
    for i from 0 to r-1 do (
        lead := apply(select(monic, j -> lt#j#0 == i), j -> lt#j#1);
        if any(lead, f -> f == 1_A) then continue;
        if any(6, s -> not any(lead, f -> (e := first exponents f; sum e == e#s))) then error "not finite";
        front := {1_A};
        while #front > 0 do (B = B | apply(front, f -> (i, f)); front = select(unique flatten apply(front, f -> apply(6, s -> f*A_s)), f -> not any(lead, g -> f % g == 0))));
    if #B == 0 then (fil << "{}" << endl << close; return 0);
    Gm := forceGB G_monic;
    rels := {};
    for b in B do for j in cols do if lt#j#0 == b#0 and b#1 % lt#j#1 == 0 then rels = append(rels, F((b#1 // lt#j#1) * G_{j}) % Gm);
    ix := hashTable apply(#B, t -> B#t => t);
    out := apply(rels, c -> (v := new MutableList from toList(#B:0); for i from 0 to r-1 do scan(listForm c_(i,0), t -> (m := A_(t#0); v#(ix#(i, m)) = v#(ix#(i,m)) + lift(t#1, ZZ))); toList v));
    fil << toString out << endl << close; #B);

-- n, sigma: matrix whose columns are the stabilizer generators (X-part above Z-part); planes: list of pairs (u,v) of translation vectors that generate T_a
-- output: LAG, S, S_a (T_a-invariants), planon strings, closed loops, braiding pi_a, K_a, C, W1
analyze = (name, n, sigma, planes, tag) -> (
    t0 := cpuTime(); q := numgens target sigma // 2; sigma = F sigma; L := Lam q; ep := F(dag sigma * L);
    << name << "  n=" << n << ": " << q << " qudits, " << numcols sigma << " generators per cell" << endl << flush;
    -- L isotropic and L^perp = ker(ep) contained in L
    iso := isIn(F(ep*sigma), sub0(n, none numcols sigma)); perp := pre(n, ep, none numcols sigma); lag := iso and isIn(perp, sub0(n, sigma));
    << "  L isotropic: " << iso << ", L^perp = L: " << lag << endl << flush; if not lag then return null;
    -- valid syndromes: functionals on L, i.e. e with r^dag e = 0 for every relation sigma r = 0
    rr := pre(n, sigma, none(2*q)); V := if numcols rr == 0 then I(numcols sigma) else pre(n, dag rr, none numcols rr);
    G := red(n, V, ep); s := numcols G; N := pre(n, G, ep); gN := sub0(n, N);
    << "  S: " << s << " generators, " << numcols N << " relations   (" << round(1, cpuTime()-t0) << " s)" << endl << flush;
    k := #planes; Sa := {}; Ka := {}; info := {};
    for pl in planes do (
        u := mon pl#0; v := mon pl#1;
        P := pre(n, ontop{(1-u)*I s, (1-v)*I s}, blockdiag{N, N}); P = red(n, P, N);
        -- the same with T_a replaced by subgroups of finite index: do further planons of this orientation appear?
        more := all({2,3,4}, m -> isIn(pre(n, ontop{(1-u^m)*I s, (1-v^m)*I s}, blockdiag{N, N}), sub0(n, F(P | N))));
        -- string operators:  ep(wu) = (1-u) p,  ep(wv) = (1-v) p ;  small loop (1-v) wu - (1-u) wv = sigma(l)
        e := F(G*P); wu := solve0(n, (1-u)*e, ep); wv := solve0(n, (1-v)*e, ep);
        loop := F((1-v)*wu - (1-u)*wv); l := solve0(n, loop, sigma);
        -- braiding of all translates of the planons around the sectors: value of the sector on the sum of the loops over the plane = class of l^dag e in Z_n[T/T_a]
        br := F(dag l * G); two := F(matrix{{u-1, v-1}} ** I(numcols P));
        -- well defined on S:
        if not isIn(F(br*N), sub0(n, two)) then error "braiding not well defined";
        K := pre(n, br, two); Sa = append(Sa, P); Ka = append(Ka, K); info = append(info, (numcols P, more));
        << "  plane " << toString pl << ": " << numcols P << " generators of S_a, S_a stable under T_a -> T_a^2, T_a^3, T_a^4: " << more << "   (" << round(1, cpuTime()-t0) << " s)" << endl << flush);
    -- planon-modular: intersection of the K_a is 0 in S, i.e. (x -> (x mod K_a)_a) injective
    D := blockdiag Ka; diag1 := ontop toList(k : I s); pm := isIn(pre(n, diag1, D), gN);
    W1 := F fold((a,b) -> a | b, prepend(N, Sa)); C := F(D | diag1);
    bC := groupMatrix(n, C, tag | "_C.txt"); bW := groupMatrix(n, W1, tag | "_W.txt");
    << "  planon-modular (all K_a from the braiding, intersection 0): " << pm << "   (" << round(1, cpuTime()-t0) << " s)" << endl << flush;
    (G, N, Sa, Ka, ep));
-- phi_lib.m2 : the pairing of all sectors constructed in the proof of Proposition 12 (solution.md, Section 8), from the stabilizers.
-- Appended to a copy of r5/r5_lib.m2; replaces "analyze", so that the drivers r5/t_*.m2 can be used unchanged.  No duality is used as input.
-- f_i = product of the different factors 1-h_(a,i), h_(a,i) = e_i^r t^m in T_a;  Lambda_y = f_2 U_y - f_1 V_y in L;  b(x,y) = x(Lambda_y) in R' = R_n/(bar f_1, bar f_2);  formula (8.5), where b is called hat beta.
-- Tests: b well defined; x -> b(x,.) injective and onto Hom(bar S, R'); b(x,p) = bar f_1' bar f_2' x(l_p) for planons, l_p = closed loop for <h_(a,1),h_(a,2)>;
-- (6.1) computed with <h_(a,1),h_(a,2)> and with T_a agree (positively oriented bases).
phiDet = (u,v,w) -> u#0*(v#1*w#2-v#2*w#1) - u#1*(v#0*w#2-v#2*w#0) + u#2*(v#0*w#1-v#1*w#0);
phiFlat = M -> F matrix{flatten entries M};
phiLin = (r, e, m, t) -> apply(3, i -> r*e#i + m*t#i);
phiIn = (w, u, v, z) -> (d := phiDet(u,v,z); phiDet(u,v,w) == 0 and phiDet(w,v,z) % d == 0 and phiDet(u,w,z) % d == 0);     -- w in <u,v> ; z any vector transverse to the plane
analyze = (name, n, sigma, planes, tag) -> (
    t0 := cpuTime(); sigma = F sigma; q := numgens target sigma // 2; r := numcols sigma; ep := F(dag sigma * Lam q);
    lag := isIn(F(ep*sigma), sub0(n, none r)) and isIn(pre(n, ep, none r), sub0(n, sigma)); << name << "  n=" << n << ": L^perp = L: " << lag << endl << flush; if not lag then return null;
    rr := pre(n, sigma, none(2*q)); V := if numcols rr == 0 then I r else pre(n, dag rr, none numcols rr); G := red(n, V, ep); s := numcols G; N := pre(n, G, ep);
    box := toList({-3,-3,-3}..{3,3,3}); nor := v -> sum(v, c -> c^2);
    ts := sort apply(select(box, v -> gcd toSequence v == 1 and all(planes, pl -> phiDet(pl#0, pl#1, v) != 0)), v -> {nor v, v}); sm := select(box, v -> nor v <= 3);
    hof := (t, e) -> apply(planes, pl -> (dt := phiDet(pl#0,pl#1,t); de := phiDet(pl#0,pl#1,e); g0 := gcd(dt,de); r0 := dt//g0; m0 := -de//g0; if r0 < 0 then (r0 = -r0; m0 = -m0);
        k := 1; while not phiIn(phiLin(k*r0, e, k*m0, t), pl#0, pl#1, t) do k = k+1; {k*r0, k*m0, phiLin(k*r0, e, k*m0, t)}));      -- (r, m, h = e^r t^m in T_a) for every a
    deg := h -> sum(unique apply(h, c -> {c#2, c#0}), c -> c#1);                             -- degree of the product of the different factors 1-h
    cand := flatten apply(take(ts, 20), c -> (tt := c#1; dd := hashTable apply(sm, e -> e => deg hof(tt, e));
        flatten apply(sm, a -> apply(select(sm, b -> phiDet(a,b,tt) == 1), b -> {dd#a * dd#b, c#0 + nor a + nor b, tt, a, b}))));
    best := first sort cand; (t, e1, e2) := (best#2, best#3, best#4); (H1, H2) := (hof(t, e1), hof(t, e2)); hh := apply(#planes, a -> {H1#a, H2#a});       -- t, e1, e2 with small degrees of f_1, f_2
    << "  t = " << t << ", e1 = " << e1 << ", e2 = " << e2 << ", (r,m) of h_(a,1), h_(a,2): " << apply(hh, h -> {{h#0#0,h#0#1},{h#1#0,h#1#1}}) << endl;
    fac := i -> unique apply(hh, h -> h#i#2); f1 := product(fac 0, v -> 1 - mon v); f2 := product(fac 1, v -> 1 - mon v); two := F matrix{{bar f1, bar f2}}; J := sub0(n, two);
    U := solve0(n, f1*G, ep); W := solve0(n, f2*G, ep); lam := solve0(n, F(f2*U - f1*W), sigma); b := F(dag lam * G);                 -- b_(j,i) = b(e_i, e_j)
    wd := isIn(phiFlat(b*N), J) and isIn(phiFlat(dag N * b), J);
    Js := F(two ** I s); inj := isIn(pre(n, b, Js), sub0(n, N)); H := pre(n, dag N, F(two ** I (numcols N))); sur := isIn(H, sub0(n, F(b | Js)));
    << "  b well defined: " << wd << ", injective: " << inj << ", onto Hom(bar S, R_n/(bar f_1, bar f_2)): " << sur << "   (" << round(1, cpuTime()-t0) << " s)" << endl << flush;
    pl1 := true; idx := true; out := {};
    for a from 0 to #planes-1 do (
        (uu, vv) := toSequence planes#a; if phiDet(uu, vv, t) < 0 then (uu, vv) = (vv, uu); h1 := mon(hh#a#0#2); h2 := mon(hh#a#1#2);
        P := red(n, pre(n, ontop{(1-mon uu)*I s, (1-mon vv)*I s}, blockdiag{N, N}), N); ex := F(G*P);
        loops := (g1, g2) -> (w1 := solve0(n, (1-g1)*ex, ep); w2 := solve0(n, (1-g2)*ex, ep); F(dag solve0(n, F((1-g2)*w1 - (1-g1)*w2), sigma) * G));     -- x(l_p), rows p, columns x
        big := loops(h1, h2); small := loops(mon uu, mon vv);
        f1p := product(fac 0, v -> if v == hh#a#0#2 then 1_A else 1 - mon v); f2p := product(fac 1, v -> if v == hh#a#1#2 then 1_A else 1 - mon v);
        pl1 = pl1 and isIn(phiFlat(F(dag P * b) - (bar f1p)*(bar f2p)*big), J);
        ind := abs(phiDet(hh#a#0#2, hh#a#1#2, t) // phiDet(uu, vv, t)); J1 := sub0(n, F matrix{{h1-1, h2-1}});
        reps := {}; for c in {0,0}..{ind-1,ind-1} do (w := phiLin(c#0, uu, c#1, vv); if all(reps, x0 -> not phiIn(apply(3, i -> w#i - x0#i), hh#a#0#2, hh#a#1#2, t)) then reps = append(reps, w));
        if #reps != ind then error "coset representatives";
        idx = idx and isIn(phiFlat(big - (sum(reps, mon))*small), J1); out = append(out, ind));
    << "  planons: b(x,p) = bar f_1' bar f_2' x(l_p): " << pl1 << ";  (6.1) with <h_1,h_2> (index " << out << ") and with T_a agree: " << idx << "   (" << round(1, cpuTime()-t0) << " s)" << endl; null)
