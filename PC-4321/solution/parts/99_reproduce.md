---

## Reproduction

All commands from `solution/code/`; Python 3.12 with numpy, scipy, sympy, mpmath, and python-flint (0.9.0) for `thmB_lambda1_proof.py`, `thmM_*.py` (except `thmM_equations.py`), `deform_typeII.py`, `thmF_double_cs.py`, `numN_flow.py`, `numN_eval.py` and `numN_scan.py run`. On a machine that is otherwise idle each command takes less than about 30 s (`thmB_lambda1_proof.py` uses 12 processes), `thmE_monotone.py`, `thmF_modes.py near`, `thmK_equations.py` and `thmL_equations.py` about a minute, `thmF_modes.py near zd … 12` and `thmG_families.py num` about a minute, `thmG_families.py mag` 10 to 15 minutes for each λ, `thmH_zero_dipole.py cas` 6 minutes, `thmJ_local_rigidity.py` 1.5 minutes, `thmK_coincidences.py` and `thmK_rational_search.py` 1 to 2 minutes for each command (`den` with 8 processes), `thmM_equations.py` 8 minutes, `thmM_ball.py` and `thmM_large_n.py` 1.5 minutes each, `thmM_family.py discs 13` 13 minutes and `thmM_orders.py 14 1 59` 6 minutes (the first number is the number of processes), `thmM_family.py members` 2.5 minutes, `thmM_members.py 14 1 59` 45 to 65 minutes, `thmM_tests.py` about a minute, `numN_flow.py` 4 to 8 minutes with NPROC=9, `numN_eval.py report` with `:R` half a minute, `outside` 2 to 3 minutes; `code/README_codes.md` says what each script checks.

    python3 nh_reduction_check.py ; python3 nh_vframe_check.py suff ; python3 nh_vframe_check.py nec
    for p in A B C0 C1 D+ D- E; do python3 m1_known_solutions.py $p; done
    python3 thmA_cas.py ; python3 thmA_flow.py
    for p in 1 3 4 5; do python3 thmE_cas.py $p; done ; python3 thmE_planar.py ; python3 thmE_monotone.py
    for c in II-a II-b II-0 I-ex I-1 I-2 I-s I-s3 I-s4; do python3 thmE_series.py $c; done
    python3 thmD_identities.py ; python3 thmB_perturbation.py
    python3 thmB_lambda1_proof.py eqs ; for g in 0.28 0.30 0.32 0.35; do python3 thmB_lambda1_proof.py $g; done ; python3 thmB_lambda1_numerics.py
    python3 deform_lin.py
    for t in btz dyon; do for l in 0 1 gen; do for n in 1 gen; do python3 deform_spectrum.py $t $l $n -v; done; done; done
    python3 deform_checks.py ; python3 deform_waves.py
    for l in 0 1 gen; do for n in 1 gen; do python3 deform_typeII.py $l $n; done; done ; python3 deform_typeII_check.py 1 ; python3 deform_typeII_check.py -1
    python3 thmF_riccati.py ; python3 thmF_orthogonal.py ; python3 thmF_modes.py test 0.6 2.3 ; for q in "1 0.7" "0.5 0.35" "0 0.9" "1.3 1"; do python3 thmF_modes.py exact $q; done ; python3 thmF_noreflection.py ; python3 thmF_noreflection.py modes
    for l2 in 1 1/4 0; do python3 thmF_double_cs.py $l2 40 40; done ; for l in 1 0; do python3 thmF_finite_order.py $l 4; done ; python3 thmF_finite_order.py 99/100 1 ; python3 thmF_first_order.py
    python3 thmG_families.py cas ; python3 thmG_families.py num 1 1 0.02 0.04 ; python3 thmG_families.py num 1 -1 0.05 0.08 0.1 ; for l in 0 1 -1; do python3 thmG_families.py mag $l 0.02 0.05; done
    for c in red cas sign; do python3 thmH_zero_dipole.py $c; done ; python3 thmH_numerics.py 40 8.6 0.20 0.23 0.26 ; python3 thmH_numerics.py 36 8.6 0.06 0.08 0.10 0.12 ; python3 thmH_numerics.py exc 40
    python3 thmJ_local_rigidity.py ; python3 thmJ_local_rigidity.py coef
    python3 thmL_equations.py ; python3 thmK_equations.py ; python3 thmK_tests.py flat ; python3 thmK_tests.py ads ; for l2 in 1 1/4 0; do python3 thmK_coincidences.py $l2 150 151 2000; done
    python3 thmK_rational_search.py throats 31000 31600 1500 3001 100000 ; python3 thmK_rational_search.py den 1500 8 ; for l in 1 1/2; do python3 thmK_rational_search.py pairs $l 1500 1500; done
    python3 thmM_equations.py ; python3 thmM_ball.py ; python3 thmM_family.py discs 13 ; for c in glue link members; do python3 thmM_family.py $c; done ; python3 thmM_orders.py 14 1 59 ; python3 thmM_members.py 14 1 59 ; python3 thmM_large_n.py ; python3 thmM_tests.py energy ; python3 thmM_tests.py exponents
    for g in 0.30 0.33 0.35; do python3 thmF_modes.py near zd $g -1; python3 thmF_modes.py near zd $g -1 12; python3 thmF_modes.py n1 zd $g; done
    for q in "-0.4 1" "0.4 0.5"; do for s in 1 -1; do python3 thmF_modes.py near sq $q $s; done; python3 thmF_modes.py n1 sq $q; done
    python3 thmF_noreflection.py zd ; python3 numN_large.py avg ; for q in "0.9 -7 16" "0.95 -7 16" "1 -7 16" "1.05 -7 16" "1.2 -7 16" "1.5 -7 16" "1.75 -7 16" "3 -7 16" "1.2 -5 12" "1.5 -7 10" "1.75 -7 24" "3 -5 10"; do python3 numN_large.py $q; done ; python3 numN_scan.py table numN_scan.txt
    export NPROC=9 ; for q in "L175a 400 344 80 224 1.9" "L175b 480 412 76 336 1.6" "L12 520 446 80 288 1.5" "L1 400 344 80 192 1"; do set -- $q; python3 numN_flow.py $1 $2 $3 $4 $1.pkl; python3 numN_eval.py horizon $1.pkl; for m in report outside leading; do python3 numN_eval.py $m $1.pkl::$5:$6; done; python3 numN_eval.py scan $1.pkl; done
    python3 numN_eval.py report L175a.pkl::320:1.9 ; python3 numN_eval.py report L175a.pkl:70:224:1.9 ; export NPROC=9 ; for q in "L175a 440 378 80 256 1.9" "L175b 400 344 80 256 1.6" "L12 440 378 80 256 1.5"; do set -- $q; python3 numN_flow.py $1 $2 $3 $4 $1_$2.pkl; python3 numN_eval.py report $1_$2.pkl::$5:$6; done
    python3 numN_eval.py report L12.pkl::288 ; export NPROC=9 ; python3 numN_flow.py L1 300 256 70 L1_300.pkl ; python3 numN_eval.py boundary L1.pkl::192 L1_300.pkl::192 ; python3 numN_flow.py e0.32_6 260 222 80 e0.32_6.pkl ; python3 numN_eval.py profile e0.32_6.pkl::192:1.5 3 4 6 12 16.55 16.65 20

(The last four lines belong to part N and take about an hour. The scan of N.6 itself is `python3 numN_scan.py run 13 numN_scan.txt`, 40 minutes with 13 processes; its output is included.)

Every check must report True / OK / PASS / PROVED, in part M also CERTIFIED / IDENTIFIED / EXCLUDED. (`m1_known_solutions.py` C1, D+ and D- also print a line with False for the wrong orientation, i.e. sign of λ, before PASS; this is expected.) `thmF_modes.py` prints the numbers of the table in F.5 and of the text below it, `thmG_families.py num` and `mag` those of the tables in G.5, `thmH_numerics.py` those of the table in H.8, `thmK_tests.py` those of K.8, `thmK_coincidences.py` and `thmK_rational_search.py` those of K.7 (last digits can differ by a few units), `numN_*.py` and `thmF_noreflection.py zd` those of part N (last digits can differ, and so can the residuals when Padé approximants are used near the boundary).
