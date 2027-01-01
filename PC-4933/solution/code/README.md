# Code for PC-004933

`./run_all.sh` recomputes the numbers of `../solution.md`, Section 10, except those of the part `verylong` and the counts that are attributed there to the reviewers R4, R8 and R9. The parts `models`, `twisted`, `compact`, `braiding`, `delta`, `phi`, `A`, `B`,
`closed`, `long` can be run separately (`closed` and `long` after `A` and `B`). On 16 cores `models`, `twisted`, `compact`, `A`, `B`, `closed` take between 15 s and 2 min each, `braiding` and `delta` between 1.5 and 4 min each, `phi` about 8 min, and `long` (the
random cases that hit the limit of 12 s, now with a limit of 120 s) about 5 min. `./run_all.sh verylong` has to be started separately after that. It takes about 2 h (at most 7 processes) and
adds the random cases that need more than 120 s (limit 2 h per case) and two larger codes: the X-cube with condensation in all three orientations (`xcube 4 2 bbb 2`) and the one-generator
code (8,4,3) in the reviewer's program. `./run_all.sh report > results/summary.txt` writes the summary; cases that were not run or did not finish are listed there.
Requirements: Python 3.12 with numpy and python-flint 0.9.0; Macaulay2 1.26.11 and Singular 4.4.1 (here from the PyPI packages
`passagemath-macaulay2` and `passagemath-singular`).

**Program 1** (Python; input: the plane-charge constraint matrices printed in arXiv:2412.14320 and arXiv:2612.19382)
* `zn_lattice.py`: exact linear algebra over Z_n (n composite allowed), class `PlaneCharge` with C, W_1.
* `plane_charge_models.py {small|seven|fcc|all} n1,n2,...`: the models.
* `test_zn_lattice.py`: checks of the linear algebra against python-flint and brute force.
* `check_xcube_pairing.py`: the explicit isomorphism (4.3) for the X-cube, hand formula against the sums.
* `check_compactified_braiding.py`: the X-cube compactified along t (Section 8): the braiding on S/(t^N-1)S is nondegenerate, N = 1..5.
* `check_residue.py`: the residue form in the proof of Proposition 12, part (b), on random exponents.
* `check_section9.py`: the abstract p-theories of Section 9 (axioms, Lemma 11 and formula (8.2) on random elements; C, W_1 and the orthogonal
  complement of W_1 by enumeration).
* `check_compactification.py`: Proposition 13 on two examples of Section 9 (the first and the third): (a) all phases that an anyon whose translate differs from it by a point sector can see on the neutral arrays of W_1^perp, by solving the linear
  equations over Z_n: none if n | m, and some if not; (b) example (i) after the proposition, an extra anyon that sees these arrays when gcd(3m,n) = 1; (c) example (iii), a nondegenerate braiding
  in which a neutral array becomes trivial although it does not lie in (t^m-1)S.
* `check_lines.py`: Lemma 14 (groups of lines) from the definitions: all lines enumerated for subgroups of small groups A^l, and random groups of lines by linear algebra over Z_n.

**Program 2** (Macaulay2; input: stabilizer maps; for the FCC model and the seven-planar codes one sector S_X as a module, for the latter given by the
matrices A_7, B_7, C_5, C_8 of arXiv:2612.19382, as in Program 1)
* `m2/safe.m2`: sectors S = Ext^1(P/L,R_n), Lagrangian test, S_a, K_a = ker(alpha_a), C, W_1, certificates. Only Groebner bases, syzygies and
  reductions; every reduction of a generating set is verified.
* `m2/bug_mingens.m2`: why: `mingens`/`trim` of Macaulay2 1.26.11 can lose generators over rings built as ZZ[..]/(n,..), n prime or composite. No program
  here calls them. (`syz` calls `mingens` for homogeneous input only; the rings used here are not homogeneous.)
* `m2/compact2d.m2 n model Nmax t1 t2 t3`: the two-dimensional code obtained by identifying the points that differ by t^N (Section 8, "For Pauli codes these are all anyons of the two-dimensional code"), for any n. Tests L_N = L_N^perp, and that
  the map S -> S_N is onto with kernel (t^N-1)S; prints both groups. Written by reviewer R16, with explicit relations over ZZ[..], only `gb`, `syz` and `%`. The model `toric3d` is a control: the three-dimensional toric code is not planon-modular, and there both
  statements are false. `m2/gens/`: generators of the codes `models_onegen.m2 4 2 2` and `9 3 2`, written by a variant of that program.
* `m2/models_small.m2 n {tc|aniso|xcube|checker|xcube4|chamonA|chamonB|fcc}`, `m2/models_seven.m2 {A7|B7|C5|C8}`.
* `m2/models_twisted.m2 {aniso|xcube} n c spec k`: twisted codes. In every k-th plane of an orientation with letter b the planons c(d+e) are condensed
  (letters d, e: only c d or c e; 0: nothing). `aniso 4 2 b0 2` is the shortest non-CSS case; k=1 is a control that is not Lagrangian.
