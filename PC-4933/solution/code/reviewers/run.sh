#!/bin/bash
# Programs of the reviewers R8 and R9 (two separate agents) for the counts that solution.md, Section 10, attributes to them.  usage: run.sh [J]     J = number of parallel jobs (default 14; with J = 5 about 10 min)
# The Python files are unchanged, except for one path in R8/onegen_family.py.  They share no code with the other programs here; the files R9/export/*.exp (stabilizers, generators of L^*, relations of S, generators of S_a
# for eight codes) were written by R9/export/my_analyze.m2, which replaces the function analyze of r5/r5_lib.m2.
# Output in results/reviewers/, totals in results/reviewers/summary.txt.
cd "$(dirname "$0")"; here=$PWD; out=$here/../results/reviewers; mkdir -p "$out"; out=$(cd "$out"; pwd); export here out OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
{
  # R8: Lemma 11 and Theorem B(1),(2) on random abstract p-theories (6 x 150); formula (8.3) and Theorem B(3) (6 x 250); W_1 = W_1^perp for random non-CSS codes with one generator (6 x 60)
  for s in 11 12 13 14 15 16; do echo "r8_abs_$s|R8|run_abs.py $s 150"; done
  for s in 21 22 23 24 25 26; do echo "r8_phi_$s|R8|run_phi.py $s 250"; done
  for s in 1 2 3 4 5 6; do echo "r8_onegen_$s|R8|run_onegen.py $s 60"; done
  # R8: the construction in the proof of Proposition 12 on random codes, 90 s per seed; a code is abandoned after 25 s, so the number of codes depends on the machine
  for s in 41 42 43 44 45 46; do echo "r8_prop12_$s|R8|batch_phi.py $s 90"; done
  # R9: Proposition 12 on 65 cases; W_1 = W_1^perp from (6.1) and (8.2) for 10 codes; negative controls
  for c in onegen_4_2_2 onegen_8_4_2 twq_xcube_4_b00_2 twq_xcube_9_00b_2 twq_aniso_4_bb_2 checker_n4 flag_A_4_1_48; do echo "r9_phi_${c}_0|R9|phi_exp.py export/$c.exp 0 1,2,3"; done
  echo "r9_phi_onegen_9_3_2_0|R9|phi_exp.py export/onegen_9_3_2.exp 0 1,2"
  echo "r9_phi_twq_xcube_4_b00_2_3|R9|phi_exp.py export/twq_xcube_4_b00_2.exp 3 1,2"; echo "r9_phi_twq_xcube_9_00b_2_4|R9|phi_exp.py export/twq_xcube_9_00b_2.exp 4 1,2"; echo "r9_phi_checker_n4_5|R9|phi_exp.py export/checker_n4.exp 5 1,2"
  for s in 0 2; do echo "r9_phi_mixed_$s|R9|mixed_qudits.py $s"; done
  for a in "xcube 3 1" "xcube 2 2" "chamon 2 2" "chamon 3 2"; do echo "r9_phi_${a// /_}|R9|phi_test.py $a"; done
  for s in 1 2 3 4 5 6; do for a in "3 1" "2 2"; do echo "r9_phi_xcube2_${a// /_}_$s|R9|phi_test.py xcube2 $a $s"; done; done
  for s in 1 2 3 4 5 6 7 8 9 10; do for a in "2 2" "3 1"; do echo "r9_phi_random_${a// /_}_$s|R9|phi_test.py random $a $s"; done; done
  for s in 11 12 13 14 15 16 17 18; do for a in "2 3" "3 2"; do echo "r9_phi_random_${a// /_}_$s|R9|phi_test.py random $a $s"; done; done
  echo "r9_delta_small|R9|delta_test.py small"; while read -r c w; do echo "r9_delta_$c|R9|delta_test.py export/$c.exp $w"; done <<< "twq_xcube_4_b00_2 6
twq_xcube_9_00b_2 6
checker_n4 12
onegen_8_4_2 16
onegen_4_2_2 12
onegen_9_3_2 12"
  echo "r9_controls|R9|neg_controls.py"
} > "$out/jobs.txt"
xargs -P "${1:-14}" -d '\n' -n 1 bash -c 'IFS="|" read -r name dir cmd <<< "$1"; cd "$here/$dir"; timeout 900 python3 $cmd > "$out/$name.txt" 2>&1; echo "exit $?" >> "$out/$name.txt"' _ < "$out/jobs.txt"
python3 summary.py "$out" | tee "$out/summary.txt"
