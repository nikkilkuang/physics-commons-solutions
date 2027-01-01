load "r5_lib.m2"
-- x_i^k -> new variable x_i : every entry f becomes the k x k block of multiplication by f on the basis 1, x_i, .., x_i^(k-1)
coarse1 = (M, i, k) -> (
    blk := f -> (T := new MutableHashTable; scan(listForm f, t -> (e := t#0; s := e#(2*i) - e#(2*i+1); rest := (t#1)_A * product(6, j -> if j == 2*i or j == 2*i+1 then 1_A else (A_j)^(e#j));
            for b from 0 to k-1 do (g := b + s; r := g % k; w := (g - r)//k; key := (r, b); h := rest * (if w >= 0 then (A_(2*i))^w else (A_(2*i+1))^(-w)); T#key = (if T#?key then T#key else 0_A) + h)));
        matrix table(k, k, (r, b) -> if T#?(r,b) then T#(r,b) else 0_A));
    F matrix apply(numRows M, r -> apply(numColumns M, c -> blk M_(r,c))));
modn = (n, M) -> F(M % sub0(n, none numgens target M));
-- topological spin of a planon from its string operators wu, wv [ep(wu) = (1-u)p, ep(wv) = (1-v)p]: three half-infinite strings along u, v, (uv)^-1
-- that end at the same point, W1 W2^-1 W3 = theta W3 W2^-1 W1; returns the exponent of theta (theta = exp(2 pi i */n)), up to a common sign
coefs = f -> apply(select(listForm f, t -> t#1 != 0), t -> (e := t#0; ({e#0-e#1, e#2-e#3, e#4-e#5}, t#1)));
halfsum = (f, a, b) -> (  -- sum over i,j >= 0 of the coefficient of a^i b^j in f (a, b independent vectors)
    s := 0; scan(coefs f, t -> (sol := (transpose matrix{a,b} ** QQ); rhs := transpose matrix{t#0} ** QQ;
        if rank(sol | rhs) == 2 then (g := rhs // sol; i := g_(0,0); j := g_(1,0); if i >= 0 and j >= 0 and denominator i == 1 and denominator j == 1 then s = s + lift(t#1, ZZ)))); s);
spin = (n, wu, wv, u, v) -> (
    q := numgens target wu // 2; L := Lam q; U := mon u; V := mon v; neg := w -> apply(w, t -> -t); uv := u + v;
    w3 := modn(n, -(mon neg uv) * (wu + U*wv));
    om := (p, r) -> (modn(n, F(dag p * L * r)))_(0,0);
    o12 := halfsum(om(wu, wv), u, neg v); o13 := halfsum(om(wu, w3), u, uv); o23 := halfsum(om(wv, w3), v, uv);
    (- o12 + o13 - o23) % n);
