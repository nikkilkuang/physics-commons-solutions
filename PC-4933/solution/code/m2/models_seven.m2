-- usage: M2 --script models_seven.m2 A7|B7|C5|C8
-- One sector S_X = ker(omega) of the seven-planar codes of arXiv:2612.19382 (n = 2; A_7, B_7: Eq. (B21), C_5: Eq. (B22), C_8: Eq. (B23)) and its partner
-- S_Z = Ext^2(S_X, R_2), computed here (not taken from the paper).  Orientations: p_x, p_y, p_z, p_0..p_3 of that appendix.
load "safe.m2"
which = scriptCommandLine#1; n = 2; t0 = cpuTime();
R = laurent n; use R;
pl = {{{0,1,0},{0,0,1}}, {{1,0,0},{0,0,1}}, {{1,0,0},{0,1,0}}, {{1,0,1},{0,1,1}}, {{1,0,1},{0,-1,1}}, {{-1,0,1},{0,1,1}}, {{-1,0,1},{0,-1,1}}};
M = hashTable {
  "A7" => ({0,1,2,3,4,5,6}, {{1,1,1,1,1,1,1}}),
  "B7" => ({0,1,2,3,4,5,6}, apply(6, i -> apply(7, j -> if j == i or j == 6 then 1 else 0))),
  "C5" => ({0,0,0,1,1,1,2,2,2,3,4,5,6}, {{1,0,0,1,0,0,1,0,0,0,1,0,1},{0,1,0,0,1,0,0,1,0,0,0,1,1},{0,0,1,0,0,0,0,0,0,1,1,1,1},
            {0,0,0,0,0,1,0,0,0,1,1,1,1},{0,0,0,0,0,0,0,0,1,1,1,1,1}}),
  "C8" => ({0,0,0,1,1,1,2,2,2,3,4,5,6}, {{1,0,0,1,0,0,1,0,0,0,0,0,1},{0,1,0,0,0,0,0,0,0,0,1,0,1},{0,0,1,0,0,0,0,0,0,0,0,1,1},
            {0,0,0,0,1,0,0,0,0,0,1,0,1},{0,0,0,0,0,1,0,0,0,0,0,1,1},{0,0,0,0,0,0,0,1,0,0,1,0,1},{0,0,0,0,0,0,0,0,1,0,0,1,1},{0,0,0,0,0,0,0,0,0,1,1,1,1}})};
(col, mat) = M#which;
tick = s -> (stderr << "   [" << round(1, cpuTime() - t0) << " s] " << s << endl << flush);
gr = L -> matrix{apply(L, v -> 1 - mono(R, v))};                      -- the ideal (1-g : g in L) as a 1-row matrix
relQ = dsum apply(col, a -> gr(pl#a)); relG = dsum apply(#mat, i -> gr {{1,0,0},{0,1,0},{0,0,1}});
om = F0 matrix(R, mat);
H = reduceGens(mod2(om, relG), relQ); relX = reduceGens(mod2(H, relQ), zeroCols(R, numcols H)); tick("S_X: " | numrows relX | " gens, " | numcols relX | " rels");
relZ = ext2free relX; relZ = reduceGens(relZ, zeroCols(R, numgens target relZ)); tick("S_Z: " | numrows relZ | " gens, " | numcols relZ | " rels");
gX = reportRel("S_X = ker " | which, n, relX, pl, t0, "-");
gZ = reportRel("S_Z = Ext^2(S_X)", n, relZ, pl, t0, "-");
<< which << ": C_X = W1_Z: " << (gX#0 == gZ#1) << ",  C_Z = W1_X: " << (gZ#0 == gX#1) << endl;
