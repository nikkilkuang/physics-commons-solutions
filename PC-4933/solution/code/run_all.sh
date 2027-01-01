#!/bin/bash
# Reproduces the numbers of solution.md, Section 10, except the counts that are attributed there to the reviewers R8 and R9 (see reviewers/run.sh) and R4 (see reviews/R4_final_proof.md).
# usage: run_all.sh [models|twisted|compact|braiding|delta|phi|A|B|closed|long|verylong|report|all]   (default all: about 23 min on 16 cores; the parts can be run separately;
#        braiding = reviewer R5's program, K_a from the braiding of string operators;   delta = the form of Section 8 for the same codes;   phi = the pairing (8.5) in the proof of Proposition 12 for the same codes;
#        compact = the two-dimensional codes of Section 8 (points that differ by t^N identified), about 2 min;
#        closed = test A once more with closed formulas for S_a and K_a (a second program, proof in README.md), needs the input files written by part A;
#        long = second pass over the cases of A and B that hit the first time limit, LIM = 12 s, now with LIM2 = 120 s;
#        verylong = NOT part of all, about 2 h: third pass with LIM3 = 7200 s, and two larger codes; at most 7 processes with 5.5 GB each)
# Needs python3 with numpy and python-flint, Macaulay2 and Singular (set M2=/path/to/M2, SINGULAR=/path/to/Singular if they are not in PATH).  J = number of parallel jobs.
cd "$(dirname "$0")"; here=$PWD
if [ -z "$M2" ]; then M2=$(command -v M2 || echo "$HOME/.local/lib/python3.12/site-packages/sage_wheels/bin/M2"); fi; export M2
out=$here/results; mkdir -p "$out/random"; J=${J:-14}; export out; part=${1:-all}
A=${A:-60}; B=${B:-60}; seed=${SEED:-1}
# twisted codes: model n c letters k
TW="aniso 4 2 b0 2
aniso 4 2 0b 2
aniso 4 2 bb 2
aniso 4 2 bd 2
aniso 4 2 be 2
aniso 8 4 b0 2
aniso 8 4 0b 2
aniso 9 3 b0 2
aniso 9 3 0b 2
aniso 9 3 bb 2
xcube 4 2 b00 2
xcube 4 2 0b0 2
xcube 4 2 00b 2
xcube 4 2 bb0 2
xcube 8 4 00b 2
xcube 9 3 b00 2
xcube 9 3 00b 2
aniso 4 2 d0 2
aniso 4 2 e0 2
aniso 4 2 dd 2
xcube 4 2 d00 2
xcube 4 2 e00 2
aniso 4 2 b0 1
aniso 4 2 d0 1
aniso 4 2 e0 1
xcube 4 2 b00 1"
# condensed codes with one generator per cell in the base code: n c k   (c = 0: base code)
OG="4 0 1
8 0 1
9 0 1
12 0 1
4 2 2
4 2 3
8 4 2
8 4 3
9 3 2
9 3 3
12 6 2
16 4 2
16 4 3
27 9 2
4 2 1"
r5jobs() {
  for n in 4 6 8 9; do echo "xcube_n$n | t_xcube.m2 $n"; done
  for n in 4 6 9; do echo "aniso_n$n | t_1620.m2 $n {{1,0},{0,1}} aniso_n$n"; echo "checker_n$n | t_checker.m2 $n"; done
  for n in 2 4 6 9; do echo "chamon_sym_n$n | t_chamon.m2 $n sym"; done
  for n in 4 9; do echo "chamon_antisym_n$n | t_chamon.m2 $n antisym"; done
  for n in 2 4; do echo "fcc_n$n | t_fcc.m2 $n"; done
  echo "heights_a | t_1620.m2 4 {{1,0},{0,1},{1,2}} heights_a"; echo "heights_b | t_1620.m2 6 {{1,0},{0,1},{1,1},{1,-1}} heights_b"; echo "heights_c | t_1620.m2 9 {{1,0},{1,3}} heights_c"
  for c in A_4_1_48 A_6_1_33 A_9_1_37 A_4_1_16; do echo "flag_$c | t_flag.m2 $c"; done
  while read -r m n c s k; do echo "twq_${m}_${n}_${s}_$k | t_twistq.m2 $m $n $c $s $k"; done <<< "$TW"
  while read -r n c k; do [ "$n $k" = "8 3" ] || echo "onegen_${n}_${c}_$k | t_onegen.m2 $n $c $k 1"; done <<< "$OG"     # (8,4,3) needs more than 250 s here
}
r5long() { echo "twq_xcube_4_bbb_2 | t_twistq.m2 xcube 4 2 bbb 2"; echo "onegen_8_4_3 | t_onegen.m2 8 4 3 1"; }       # part verylong
if [ $part = models ] || [ $part = all ]; then
{
  echo "p1_test        | python3 test_zn_lattice.py"
  echo "p1_pairing     | python3 check_xcube_pairing.py"
  echo "p1_compact     | python3 check_compactified_braiding.py"
  echo "p1_section9    | python3 check_section9.py"
  echo "p1_prop13      | python3 check_compactification.py"
  echo "p1_lines       | python3 check_lines.py"
  echo "p1_residue     | python3 check_residue.py"
  echo "p1_small       | python3 plane_charge_models.py small 2,3,4,6,8,9"
  echo "p1_seven       | python3 plane_charge_models.py seven 2"
  for n in 2 3 4 6; do echo "p1_fcc_n$n | python3 plane_charge_models.py fcc $n"; done
  for n in 2 3 4 6 8 9; do for m in tc aniso xcube checker chamonA chamonB xcube4 fcc; do echo "p2_${m}_n$n | cd m2 && \$M2 --script models_small.m2 $n $m"; done; done
  for m in A7 B7 C5 C8; do echo "p2_seven_$m | cd m2 && \$M2 --script models_seven.m2 $m"; done
  echo "p2_check_rees  | cd m2 && \$M2 --script check_rees.m2"
  echo "p2_bug         | cd m2 && \$M2 --script bug_mingens.m2"
} > "$out/jobs.txt"
sed 's/ *| */|/' "$out/jobs.txt" | xargs -P "$J" -d '\n' -I{} bash -c 'j="{}"; name=${j%%|*}; cmd=${j#*|}; timeout 100 bash -c "$cmd" > "$out/$name.txt" 2>&1; echo "exit $?" >> "$out/$name.txt"'
fi
if [ $part = twisted ] || [ $part = all ]; then
# twisted codes: condensation of c*q planons in every k-th plane; b = d+e gives non-CSS codes; d, e are CSS controls; k=1 gives codes that are not Lagrangian
# every case is computed by Program 2 (Macaulay2) and by Program 3 (Singular)
echo "$TW" > "$out/twisted.txt"
echo "$OG" | xargs -P "$J" -d '\n' -I{} bash -c 'set -- {}; o=$out/p2_onegen_n$1_c$2_k$3.txt; (cd m2 && timeout 100 $M2 --script models_onegen.m2 $1 $2 $3 > $o 2>&1); echo "exit $?" >> $o'
  xargs -P "$J" -d '\n' -I{} bash -c 'set -- {}; o=$out/p2_twisted_$1_n$2_$4_k$5.txt; (cd m2 && timeout 100 $M2 --script models_twisted.m2 $1 $2 $3 $4 $5 > $o 2> $o.err); r=$?; [ $r = 0 ] && rm $o.err; echo "exit $r" >> $o
    o=$out/p3_twisted_$1_n$2_$4_k$5.txt; timeout 100 python3 singular/check_twisted.py $1 $2 $3 $4 $5 > $o 2>&1; echo "exit $?" >> $o' < "$out/twisted.txt"
