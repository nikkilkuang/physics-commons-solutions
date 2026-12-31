import subprocess
p='reviews/R15_complete_v11.md'
s=open(p,encoding='utf-8').read()
now=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
R=[
("Work on 2026-12-31, 04:27-05:10 UTC.",
 f"Work on 2026-12-31, 04:27-{now} UTC; sections 1 to 6.2 of the text were read twice."),
("four pages of `solution/solution.pdf`","pages 8 and 11 of `solution/solution.pdf`"),
("(Equivalently: index -2 means h = 6+e, and there are only six half-lines.) The same holds at q.",
 "The shortest reason uses only what the text has just shown: at the three roots n_p' G_p > 0, so with c' = -d x n_p(c) and x' = d² x² G_p(c) the angular and the radial rate have opposite signs. At q the same follows from n_q' G_q < 0."),
("98 converged cases, all with straight sides (deviation <3e-8), Omega inside, exponents l_i/l_j (relative error 1e-8).",
 "116 starts, of which 98 converged, all with straight sides (deviation <3e-8), Omega inside, exponents l_i/l_j (relative error about 1e-8). The other 18 starts did not converge and say nothing."),
("Indices of the double and triple zeros confirmed numerically (`g_degenerate.py`).",
 "Indices of the double and triple zeros confirmed numerically (`g_degenerate.py`, 226 random cases of each kind; two of the double zeros needed a smaller circle)."),
("Numerical test (`i_rank.py`): scaled 9×9 matrix of the gaps for triangles of size 0.3 to 0.02: the blocks at p and q decouple, the derivatives of the kappa-gaps with respect to the triangle parameters tend to 0, and the determinant tends to 6.4e-4, not to 0.",
 "Numerical test (`i_rank.py`; integrable field, d = 1 only): the determinant of the scaled 9×9 matrix of the gaps is 0.00348, 0.00092, 0.00070, 0.00065, 0.00064 for triangles of size 0.3, 0.15, 0.08, 0.04, 0.02, so it does not tend to 0. Comparing the matrices at sizes 0.3 and 0.02, the coupling between the blocks at p and q and the derivatives of the kappa-gaps with respect to the triangle parameters become small. For a non-integrable field I checked only that the nine gaps have rank 9 at one point of T' (`m_run1.py`)."),
("- model with exact power maps, random constants, exponent errors 0.1 %, 378 random l in Lambda (`k_levels2.py`): w, w_2, w', w'_2 behave as claimed. Eight cases first failed for lack of digits; the four of them that I repeated with 15000 digits are correct, and in all eight one of the return exponents is the largest of the sample.",
 "- model with exact power maps, random constants, exponent errors 0.1 %, eta = 150, 378 random l with l_3² > 1.1 l_1 l_2 and l_1² > 1.1 l_2 l_3, two turns (`k_levels2.py`): w, w_2, w', w'_2 behave as claimed in all cases. 370 cases were settled with 1200 digits. The other eight (one return exponent between 8.7 and 14.8) failed with 1200 digits and are correct with the same data and 45000 digits (`k_levels5.py`). The test is not sharp: three of five l outside Lambda pass it too. So it supports the geometry of the passages; R(t)<t rests on the derivation of (4.4), not on this test."),
("Same picture for l = (3,1,4) and (2.4,1,1.9), as far as double precision reaches.",
 "All this over the two turns that were computed. For l = (3,1,4) w' keeps its walk for two turns and w for one; for l = (2.4,1,1.9) it is the other way round (`m_run2b.py`). In both cases the walk is lost directly after a section where the computed distance to E is 3e-15 to 6e-15, i.e. by rounding."),
("Model test (`l_sparkle.py`): no sparkling connection for eps<0; for eps>0 both sequences,",
 "Model test (`l_sparkle.py`): for eps = -e^{-60} and -e^{-200} w and w' keep their walks for the five turns computed; for eps>0 both sequences appear,"),
("On the real field (`m_run3.py`): for eps<0 w and w' keep their walks, for eps>0 both leave after a number of turns that grows as eps -> 0.",
 "On the real field (l = (2,1,2.2), eta = 14, gap measured on I->S_1; `m_run3.py`, `m_run4.py`, `m_run5.py`): for eps>0 both leave, after a number of turns that grows as eps -> 0 (w: 0 to 2, w': 1 to 3 for eps from 1e-2 to 1e-9). For eps<0 both keep their walks for the four turns computed if 1e-6 <= |eps| <= 3e-4. Outside this range they do not, for two reasons that do not touch the proposition. For |eps| <= 1e-7 a walk is lost at a decision with a computed distance below 1e-14 (rounding). For eps = -1e-3 w' changes its walk after one turn: this happens as soon as |eps| exceeds about 0.15 to 0.25 of the distance at which E passes I (same ratio for eta = 8, 11, 14), and the text chooses N_0 small compared with exactly this distance (end of (1))."),
("so this does no harm. Confirmed on real fields.","so this does no harm. On real fields confirmed for the one or two turns that double precision allows."),
("- My tests on real fields use double precision, i.e. about one to two turns of w and w'. They support the geometry of Propositions 5 and 6, not the asymptotics; those were tested only in the model with power maps.",
 "- My tests on real fields use double precision, i.e. one to two turns of w and w' for Proposition 5 (three choices of l) and up to four for Proposition 6 (one l, one eta). They support the geometry of Propositions 5 and 6, not the asymptotics (4.6), (4.7); those were tested only in the model with power maps, where the ratios come out by construction.\n- Checked by derivation only, without any computation of mine: Lemmas 2, 3 and 7, the logic of Lemma 9, the winding numbers in Proposition 2, the proof of (4.1), section 5 with Lemma 12, and 6.2."),
("- Of the typeset version I looked at two pages closely (8 and 11); they agree with the source.",
 "- Of the typeset version I looked at two pages (8 and 11); they agree with the source. The other pages were not compared.\n- Procedure: two short `python3 -I` commands that searched `largeSupports.tex` were started from inside the download directory instead of from another one. They only read that file and wrote nothing."),
]
for a,b in R:
    n=s.count(a); assert n==1,(n,a[:70])
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
print('replacements',len(R),'time',now,'bytes',len(s.encode()))
