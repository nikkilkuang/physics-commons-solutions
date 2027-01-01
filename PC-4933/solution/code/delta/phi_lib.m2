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