fi
if [ $part = compact ] || [ $part = all ]; then
# two-dimensional codes (Section 8, "For Pauli codes ..."): name | n model Nmax t; toric3d is a control
{
  echo "xcube_n2|2 xcube 3 1 1 1"; for n in 3 4 6; do echo "xcube_n$n|$n xcube 2 1 1 1"; done
  for n in 2 4; do echo "checker_n$n|$n checker 2 1 1 1"; echo "chamonB_n$n|$n chamonB 2 1 1 1"; done; for n in 3 4; do echo "chamonA_n$n|$n chamonA 2 1 1 1"; done
  echo "layers_n4|4 layers 2 0 0 1"; echo "onegen_n4|4 gens/onegen_4_2_2.txt 1 1 1 1"; echo "onegen_n9|9 gens/onegen_9_3_2.txt 1 1 1 1"; echo "control_toric3d_n4|4 toric3d 1 1 1 1"
} > "$out/jobs_compact.txt"
xargs -P "$J" -d '\n' -n 1 bash -c 'o=$out/p2_compact2d_${1%%|*}.txt; cd m2; timeout 400 $M2 --script compact2d.m2 ${1#*|} > $o 2>&1; echo "exit $?" >> $o' _ < "$out/jobs_compact.txt"
fi
if [ $part = braiding ] || [ $part = all ]; then
# reviewer R5's program (r5/): string operators, closed loops, braiding and K_a computed from the stabilizers, without Lemma 1.  tag | script and arguments
b=$out/braiding; mkdir -p "$b"; cp r5/r5_lib.m2 r5/r5_twist.m2 "$b"/; export b here   # Macaulay2 looks for loaded files in the current directory
r5jobs > "$b/jobs.txt"
sed 's/ *| */|/' "$b/jobs.txt" | xargs -P "$J" -d '\n' -I{} bash -c 'j="{}"; tag=${j%%|*}; cd "$b"; timeout 250 $M2 --script "$here"/r5/${j#*|} > "$tag.txt" 2>&1; r=$?; if [ -f "${tag}_C.txt" ]; then python3 "$here/r5/snf.py" "$tag" >> "$tag.txt" 2>&1; fi; echo "exit $r" >> "$tag.txt"'
fi
if [ $part = delta ] || [ $part = all ]; then
# the form delta of Section 8 from the stabilizers, for the same codes (the codes that are not Lagrangian give no output)
d=$out/delta; mkdir -p "$d"; cat r5/r5_lib.m2 delta/delta_lib.m2 > "$d/r5_lib.m2"; cp r5/r5_twist.m2 "$d"/; export d here; r5jobs > "$d/jobs.txt"
sed 's/ *| */|/' "$d/jobs.txt" | xargs -P "$J" -d '\n' -I{} bash -c 'j="{}"; tag=${j%%|*}; cd "$d"; timeout 250 $M2 --script "$here"/r5/${j#*|} > "$tag.txt" 2>&1; r=$?; if [ -f "${tag}_delta.txt" ]; then python3 "$here/delta/delta_check.py" "$tag" >> "$tag.txt" 2>&1; fi; echo "exit $r" >> "$tag.txt"'
fi
if [ $part = phi ] || [ $part = all ]; then
# the pairing of all sectors in the proof of Proposition 12, from the stabilizers, for the same codes (the codes that are not Lagrangian give no output)
f=$out/phi; mkdir -p "$f"; cat r5/r5_lib.m2 delta/phi_lib.m2 > "$f/r5_lib.m2"; cp r5/r5_twist.m2 "$f"/; export f here
r5jobs > "$f/jobs.txt"
# at most 8 processes with 5.5 GB each; codes that need more time (400 s) or memory are listed in the report
ulimit -S -v 5500000; sed 's/ *| */|/' "$f/jobs.txt" | xargs -P "$((J<8?J:8))" -d '\n' -I{} bash -c 'j="{}"; tag=${j%%|*}; cd "$f"; timeout 400 $M2 --script "$here"/r5/${j#*|} > "$tag.txt" 2>&1; echo "exit $?" >> "$tag.txt"'; ulimit -S -v unlimited
fi
for t in A B; do if [ $part = $t ] || [ $part = all ]; then
  for n in 4 6 8 9; do
    if [ $t = A ]; then python3 m2/gen_random.py $n $seed $A "$out/random"; else python3 m2/gen_randomB.py $n $seed $B "$out/random"; fi
  done
  ( cd m2; ls "$out"/random/${t}_*_"$seed"_*.m2 | xargs -P "$J" -I{} sh -c 'timeout ${LIM:-12} $M2 --script {} > {}.txt 2>&1; echo "exit $?" >> {}.txt' )