* `m2/models_onegen.m2 n c k`: a non-CSS code with one generator per cell, planons c p condensed in every k-th plane; C has mixed exponents.
* `m2/random_tests.m2`, `m2/gen_random.py`, `m2/gen_randomB.py`: random tests A and B (one Macaulay2 file per case); `count_random.py`: counts, among them the number of
  orientations in test A (with two orientations C = W_1 is elementary, Section 9 of `solution.md`).
* `m2/closed_random.py`: test A once more with closed formulas for S_a and K_a (proof at the end of this file). It finishes all 240 cases in less than a minute, also the three that the general
  program does not finish within 2 h; `compare_closed.py` compares the two programs.
* `m2/check_rees.m2`: Ext^2 by Rees' lemma against a direct free resolution.

**Program 3** (Python and Singular; `singular/check_twisted.py {aniso|xcube} n c spec k`): the twisted codes again. The implementation is independent of
Program 2 (string operators derived by hand, module algebra in Singular); the method is the same, S_a and K_a are taken from Lemma 1.

**Reviewer's program** (`r5/`, Macaulay2; written by reviewer R5, a separate agent that had also read Programs 1-3; it shares no code with them. The
files are unchanged; only `t_onegen.m2`, a driver for the one-generator codes, was added by us): starts from the stabilizers, solves for the string operators of every planon, forms closed loops, takes
the braiding with all sectors from the stabilizers, and computes K_a as the kernel of this braiding. It uses neither Lemma 1 nor any duality. It also
computes topological spins of planons. Output in `results/braiding/`; `r5/snf.py` gives the group types.

**The form delta and the pairing (8.5) of Section 8** (`delta/`): `delta/delta_lib.m2` is appended to a copy of `r5/r5_lib.m2` and replaces its function `analyze` by a version
that also computes delta_a by formula (8.2), from the closed loops and the measured braiding; the drivers `r5/t_*.m2` are used unchanged. `delta/delta_check.py`
tests that delta is alternating and nondegenerate on D (|D_a| comes from Groebner bases, the rank of delta from Smith forms), that W_1 is isotropic, and that
|W_1|^2 = |D|, i.e. W_1 is equal to its orthogonal complement. Control: with the sign of one delta_a reversed, W_1 is isotropic only if 2 delta_a = 0.
`delta_lib.m2` also tests the symmetry (P3) of the braiding of planons with planons and the crossing formulas (6.2). Output in `results/delta/`.
`delta/phi_lib.m2` (used in the same way, part `phi`) computes the pairing (8.5) of all sectors in the proof of Proposition 12 (hat beta in the text, `b` in the program) and tests that it is well defined,
that x -> b(x,.) is injective and onto Hom(bar S, R'), and that on planons b is given by the closed loops, i.e. by the braiding (6.1). Equal factors of f_1 and f_2 are taken only once (allowed, see the proof), and the
basis t, e_1, e_2 is chosen such that their degrees are small. 7 of the 60 runs need more than 400 s or 5.5 GB and are listed as not finished in the summary. No program here evaluates the isomorphism Phi itself; reviewer R9 did this
with a separate program. Output in `results/phi/`.

**Programs of the reviewers R8 and R9** (`reviewers/`; Python; written by two further agents, no common code with the programs above; unchanged except for one path). `reviewers/run.sh J` runs them with J processes (about 10 min for J = 5) and writes
the totals to `results/reviewers/summary.txt`. R8: Lemma 11 and Theorem B on 2400 random abstract p-theories, W_1 = W_1^perp for 360 random non-CSS codes with one generator, and the construction of Proposition 12 for random codes of this type
(their number depends on the speed of the machine: 92 passed and 13 were abandoned after 25 s in the review, 98 and 12 in the run stored here). R9: the isomorphism Phi of Proposition 12 in 65 cases, compared with the braiding (6.1), W_1 = W_1^perp from
(6.1) and (8.2) for 10 codes, and negative controls. (The programs of reviewer R4 for five condensed codes are not included.)

**Columns of the output.** LAG (L = L^perp), CSS (L generated by its X-type and Z-type elements), PMOD (the intersection of the K_a is 0), TRIV (T_a acts
trivially on S/K_a), UNI (see below), FIN (no nonzero finite submodule, i.e. no fully mobile sector; tested by the vanishing of an Ext^3 of S[p] over
F_p[T] for the primes p dividing n; in test B by Ext^3(S,R_n) = 0 over R_n itself, which is sufficient: for a finite submodule N of S the map
Ext^3(S,R_n) -> Ext^3(N,R_n) is onto, because Ext^4 = 0 (Lemma 8), and Ext^3(N,R_n) = Hom(N,Z_n) (Lemma 6(2)) is not 0 if N is not 0).

**Why PMOD = TRIV = FIN = true certifies a planon-modular theory** when S = E^2(S) (Lagrangian codes). By TRIV and FIN, 1-g is injective on S/K_a (which is
isomorphic to alpha_a S) for g transverse to a: the kernel is a finitely generated module over a finite ring. With PMOD the proof of Lemma 1(3) then shows
that the T_a-invariant elements are the a-oriented planons and are the intersection of the K_b, b != a, and that there are no planons of other orientations.
The pairing <p,x>_a = Phi(x)(p) satisfies (P1), (P2), (P4), and by the argument of Lemma 4(2) its kernel is K_a. FIN cannot be omitted: for
S = R_9/(3(1-x^2), (1-y)(1-z), (1-z)(1-x), (1-x)(1-y)) PMOD and TRIV hold, but 3(1-x) is fully mobile (example of reviewer R2). Program 3 does not compute
FIN; for the twisted codes it is computed by Program 2.

**When the given subgroups T_a are too large by a finite index (UNI).** The generators may then act on S/K_a unipotently instead of trivially. This happens in
test A when several pairs of factors span the same plane. It does not mean that the theory is not planon-modular (an earlier version of this code said so,
wrongly; found by reviewer R5). For such cases let b_a = prod_{b != a} (1-g_ab), K_a = ker(b_a^N) for N large (the kernels become stable), and suppose
PMOD, FIN, and (1-g)^e S in K_a for all generators g of all T_a (UNI = the smallest such e). Put M = n (e-1)!.
* T_a^M acts trivially on S/K_a: binomial(M,k) = 0 mod n for 0 < k < e, because k binomial(M,k) = M binomial(M-1,k-1).
* S/K_a is isomorphic to b_a^N S, so it has no nonzero finite submodule, and 1-g^M is injective on it for every g transverse to a, as before.
* So K_a is also the kernel of b'_a = prod_{b != a} (1-g_ab^M): b'_a acts as 0 on S/K_b for b != a and injectively on S/K_a; now use PMOD.
So PMOD, TRIV and FIN hold for the subgroups T_a^M, and C, W_1 do not change under coarsening. The programs compute C and W_1 from these K_a and from
S_a = intersection of the K_b, b != a.

A failed certificate only means that a case was not tested. In the published runs no certificate fails.
Which random cases finish within the time limits depends on the machine.

**Closed formulas for test A (part `closed`).** Let S = R/(F,H), R = Z_n[T], F = prod_i (1-u_i), H = prod_j (1-v_j), u_i = e_i g_i, v_j = f_j h_j with units e_i, f_j of Z_n and g_i, h_j in T, no g_i
parallel to an h_j. For a plane a = span(g_i,h_j) let F_a (H_a) be the product of the factors 1-u_i (1-v_j) with g_i in a (h_j in a), and F = F_a F^a, H = H_a H^a. Claim: the orientations of S are these planes a, S is
planon-modular (K_a as defined under UNI above), S_a = F^a H^a S and K_a = (F_a,H_a) S. Hence W_1 = R/(F, H, F^a H^a : a) and C = coker(R -> sum_a R/(F_a,H_a)).
* If P is a product of some of the factors 1-u_i and P' of some of the 1-v_j, then (P,P') has height 2: modulo a prime p | n and one factor of each kind, g_i and h_j become constants, and what is left has dimension 1. R is Cohen-Macaulay, so
  P, P' is a regular sequence in both orders, and all associated primes q of R/(P,P') are minimal: each contains p, some 1-u_i and some 1-v_j; say that q belongs to the plane span(g_i,h_j). In the domain R/q a translation g has finite order
  if it lies in this plane, and otherwise it is transcendental over F_p. So q belongs to one plane only, and if g_k (h_k) is not in it, then 1-u_k (1-v_k) and 1-g_k are not in q.
