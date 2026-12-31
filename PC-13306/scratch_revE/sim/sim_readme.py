"""README and status changes that go with Section 8. To be run only after review D has passed and Section 8 is in solution.md. Usage: python3 drafts/apply_section8_readme.py [--write]"""
import sys,json,subprocess
W='--write' in sys.argv; now=subprocess.check_output(['date','-u','+%Y-%m-%dT%H:%M:%SZ'],text=True).strip()
P='scratch_revE/sim/README.md'; s=open(P,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
sub("So the answer to the question in `task.md` is **yes**.","""**Explicit form.** A second, direct proof gives explicit powers of the gap (`solution.md`, Section 8): a rate in (a), and an explicit example for (b), namely two touching unit discs, one of them with small bumps at x_k = 2^(−2^(k+3)). The same example works for all α ∈ (0,1/6] and all θ₁θ₂ > 0 (Corollary 8.2). The rate is very weak, see Limitations.

So the answer to the question in `task.md` is **yes**.""")
sub("Part (b) superposes such bumps at a sequence of scales chosen inductively.\n","""Part (b) superposes such bumps at a sequence of scales chosen inductively.

The second proof (Section 8) does not pass to a limit. It pairs the rescaled curvatures with a solution of the adjoint linear equation, run backwards in time. This pairing changes only by explicit powers of the gap, although it would have to
be large at time 0 and small at the final time.
""")
sub("| `solution/solution.md` | statement and proof |","| `solution/solution.md` | statement and two proofs (Sections 2–4; Section 8 with explicit powers of the gap) |")
sub("`solution_v1_reviewed_by_C.md` by C)","`solution_v1_reviewed_by_C.md` by C, `section8_v0_reviewed_by_D.md` by D, `solution_v3_reviewed_by_E.md` by E)")
sub("`scratch_revA/`, `scratch_revB/`, `scratch_revC/`)","`scratch_revA/`, `scratch_revB/`, `scratch_revC/`, `scratch_revD/`, `scratch_revE/`)")
sub("# two_patches.py: alpha th1 th2 gap b tau_max threads","""# Section 8
python3 duality_defect.py        # defect of the dual identity as the gap closes, with controls (30 s)   -> out_duality_defect.txt
python3 dual_function.py         # dual function: (8.2), (8.4), conservation (96 s)                      -> out_dual_function.txt
python3 check_explicit_datum.py  # hypotheses for the explicit datum, multiprecision (21 s)              -> out_check_explicit_datum.txt
python3 lambda_finite_gap.py     # finite-gap error of the drift coefficient                             -> out_lambda_finite_gap.txt
python3 check_exponents.py       # all comparisons of powers of the gap, exact rational arithmetic (1 s)  -> out_check_exponents.txt
# pairing along the nonlinear flow: alpha th1 th2 gap b tau_1 threads [node density factor] [time step] [nobase]
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-4 0.1 8 5                 # 28 s   (also gap 1e-3)  -> out_pairing_a.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-5 0.1 8 8 1 0.2 nobase    # 61 s                    -> out_pairing_b.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-5 0.1 8 8 0.5 0.2 nobase  # 16 s   half the nodes  -> out_pairing_d.txt
python3 pairing_nonlinear.py 0.16666666666666666 1 1 1e-6 0.1 8 10 0.5 0.2 nobase # @TIME_C@                -> out_pairing_c.txt

# two_patches.py: alpha th1 th2 gap b tau_max threads""")
sub("- (b) is not explicit: the scales come from a compactness argument. The data in (b) are H² but have unbounded curvature at the contact point. Nothing is claimed for smoother data.",
    "- The exponents in Section 8 are explicit but not optimised, and its constants C_*, ε_* are not computed. The explicit rate is very weak: for α = 1/6 and bounded curvature the Ḣ² norm is shown to exceed Λ = δ^(−1/360), so Λ = 2 needs δ = 2^(−360). The scales in the explicit example are extremely small: for α = 1/6 the condition of Corollary 8.2(b) first holds at x₈ = 2^(−2048). The data in (b) are H² but have unbounded curvature at the contact point. Nothing is claimed for smoother data.")
# two runs quoted in Section 6, item 4, whose commands were missing in the README
sub("python3 two_patches.py $A 1 -1 1e-4 0.1 12 5                # 23 s   opposite signs: later growth of the base flow (see solution.md, Section 6)\n",
    "python3 two_patches.py $A 1 -1 1e-4 0.1 12 5                # 23 s   opposite signs: later growth of the base flow (see solution.md, Section 6)\npython3 two_patches.py $A 1 -1 1e-3 0.1 4 2                 # 5 s    the same at gap 1e-3\n")
sub("python3 two_patches.py 0.1 1 1 1e-5 0.1 8 4 0.5             # 61 s   alpha = 0.1\n","python3 two_patches.py 0.1 1 1 1e-4 0.1 12 5                # 23 s   alpha = 0.1\npython3 two_patches.py 0.1 1 1 1e-5 0.1 8 4 0.5             # 61 s\n")
if '--time' in sys.argv: s=s.replace('@TIME_C@',sys.argv[sys.argv.index('--time')+1])
d=json.load(open('scratch_revE/sim/status.json')); d['updated']=now
def dsub(o,k,a,b): assert o[k].count(a)==1,(k,a[:60]); o[k]=o[k].replace(a,b)
dsub(d,'headline','(norm inflation).','(norm inflation). Two proofs; the second has explicit (but very small) powers of the gap and one explicit example for all alpha and all theta1*theta2>0 (two touching unit discs, one with small bumps).')
dsub(d,'verified',' Algebra by sympy;',' Section 8 (second, direct proof with explicit powers of the gap and an explicit datum) checked by a fourth fresh-context reviewer, D (reviews/review_D_error_control.md); the repaired and integrated text, with a new explicit datum, checked by a fifth, E (reviews/review_E_integration.md). Algebra by sympy;')
dsub(d['milestones'][1],'evidence','with errors that vanish as the gap tends to 0; qualitative, by compactness, no explicit rate)','with errors that vanish as the gap tends to 0; qualitative, by compactness), and Section 8, Proposition 8.1 (the same with explicit error control: powers of the gap)')
dsub(d['milestones'][1],'evidence','passed reviews A, B and C in reviews/','passed reviews A, B, C, D and E in reviews/')
i=[k for k,x in enumerate(d['open_issues']) if x.endswith('explicit thresholds')]; assert len(i)==1
d['open_issues'][i[0]]=d['open_issues'][i[0]].replace('explicit thresholds','numerical values of the constants in Section 8')
if '--preview' in sys.argv: open('scratch_revE/sim/README_prev.md','w',encoding='utf-8').write(s); json.dump(d,open('scratch_revE/sim/status_prev.json','w'),indent=1,ensure_ascii=False); print('preview written to drafts/README_candidate.md, drafts/status_candidate.json')
elif W: open(P,'w',encoding='utf-8').write(s); json.dump(d,open('scratch_revE/sim/status.json','w'),indent=1,ensure_ascii=False); print('written')
else: print('dry run ok',len(s))
