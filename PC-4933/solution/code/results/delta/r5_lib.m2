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
-- delta_lib.m2 : the alternating form delta on D = sum_a S/(S_a + K_a)  (solution.md, Section 8, formula (8.2)), computed from the stabilizers.
-- Appended to a copy of r5/r5_lib.m2 (see run_all.sh, part delta).  It replaces the function "analyze" of reviewer R5 by a version that uses the same
-- definitions and the same auxiliary functions (S, S_a = T_a-invariants, string operators, closed loops, K_a = kernel of the measured braiding;
-- no use of Lemma 1 or of a duality) and also computes delta_a.  So the drivers r5/t_*.m2 can be used unchanged.
-- It also tests the symmetry (P3) of the braiding (6.1) and the crossing formulas (6.2), for all generators of S_a and all translations.
-- Output: TAG_delta.txt, TAG_D*.txt, TAG_C.txt, TAG_W.txt for delta_check.py.
det3 = (u,v,w) -> u#0*(v#1*w#2-v#2*w#1) - u#1*(v#0*w#2-v#2*w#0) + u#2*(v#0*w#1-v#1*w#0);
flat = M -> F matrix{flatten entries M};          -- a matrix has all entries in an ideal J iff flat M is in the 1-row module J
analyze = (name, n, sigma, planes, tag) -> (
    t0 := cpuTime(); sigma = F sigma; q := numgens target sigma // 2; r := numcols sigma; ep := F(dag sigma * Lam q);
    lag := isIn(F(ep*sigma), sub0(n, none r)) and isIn(pre(n, ep, none r), sub0(n, sigma));
    << name << "  n=" << n << ": L^perp = L: " << lag << endl << flush; if not lag then return null;
    rr := pre(n, sigma, none(2*q)); V := if numcols rr == 0 then I r else pre(n, dag rr, none numcols rr);
    G := red(n, V, ep); s := numcols G; N := pre(n, G, ep); Sa := {}; Ka := {}; out := {}; p3 := true; nz := 0; La := Lam q;       -- S = R_n^s / N, generators = columns of G (syndromes)
    for a from 0 to #planes-1 do (
        (uu, vv) := toSequence planes#a; u := mon uu; v := mon vv;
        P := red(n, pre(n, ontop{(1-u)*I s, (1-v)*I s}, blockdiag{N, N}), N); k := numcols P;     -- generators of S_a
        if k == 0 then error "no planons";
        ex := F(G*P); wu := solve0(n, (1-u)*ex, ep); wv := solve0(n, (1-v)*ex, ep); l := solve0(n, F((1-v)*wu - (1-u)*wv), sigma);      -- closed loops
        br := F(dag l * G); two := F(matrix{{u-1, v-1}} ** I k);                                 -- braiding of the planons with all sectors, values in Z_n[T/T_a]
        if not isIn(F(br*N), sub0(n, two)) then error "braiding not well defined";
        J2 := sub0(n, F matrix{{u-1, v-1}}); bp := F(dag l * ex);                                -- bp_(j,i) = braiding of the j-th planon with all translates of the i-th
        p3 = p3 and isIn(flat(bp - dag bp), J2) and isIn(flat(bp - dag wv * La * wu), J2) and isIn(flat(bp + dag wu * La * wv), J2); if not isIn(flat bp, J2) then nz = nz + 1;
        K := pre(n, br, two); Sa = append(Sa, P); Ka = append(Ka, K);
        -- g transverse to the plane, (u,v,g) positively oriented for every a (this fixes the relative signs of the delta_a), g trivial on D_a = R_n^s / (P | K); K contains N
        w := first select({{1,0,0},{0,1,0},{0,0,1}}, e -> det3(uu,vv,e) != 0); if det3(uu,vv,w) < 0 then w = -w;
        B := F(P | K); W := mon w; Gc := gb(F(B | rl(n, s)), ChangeMatrix => true); (Y0, T0) := quotientRemainder(I s, Gc); Y := Y0; T := T0; e := 0;
        while (qr := quotientRemainder(F(W*T), Gc); Y = F(W*Y + qr#0); T = qr#1; e = e + 1; entries T != entries T0) do if e > 500 then error "g not found";     -- W^e = (B | rl) Y + T
        g := mon(e*w); h := F((Y - Y0)^{0..k-1});                                                -- g = W^e acts trivially on D_a;  (g-1) e_j = P h_j  mod K_a
        if not isIn(F((g-1)*I s - P*h), sub0(n, K)) then error "decomposition";
        c := F(dag h * br);                                                                      -- delta_a(m e_j, m' e_i) = coefficient of 1 of m^-1 m' c_(j,i) in Z_n[T/<u,v,g>]
        J := sub0(n, F matrix{{u-1, v-1, g-1}});
        if not (isIn(flat(c*B), J) and isIn(flat(dag B * c), J)) then error "delta not well defined on D_a";
        groupMatrix(n, B, tag | "_D" | a | ".txt");
        cf := toList apply(s, j -> toList apply(s, i -> apply(select(listForm c_(j,i), t -> t#1 != 0), t -> (x := t#0; {x#0-x#1, x#2-x#3, x#4-x#5, lift(t#1, ZZ)}))));
        out = append(out, {uu, vv, e*w, cf}));
    << "  (P3) and (6.2): " << p3 << ", planons of the same orientation braid nontrivially in " << nz << " of " << #planes << " orientations" << endl;
    m := #planes; D := blockdiag Ka; diag1 := ontop toList(m : I s);
    << "  planon-modular: " << isIn(pre(n, diag1, D), sub0(n, N)) << endl;
    groupMatrix(n, F(D | diag1), tag | "_C.txt"); groupMatrix(n, F fold((a,b) -> a | b, prepend(N, Sa)), tag | "_W.txt");
    (tag | "_delta.txt") << toString {n, s, out} << endl << close; << "  done (" << round(1, cpuTime()-t0) << " s)" << endl; null)
