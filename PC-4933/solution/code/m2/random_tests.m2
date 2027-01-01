-- random_tests.m2 : functions for the random tests A and B (safe.m2 only).
load "safe.m2"
-- certificate: PMOD (intersection of the K_a = ker(alpha_a) is 0), TRIV (T_a acts trivially on S/K_a), FIN (no nonzero finite submodule)
say = (L, fin) -> "PMOD=" | toString all(L, r -> r#0) | " TRIV=" | toString all(L, r -> r#1) | " FIN=" | toString fin
good = (L, fin) -> fin and all(L, r -> r#0 and r#1)

-- Test A: S = R_n/(a,b).  The subgroups T_a chosen by gen_random.py can be too large by a finite index (if several pairs (g_i,h_j) span the same plane),
-- so the invariants are computed with invariantsStable (safe.m2) and TRIV is replaced by UNI.
testA = (n, a, b, planes, label) -> (
    R := ring a; (inv, alp) := planeData(R, planes); rel := map(R^1, R^2, {{a, b}});
    r := invariantsStable(rel, inv, alp, n); fin := noFinite(rel, n);
    << "A n=" << n << " " << label << " PMOD=" << r#0 << " UNI=" << r#1 << " FIN=" << fin;
    if r#0 and fin and r#1 < infinity then (gC := groupTypeP(r#2, n); gW := groupTypeP(r#3, n); << " C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW))
    else << " CERTIFICATE FAILED";
    << endl << flush)

-- Test B: modules over R = Z_n[t,1/t,u,v]; T = <t,u,v>; an orientation is a pair (k,l): T_a = <u t^-k, v t^-l>.  The direction t lies in no plane.
ringT = n -> (A := ZZ[t,ti,u,v, MonomialOrder => GRevLex]; A/ideal(n_A, t*ti-1))
tp = (R, k) -> if k >= 0 then (R_0)^k else (R_1)^(-k)
-- Rees: if (f,g) is an R_n-regular sequence in ann(S), then Ext^i_{R_n}(S,R_n) = Ext^{i-2}_{R'}(S,R'), R' = R_n/(f,g).
-- Here f = prod (u - t^k), g = prod (v - t^l) over the distinct slopes k, l: monic in u resp. v, hence regular.
reesRing = (rel, pls) -> (
    R := ring rel; A := ambient R; I := Id(R, numgens target rel);
    f := product(unique apply(pls, c -> c#0), k -> R_2 - tp(R, k)); g := product(unique apply(pls, c -> c#1), l -> R_3 - tp(R, l));
    if not (inside(f * I, rel) and inside(g * I, rel)) then error "f,g do not annihilate S";
    (A / (ideal R + ideal(lift(f, A), lift(g, A))), f, g))
ext2 = (rel, pls) -> (                      -- Hom_{R'}(S, R') = ker(d1^T), as an R-module (relation matrix over R)
    R := ring rel; A := ambient R; r := numgens target rel; (R1, f, g) := reesRing(rel, pls); q := map(R1, R);
    d1 := F0 map(R1^r, , entries q rel); H := reduceGens(syz F0 transpose d1, zeroCols(R1, r)); s := numcols H;
    if s == 0 then return map(R^0, R^0, 0);
    pH := F0 syz H; I := Id(R, s); fg := hc(f * I, g * I);
    if numcols pH == 0 then fg else reduceGens(hc(F0 map(R^s, , entries (map(R, A)) lift(pH, A)), fg), zeroCols(R, s)))
ext3zero = (rel, pls) -> (                  -- Ext^3_{R_n}(S,R_n) = Ext^1_{R'}(S,R')
    R := ring rel; r := numgens target rel; (R1, f, g) := reesRing(rel, pls); q := map(R1, R);
    d1 := F0 map(R1^r, , entries q rel); d2 := F0 syz d1; if numcols d2 == 0 then return inside(Id(R1, numcols d1), F0 transpose d1);
    inside(F0 syz F0 transpose d2, F0 transpose d1))
invT = (rel, pls, n) -> (
    R := ring rel; k := #pls; e1 := a -> R_2 - tp(R, pls#a#0); e2 := a -> R_3 - tp(R, pls#a#1);
    invariantsOf(rel, apply(k, a -> {e1 a, e2 a}), apply(k, a -> apply(select(toList(0..k-1), b -> b != a), b -> if pls#b#0 != pls#a#0 then e1 b else e2 b)), n))
-- Q = sum_j Z_{q_j}[t,1/t] (orientation orient_j),  G = sum_i Z_{g_i}[t]/(t^mm - 1), S_X = ker(M : Q -> G)
sectorX = (n, mm, pls, orient, q, g, M) -> (
    R := ringT n;
    relQ := dsum apply(#q, j -> matrix{{q#j * 1_R, R_2 - tp(R, pls#(orient#j)#0), R_3 - tp(R, pls#(orient#j)#1)}});
    relG := dsum apply(g, gi -> matrix{{gi * 1_R, (R_0)^mm - 1, R_2 - tp(R, (pls#0#0) % mm), R_3 - tp(R, (pls#0#1) % mm)}});
    f := F0 matrix(R, apply(M, row -> apply(row, c -> c#0 + c#1 * R_0)));
    if not inside(F0(f * relQ), relG) then error "map not well defined";
    H := reduceGens(mod2(f, relG), relQ); reduceGens(mod2(H, relQ), zeroCols(R, numcols H)))
testB = (n, mm, pls, orient, q, g, M, label) -> (
    relX := sectorX(n, mm, pls, orient, q, g, M); relZ := ext2(relX, pls); rX := invT(relX, pls, n); rZ := invT(relZ, pls, n);
    fin := ext3zero(relX, pls) and ext3zero(relZ, pls);
    << "B n=" << n << " " << label << " " << say({rX, rZ}, fin);
    if good({rX, rZ}, fin) then (
        cX := groupTypeP(rX#2, n); wX := groupTypeP(rX#3, n); cZ := groupTypeP(rZ#2, n); wZ := groupTypeP(rZ#3, n);
        << " C_X= " << show2 cX << " W1_X= " << show2 wX << " C_Z= " << show2 cZ << " W1_Z= " << show2 wZ << " match=" << (cX == wZ and cZ == wX));
    << " | planes=" << toString pls << " Q=" << toString q << " G=" << toString g << " t^" << mm << "=1" << endl << flush)
