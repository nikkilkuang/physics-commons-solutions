-- cross-check of ext2 (Rees) against ext2free (free resolution) on small modules: same group types of C, W_1 and of S/(t^m-1)S
load "random_tests.m2"
chk = (n, pls, orient, q, g, M) -> (
    relX := sectorX(n, 1, pls, orient, q, g, apply(M, row -> apply(row, c -> {c, 0}))); R := ring relX;
    a := ext2(relX, pls); b := ext2free relX;
    inv2 := rel -> (r := invT(rel, pls, n); (r#0, r#1, groupTypeP(r#2, n), groupTypeP(r#3, n)));
    ty := rel -> for m from 1 to 3 list groupTypeP(hc((R_0^m - 1) * Id(R, numgens target rel), rel), n);
    ra := inv2 a; rb := inv2 b;
    << "n=" << n << " Q=" << toString q << " same C, W1: " << (ra === rb) << "  same S/(t^m-1)S, m=1..3: " << (ty a === ty b) << "  " << toString ra << endl << flush);
chk(4, {{0,0},{1,0}}, {0,1}, {4,4}, {4}, {{1,1}});
chk(4, {{0,0},{1,0}}, {0,1}, {4,2}, {4}, {{1,2}});
chk(4, {{0,0},{1,0},{0,1}}, {0,1,2}, {4,2,4}, {4}, {{1,2,1}});
chk(9, {{0,0},{1,0}}, {0,1}, {9,3}, {3}, {{1,1}});
