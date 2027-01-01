-- usage: M2 --script compact2d.m2 n model Nmax t1 t2 t3        model = xcube, checker, chamonB, chamonA, layers, toric3d, or a file with generators (gens/)
-- The two-dimensional code obtained from a Pauli code by identifying the points that differ by t^N, t = x^t1 y^t2 z^t3 transverse to all planes (solution.md, Section 8, "For Pauli codes ..."),
-- for any n and N = 1..Nmax.  S = sectors of the given code, S_N = sectors of the two-dimensional code.  Tests: (a) L_N = L_N^perp; the relations between the generators of L_N are the images of those of L;
-- (b) the map S -> S_N that reduces the violations modulo t^N-1 is onto, its kernel is (t^N-1)S.  It also prints the groups S_N and S/(t^N-1)S: {(q,d),..} means the product of the Z_q^d.
-- Control: toric3d, the three-dimensional toric code, is not planon-modular (its charge is fully mobile); there (a) is false and the map is not onto (one more anyon: the flux loop around the compact direction).
-- Written by reviewer R16; the author added the models checker, chamonA and this header.  Everything is done over the polynomial ring A = ZZ[x,X,y,Y,z,Z], X = x^-1 etc., with the relations (n, xX-1, ..., t^N-1) as
-- explicit columns; only gb, syz and % are used (no quotient ring, no mingens, trim, prune, Ext; see bug_mingens.m2).
args = scriptCommandLine; n = value args#1; which = args#2; Nmax = value args#3; tv = {value args#4, value args#5, value args#6};
A = ZZ[x,X,y,Y,z,Z, MonomialOrder => GRevLex];
F0 = m -> map(A^(numRows m), , entries m);
mono = v -> product(3, i -> if v#i >= 0 then (A_(2*i))^(v#i) else (A_(2*i+1))^(-v#i));
base = {n_A, x*X-1, y*Y-1, z*Z-1};
W = N -> mono(N*tv) - 1;
rels = (I, r) -> if r == 0 then map(A^0, A^0, 0) else F0 fold((a, b) -> a | b, apply(I, f -> f * id_(A^r)));
hc = L -> F0 fold((a, b) -> F0 a | F0 b, L);
kerMod = (M, I) -> (r := numRows M; S0 := syz(hc{M, rels(I, r)}); F0 S0^(toList(0..numColumns M - 1)));      -- {v : M v in I A^r}
inside = (M, B, I) -> (F0 M % gb hc{B, rels(I, numRows M)}) == 0;
rdc = (M, I) -> (M1 := F0 M % gb rels(I, numRows M); nz := positions(toList(0..numColumns M1 - 1), j -> M1_{j} != 0); if #nz == 0 then map(A^(numRows M), A^0, 0) else F0 M1_nz);
barmap = map(A, A, {X,x,Y,y,Z,z});
dag = M -> F0 transpose barmap M;
-- order of A^r/(im B + I A^r), a finite group, from the leading terms over ZZ: product over the monomials m of the gcd of the leading coefficients of all leading terms that divide m
ord = (B, I) -> (
    r := numRows B; if r == 0 then return 1; LT := leadTerm gens gb hc{B, rels(I, r)}; tot := 1;
    for i from 0 to r-1 do (
        L := select(flatten entries LT^{i}, f -> f != 0); L = apply(L, f -> (leadCoefficient f, first exponents f));
        lc := e -> (g := 0; scan(L, p -> if all(6, k -> p#1#k <= e#k) then g = gcd(g, p#0)); g);
        todo := {{0,0,0,0,0,0}}; seen := new MutableHashTable;
        while #todo > 0 do (e := first todo; todo = drop(todo, 1); if seen#?e then continue; seen#e = true; c := lc e;
            if c == 0 then error "infinite"; if abs c != 1 then (tot = tot * abs c; scan(6, k -> todo = append(todo, apply(6, j -> if j == k then e#j + 1 else e#j))))));
    tot);
primes0 = toList factor n;
-- type of the finite group A^r/(im B): numbers |M/p^i M|
gtype = (B, I) -> flatten apply(primes0, pe -> (p := pe#0; k := pe#1; r := numRows B; sz := prepend(1, for i from 1 to k list ord(hc{B, (p^i)*id_(A^r)}, I));
    lg := apply(sz, s -> (c := 0; while s > 1 do (s = s // p; c = c+1); c)); d := append(for i from 1 to k list lg#i - lg#(i-1), 0);       -- d_i = number of cyclic factors of order >= p^i
    select(for i from 0 to k-1 list (p^(i+1), d#i - d#(i+1)), u -> u#1 != 0)));
xcube = {{0,0,0, 0,-(1-y),(1-z)},{0,0,0, -(1-x),0,(1-z)},{-(1-Y)*(1-Z),-(1-Z)*(1-X),-(1-X)*(1-Y), 0,0,0}};
toric3d = {{0,1-z,-(1-y), 0,0,0},{-(1-z),0,1-x, 0,0,0},{1-y,-(1-x),0, 0,0,0},{0,0,0, 1-X,1-Y,1-Z}};
layers = {{0,0,-(1-Y),(1-X)},{(1-x),(1-y),0,0}};        -- toric codes in the xy planes
-- the next three live on the lattice <xy, yz, zx>; there x, y, z stand for these three generators, so x^2 = xz/y etc. (as in models_small.m2)
tau = 1 + x + y + z; tb = 1 + X + Y + Z; checker = {{0,0,tb,tau},{-tb,tau,0,0}};
xx = x*Y*z; chamonB = {{xx + 1 - x - z*Y, x + z*Y - z - x*Y}}; chamonA = {{xx - 1 + x - z*Y, x - z*Y + z - x*Y}};
models = hashTable{"xcube" => xcube, "checker" => checker, "chamonB" => chamonB, "chamonA" => chamonA, "layers" => layers, "toric3d" => toric3d};
sigma = if models#?which then F0 transpose matrix models#which else (                 -- file: lines "column row e1 e2 e3 coefficient", last line: size
    ls := apply(select(lines get which, s -> #s > 0), s -> separate(" ", s)); sz := last ls; M := mutableMatrix(A, value sz#2, value sz#1);
    scan(drop(ls, -1), w -> (j := value w#0; i := value w#1; M_(i,j) = M_(i,j) + (value w#5) * mono{value w#2, value w#3, value w#4})); F0 matrix M);
q = numRows sigma // 2; k = numColumns sigma;
Om = F0 matrix{{map(A^q,A^q,0), id_(A^q)},{-id_(A^q), map(A^q,A^q,0)}};
eps = F0(dag sigma * Om);
<< which << " n=" << n << " t=" << tv << ": " << k << " generators, " << q << " qudits, isotropic " << inside(eps*sigma, map(A^k, A^0, 0), base) << endl;
Lperp = rdc(kerMod(eps, base), base);
<< "L = L^perp: " << inside(Lperp, sigma, base) << endl;
Zr = rdc(kerMod(sigma, base), base);                    -- relations between the generators
G = if numColumns Zr == 0 then id_(A^k) else rdc(kerMod(dag Zr, base), base);              -- L^*
relS = kerMod(hc{G, eps}, base); relS = rdc(relS^(toList(0..numColumns G - 1)), base);     -- S = A^g/im relS
g = numColumns G;
for N from 1 to Nmax do (
    I := append(base, W N);
    LNp := rdc(kerMod(eps, I), I); a := inside(LNp, sigma, I);
    ZN := rdc(kerMod(sigma, I), I); relim := inside(ZN, Zr, I);         -- relations of L_N = images of the relations of L ?
    GN := if numColumns ZN == 0 then id_(A^k) else rdc(kerMod(dag ZN, I), I);
    onto := inside(GN, hc{G, eps}, I);                                                  -- L_N^* = image of L^* (+ im eps)
    -- kernel of S -> S_N : {v : G v in im eps + I_N}  against  relS + (W-1)
    v := kerMod(hc{G, eps}, I); v = rdc(v^(toList(0..g-1)), I); ker := inside(v, relS, I);
    relN := kerMod(hc{GN, eps}, I); relN = rdc(relN^(toList(0..numColumns GN - 1)), I);
    << "N=" << N << ": L_N = L_N^perp " << a << "; relations of L_N = images " << relim << "; S -> S_N onto " << onto << ", kernel = (t^N-1)S " << ker
       << "; S_N = " << toString gtype(relN, I) << " order " << ord(relN, I) << "; S/(t^N-1)S = " << toString gtype(relS, I) << " order " << ord(relS, I) << "   (" << round(1, cpuTime()) << " s)" << endl);
