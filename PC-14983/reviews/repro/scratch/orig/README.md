# PC-014983 — Topological moduli in local unfoldings of a single planar equilibrium

**Status of the claim: see `status.json` (field `claim`).** While the fresh-context reviews are not finished the claim is "none yet".

## Result in a few lines
Give x the weight 1 and y the weight 2. Consider smooth 12-parameter families of planar vector fields whose central field has at O the
principal part with three invariant parabolas y=c_i x² (c_1<c_2<c_3) and first integral Π|y−c_i x²|^{l_i}, l_i>0, with
l_3²>l_1l_2 and l_1²>l_2l_3, and which are transversal to this class (codimension 12). These families form a nonempty open set, and

  m = | ln( ln(l_3²/(l_1l_2)) / ln(l_1²/(l_2l_3)) ) |

is a continuous nonconstant function on it that takes equal values on moderately equivalent local families. So the answer to the question is
"yes", with k=12. Only the weak equivalence of the nearby fields and the localisation at the equilibria (continuity at O) are used.

- Exact statement and full proof: `solution/solution.md` (sections 0–5), conditions, example, numerics, literature: section 6.
- Open part addressed: existence of a finite k and an open set of families whose *local* families (near one equilibrium) have a modulus
  (last problem of arXiv:1506.06797, subsection "Numeric and functional invariants in local and semilocal bifurcations").
- Known before: numeric and functional invariants for families on the sphere (arXiv:1506.06797) and, for *semilocal* families near polycycles, a numeric invariant for a
  polycycle with five vertices (Dukov–Ilyashenko 2021) and a functional one for a polycycle with nine edges (Ilyashenko 2025, doi:10.1134/S1560354725040112; both quoted from the
  abstract of the latter). Not known, as far as I found: any such result for *local* families at one equilibrium. The mechanism of the two sequences of sparkling connections is taken
  from arXiv:1506.06797; new is the class of central fields for which it is forced near one equilibrium (section 6.5).

## Method
1. In the unfolding there is exactly one curve 𝐓 of parameters where the field has two six-sector saddles joined by three connections
   ("double eye"); uniqueness by contact functions of the three parabolas.
2. Near 𝐓 both points split into triangles of saddles; if all nine possible connections are present (𝐓'), the triangles are nearly straight and
   the six saddle exponents are close to ratios l_i/l_j.
3. Near 𝐓' there are fields with a "hidden" pair of polycycles with a common edge, one attracting and one repelling, each with a winding
   separatrix. The relative density of the two sequences of sparkling connections (Ilyashenko–Kudryashov–Schurov mechanism) is
   ln λ(γ)/|ln λ(γ')|; it is preserved by the parameter homeomorphism h, and in the limit it gives A_1/A_2 or A_2/A_1.

## Files
- `solution/solution.pdf`: the complete text, 29 pages, typeset formulas, **easiest to read**. `solution/solution.md`: the same text as plain Markdown/Unicode (this is the
  version the referees read); `solution/solution.html`: the same for a browser. All three are built from `solution/part*.md` by `solution/build.py` and `solution/build_typst.py`; the
  second one checks that the finished PDF contains exactly the characters of the source.
- `solution/code/` programs and logs, `solution/M1_candidate.md` milestone 1.
- `solution/OVERVIEW.md` two-page guide through the proof: chain of parameter sets with dimension counts, key formulas, where to look first for an error.
- `reviews/` reports of fresh-context referees (first round R1–R3 on `v1`, second round R4, R5 on `v2`, R6 on `v3`, R7 on the changes in `v4`, R8 on the changes in `v5`), their briefs, and the frozen versions they read.
- `plan.md` checklist, routes, obstruction notes; `log.md` time-stamped log; `notes/` working notes; `status.json`.
- `sources/` downloaded arXiv sources and saved article texts; `scripts/` helper programs (literature queries, text and link checks). Not needed for the proof or its checks.

## Reproduce
```
cd solution/code
./run_quick.sh                    # the seven quick checks below at once, ~15 s; prints PASS/FAIL (every script stops with an error if a check fails)
python3 check_algebra.py          # exact checks of the formulas and of condition (B), ~10 s
python3 check_example.py          # closed form of the curve T for the explicit family, exact, few s
python3 check_three_parabolas.py  # remark in 6.3: points of T' from three interlacing parabolas, exact, few s
python3 check_T_combos.py         # finite case check for Lemma 4, <1 s
python3 check_graph.py            # combinatorial data of sections 3.2, 3.4, 4 (cyclic orders, corners, walks, time reversal), exact, ~7 s
python3 check_melnikov.py         # Lemma 6 against difference quotients, few s
python3 check_dulac.py            # estimates (4.1) for correspondence maps: normal form (exact) and numerical test, few s
python3 check_double_eye.py       # double eye with terms of higher degree, ~50 s (log: double_eye.log)
python3 check_triangles.py 0.05   # nine connections near the double eye, ~20 s, 16 processes (logs: tri_d*.log)
python3 run_hidden_pair.py 200 3,1,4 40 0.5 a 9 > hp_a.log       # numerical illustration of Prop. 5, ~1.5 min, 9 processes; writes hp_a.json
python3 run_hidden_pair.py 200 4,1,3 40 0.5 b 9 > hp_b.log
python3 run_hidden_pair.py 200 1.5,1,1.7 80 0.5 c 9 > hp_c.log   # ~1 min
python3 make_figures.py; python3 make_figures2.py   # Figures 1-3
```
Outputs of my runs are stored next to the scripts (`*.log`, `hp_*.json`).
Needs Python 3.12, sympy, numpy, scipy, gmpy2, matplotlib. To rebuild the text: `cd solution; python3 build.py; python3 build_typst.py` (needs markdown-it-py, typst 0.15, pymupdf; ~3 s).

## Limitations
- The solution was written by an AI agent, and all reviews in `reviews/` were made by other AI agents started with a fresh context (they saw only the written files), not by human experts; an expert
  reading is still needed.
- k=12 is not claimed to be minimal; one numerical modulus only, no functional invariants.
- The numerics illustrate Propositions 1–3 and 5 in examples; they are not part of the proof. No numerically verified condition enters the proof.

## Sources (opened; full list at the end of `solution/solution.md`)
- N. Goncharuk, Yu. Ilyashenko, *Large bifurcation supports*, <https://arxiv.org/abs/1804.04596> (v3; definition of moderate equivalence).
- Yu. Ilyashenko, Yu. Kudryashov, I. Schurov, *Global bifurcations in the two-sphere: a new perspective*, <https://arxiv.org/abs/1506.06797> (v2; the question; the
  mechanism of two sequences of sparkling connections; the estimates (4.1) for correspondence maps, for which section 4 of the solution also contains a direct proof).
- Yu. Ilyashenko, *Functional invariants in semilocal bifurcations*, <https://doi.org/10.1134/S1560354725040112> (abstract and reference list only; semilocal results known before).
- Standard theorems: statements compared with the Wikipedia articles named (with URLs) at the end of `solution/solution.md`; the few textbook facts used without opening a source are
  listed there separately.
