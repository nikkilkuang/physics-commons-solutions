#!/bin/bash
# Reruns all short checks of solution.md (about 14 minutes) and compares their outputs with the recorded ones in check_outputs/ (run times removed).
# usage: ./run_short_checks.sh          last line "ALL AS RECORDED" and exit status 0 only if every program ends with exit status 0 and prints what is recorded
#        ./run_short_checks.sh record   writes check_outputs/ anew
# Every program ends with a verdict (ALL OK, ALL ZERO, or CONTROL DETECTED for the negative control "check4_family.py control") and has exit status 0 only if all its conditions hold.
# If only digits of printed numbers differ (other processor or library versions; the programs test the numbers themselves), the line is marked "(digits differ)" and the last line is
# "ALL VERDICTS AS RECORDED, some digits differ" with exit status 0.
# Entries "False" in the outputs of check1 and check4, and the first of the two Maxwell residuals in verify_family_5d, belong to the opposite orientation, for which the Maxwell equation must fail.
cd "$(dirname "$0")" || exit 2; export OPENBLAS_NUM_THREADS=1; unset PYTHONOPTIMIZE; O=check_outputs; mkdir -p $O; bad=0; dig=0; N=$(mktemp -d)
strip(){ sed -E 's/\[ *[0-9.]+ ?s\]//g; s/ *(time )?[0-9.]+ ?s *$//; s/^ *time *[0-9.]+ *s? *$//' "$1" | grep -v '^ *$'; }
nodig(){ strip "$1" | sed -E 's/[-+]?[0-9]+(\.[0-9]*)?([eE][-+]?[0-9]+)?/#/g'; }
L="check1_equations check2_no_symmetry check3_u1sq_reduction check3b_symbolic check4_family check4_family:control check5_completeness check6_so3 verify_family_5d check7_one_u1_reduction check8_magnetic_one_u1 check9_connected_sum
   connected_sum/check10_program check11_local check12_dyonic_topology check13_weak_magnetic check14_gluings check15_one_u1_program check16_electric check17_theorem8_run check18_gap check19_electric_currents check20_electric_certificate verify_one_u1_5d
   one_u1/gamma_range"
for c in $L; do
  p=${c%%:*}; a=""; [ "$p" != "$c" ] && a=${c##*:}; f=$(basename "$p")${a:+_$a}.txt
  ( cd "$(dirname "$p")" && python3 "$(basename "$p").py" $a ) > "$N/$f" 2>&1; st=$?; v=$(strip "$N/$f" | tail -n 1)
  case "$v" in *"ALL OK"*|*"ALL ZERO"*|*"CONTROL DETECTED"*) ;; *) [ $st -eq 0 ] && st="0, but no verdict";; esac; case "$v" in *"NOT ALL"*|*FAILED*) [ "$st" = 0 ] && st="0, but failed";; esac
  if [ "$1" = record ]; then cp "$N/$f" "$O/$f"; echo "recorded $f (exit status $st): $v"; [ "$st" = 0 ] || bad=1; continue; fi
  if [ "$st" = 0 ] && diff <(strip "$O/$f") <(strip "$N/$f") > "$N/diff.txt" 2>&1; then echo "as recorded: $p.py $a"
  elif [ "$st" = 0 ] && diff <(nodig "$O/$f") <(nodig "$N/$f") > /dev/null 2>&1; then echo "as recorded: $p.py $a (digits differ)"; dig=1
  else echo "DIFFERENT:   $p.py $a (exit status $st)"; diff <(strip "$O/$f") <(strip "$N/$f") 2>&1 | head -5; bad=1; fi
done
rm -rf "$N"
if [ $bad -ne 0 ]; then echo "NOT ALL AS RECORDED"; elif [ "$1" = record ]; then echo "ALL RECORDED, all verdicts positive"; elif [ $dig -ne 0 ]; then echo "ALL VERDICTS AS RECORDED, some digits differ"; else echo "ALL AS RECORDED"; fi
exit $bad