fi; done
if [ $part = closed ] || [ $part = all ]; then
  k=$out/closed; mkdir -p "$k"; python3 m2/closed_random.py "$k" "$out"/random/A_*_"$seed"_*.m2
  ( cd m2; ls "$k"/A_*.m2 | xargs -P "$J" -I{} sh -c 'timeout ${LIM:-60} $M2 --script {} > {}.txt 2>&1; echo "exit $?" >> {}.txt' )
fi
if [ $part = long ] || [ $part = all ]; then
  export LIM2=${LIM2:-120}
  ( cd m2; grep -l "exit 124" "$out"/random/*.m2.txt | sed 's/\.txt$//' | xargs -r -P 8 -I{} sh -c 'timeout $LIM2 $M2 --script {} > {}.new 2>&1; r=$?; if [ $r = 0 ]; then mv {}.new {}.txt; echo "exit 0" >> {}.txt; else rm {}.new; fi' )
fi
if [ $part = verylong ]; then
# the random cases that also hit LIM2; the X-cube with all three orientations twisted (Programs 2 and 3); this code and the one-generator code (8,4,3) in reviewer R5's program (C, W_1) and with delta
  LIM3=${LIM3:-7200}; b=$out/braiding; d=$out/delta; export LIM3 b d here; ulimit -v 5500000; mkdir -p "$b" "$d"
  cp r5/r5_lib.m2 r5/r5_twist.m2 "$b"/; cat r5/r5_lib.m2 delta/delta_lib.m2 > "$d/r5_lib.m2"; cp r5/r5_twist.m2 "$d"/
  {
    for f in $(cd "$out/random"; grep -l "exit 124" *.m2.txt | sed 's/\.m2\.txt$//'); do echo "$f|cd m2; timeout \$LIM3 \$M2 --script \$out/random/$f.m2 > \$out/random/$f.new 2>&1; r=\$?; if [ \$r = 0 ]; then mv \$out/random/$f.new \$out/random/$f.m2.txt; echo 'exit 0' >> \$out/random/$f.m2.txt; else rm \$out/random/$f.new; fi"; done
    echo "p2_bbb|cd m2; o=\$out/p2_twisted_xcube_n4_bbb_k2.txt; timeout \$LIM3 \$M2 --script models_twisted.m2 xcube 4 2 bbb 2 > \$o 2>&1; echo \"exit \$?\" >> \$o"
    echo "p3_bbb|o=\$out/p3_twisted_xcube_n4_bbb_k2.txt; timeout \$LIM3 python3 singular/check_twisted.py xcube 4 2 bbb 2 > \$o 2>&1; echo \"exit \$?\" >> \$o"
    r5long | sed 's/ *| */|/' | while IFS='|' read -r tag cmd; do
      echo "r5_$tag|cd \$b; timeout \$LIM3 \$M2 --script \$here/r5/$cmd > $tag.txt 2>&1; r=\$?; [ -f ${tag}_C.txt ] && python3 \$here/r5/snf.py $tag >> $tag.txt 2>&1; echo \"exit \$r\" >> $tag.txt"
      echo "delta_$tag|cd \$d; timeout \$LIM3 \$M2 --script \$here/r5/$cmd > $tag.txt 2>&1; r=\$?; [ -f ${tag}_delta.txt ] && python3 \$here/delta/delta_check.py $tag >> $tag.txt 2>&1; echo \"exit \$r\" >> $tag.txt"; done
  } > "$out/jobs_verylong.txt"
  xargs -P 7 -d '\n' -n 1 bash -c 'j=$1; s=$(date +%s); bash -c "${j#*|}"; echo "${j%%|*}: $(( $(date +%s) - s )) s"' _ < "$out/jobs_verylong.txt" > "$out/verylong_times.txt"
