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