* An element of S is 0 if it vanishes in the localizations S_q at the associated primes q of S. At a prime q that belongs to a, F^a and H^a are units, so F_a = H_a = 0 in S_q and S_q = (R/(F_a,H_a))_q. As all associated primes of
  R/(F_a,H_a) belong to a, the kernel of S -> prod_{q belongs to a} S_q is (F_a,H_a) S.
* This kernel is K_a: with b_a = prod_{b != a} (1-g_ab) as above, b_a is a unit in S_q if q belongs to a, and nilpotent there if q belongs to some b != a (a power of g_ab is 1 in the residue field, and after replacing T_b by a subgroup of finite
  index 1-g_ab lies in q), so b_a^N x = 0 for large N if and only if x vanishes at all q that belong to a. The intersection of the K_a is 0, because x is 0 if it vanishes everywhere.
* If x in S is fixed by a subgroup of finite index of the plane lattice of a, choose g in it that lies in no other plane b. 1-g is a unit in S_q for q in b != a, so x vanishes there, and F_a x = H_a x = 0, since this holds at all q. From F_a x = 0 and the
  regular sequence H, F_a: x = F^a y. From H_a F^a y in (F,H) and the regular sequences H, F^a and F_a, H_a: y in (F_a, H^a), so x in F^a H^a S. Conversely F^a H^a S is killed by F_a and H_a, and the lattice of a acts on R/(F_a,H_a) through a finite
  group, because F_a and H_a generate an ideal of finite index in the group ring over Z_n of this lattice. If the plane a is not one of the span(g_i,h_j), the same argument shows x = 0.
