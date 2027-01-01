-- R9: replaces analyze: only exports the stabilizers sigma, generators G of L^* modulo syndromes, relations N of S, generators P_a of S_a (T_a-invariants).
exM = M -> (M = F M; flatten apply(numgens target M, i -> flatten apply(numcols M, j -> apply(select(listForm M_(i,j), t -> t#1 != 0), t -> (e := t#0; {i, j, e#0-e#1, e#2-e#3, e#4-e#5, lift(t#1, ZZ)})))));
analyze = (name, n, sigma, planes, tag) -> (
    sigma = F sigma; q := numgens target sigma // 2; ep := F(dag sigma * Lam q); r := numcols sigma;
    lag := isIn(F(ep*sigma), sub0(n, none r)) and isIn(pre(n, ep, none r), sub0(n, sigma));
    rr := pre(n, sigma, none(2*q)); V := if numcols rr == 0 then I r else pre(n, dag rr, none numcols rr); G := red(n, V, ep); s := numcols G; N := pre(n, G, ep);
    Ps := apply(planes, pl -> red(n, pre(n, ontop{(1-mon pl#0)*I s, (1-mon pl#1)*I s}, blockdiag{N, N}), N));
    (tag | ".exp") << toString {n, q, r, s, numcols N, planes, exM sigma, exM G, exM N, apply(Ps, P -> {numcols P, exM P})} << endl << close;
    << name << " lag " << lag << " s=" << s << " rels=" << numcols N << " time " << cpuTime() << endl;)