fi
if [ $part = report ] || [ $part = all ]; then
cd "$out"
echo "== Program 1 =="; cat p1_test.txt; grep -h 'pairing' p1_pairing.txt; echo "compactified X-cube braiding: $(grep nondeg p1_compact.txt)"; grep -h 'iso:' p1_small.txt p1_seven.txt p1_fcc_n*.txt
echo "== Program 2 =="; grep -h 'W1 = \|W1_Z\|same C\|LAG=false' p2_*.txt
echo "== Program 3 =="; grep -h 'LAG=' p3_*.txt
echo "== jobs that did not end with exit 0 =="; grep -L '^exit 0' p1_*.txt p2_*.txt p3_*.txt
echo "== reviewer R5's program: K_a from the braiding, both sectors together =="
for f in $(cut -d' ' -f1 braiding/jobs.txt) $(r5long | cut -d' ' -f1); do g=braiding/$f.txt; if [ ! -f $g ]; then echo "$f: not run (part verylong)"; elif grep -q 'L^perp = L: true' $g; then echo "$f: L^perp=L true, planon-modular $(grep -o 'intersection 0): [a-z]*' $g | cut -d' ' -f3), $(grep 'C = ' $g | sed 's/^ *[^:]*: *//')$(grep -q 'impossible in a CSS code.*{((' $g && echo '   [has a planon with order*spin != 0: not equivalent to a CSS code]')"; elif grep -q 'L^perp = L: false' $g; then echo "$f: L^perp=L false (control)"; else echo "$f: NOT FINISHED"; fi; grep -q '^exit 0' $g 2>/dev/null || [ ! -f $g ] || echo "$f: exit code is not 0"; done
echo "== form delta of Section 8, computed from the stabilizers =="
for f in $(cut -d' ' -f1 delta/jobs.txt) $(r5long | cut -d' ' -f1); do g=delta/$f.txt; if [ ! -f $g ]; then echo "$f: not run (part verylong)"; elif grep -q 'L^perp = L: true' $g; then grep '^'$f': n=' $g || echo "$f: NOT FINISHED"; elif ! grep -q 'L^perp = L: false' $g; then echo "$f: NOT FINISHED"; fi; grep -q '^exit 0' $g 2>/dev/null || [ ! -f $g ] || echo "$f: exit code is not 0"; done
echo "symmetry (P3) and crossing formulas (6.2) of the measured braiding of planons: true in $(cat delta/*.txt | grep -c '(P3) and (6.2): true'), false in $(cat delta/*.txt | grep -c '(P3) and (6.2): false') codes"
echo "== pairing of all sectors, proof of Proposition 12 =="; cat p1_residue.txt | grep residue
n1=0; n2=0; for g in $(cut -d' ' -f1 phi/jobs.txt); do h=phi/$g.txt; if grep -q 'L^perp = L: false' $h; then continue; fi; if grep -q '^exit 0' $h; then r="$(grep 'well defined\|planons:' $h | grep -o 'true\|false' | tr '\n' ' ')"; [ "$r" = "true true true true true " ] && n1=$((n1+1)); echo "$g: $r"; else n2=$((n2+1)); echo "$g: not finished (time or memory limit)"; fi; done
echo "(b = pairing (8.5): well defined, x -> b(x,.) injective, onto Hom(bar S, R'), b on planons = closed loops, (6.1) for the subgroup of finite index): all true in $n1 runs, not finished $n2" 
echo "== examples of Section 9 =="
echo "random tests and examples of Section 9: $(grep -c 'sector True, X-cube pairing True' p1_section9.txt) of 7 values of n pass the axioms and Lemma 11"; grep 'planes' p1_section9.txt
echo "== Proposition 13 on two examples of Section 9 =="
echo "(a) phases that an anyon with 'translate = itself + point sector' sees on the arrays of W_1^perp: generated by gcd(m,n) in $(grep '^(a)' p1_prop13.txt | awk '{split($0,x,"generated by "); split(x[2],y,", gcd"); split(y[2],z,"= "); if (y[1]==z[2]) k++} END {print k+0}') of $(grep -c '^(a)' p1_prop13.txt) cases, by 0 in all $(grep '^(a)' p1_prop13.txt | grep -c 'mod n = 0') cases with n | m"; grep '^(b)\|^(c)' p1_prop13.txt
echo "== Lemma 14, groups of lines =="; grep '^[AB]:' p1_lines.txt
echo "== two-dimensional codes: points that differ by t^N identified (Section 8) =="
c2="/dev/null $(ls p2_compact2d_*.txt 2> /dev/null | grep -v control)"      # /dev/null: if this part was not run, cat must not wait for input
echo "L_N = L_N^perp, and S -> S_N is onto with kernel (t^N-1)S: in $(cat $c2 | grep -c '^N=.*L_N^perp true.*images true.*onto true.*(t^N-1)S true') of $(cat $c2 | grep -c '^N=') cases; S_N and S/(t^N-1)S are the same group in $(cat $c2 | sed -n 's/.*; S_N = \(.*\) order \([0-9]*\); S.(t^N-1)S = \(.*\) order \([0-9]*\) .*/\1 \2|\3 \4/p' | awk -F'|' '$1==$2' | wc -l)"
echo "control, three-dimensional toric code (not planon-modular), n = 4: $(grep '^N=1' p2_compact2d_control_toric3d_n4.txt 2> /dev/null | sed 's/ *([0-9.]* s)$//')"
echo "== random tests =="
for t in A B; do for n in 4 6 8 9; do f=$(ls random/${t}_${n}_${seed}_*.m2.txt); echo "random test $t, n=$n, seed $seed: cases $(ls $f | wc -l), certified $(cat $f | grep -c 'match='), match $(cat $f | grep -c 'match=true'), MISMATCH $(cat $f | grep -c 'match=false'), certificate failed $(cat $f | grep -c 'CERTIFICATE FAILED\|PMOD=false\|TRIV=false\|FIN=false'), time limit $(cat $f | grep -c 'exit 124'), errors $(cat $f | grep -c '^exit 1$')"; done; done
python3 ../count_random.py random "$seed"
python3 ../compare_closed.py closed random
fi
