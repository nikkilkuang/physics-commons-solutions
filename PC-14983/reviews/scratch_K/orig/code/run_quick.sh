#!/bin/bash
# Runs the seven quick checks at the same time (about 15 s) and prints exit code and last line of each.
cd "$(dirname "$0")"
out=$(mktemp -d)
list="check_algebra check_example check_three_parabolas check_T_combos check_graph check_melnikov check_dulac"
for s in $list; do ( python3 $s.py > "$out/$s.txt" 2>&1; echo $? > "$out/$s.code" ) & done
wait
bad=0
for s in $list; do
  c=$(cat "$out/$s.code"); [ "$c" = 0 ] || bad=1
  printf '%-24s exit %s   %s\n' "$s" "$c" "$(tail -n 1 "$out/$s.txt" | cut -c1-150)"
done
rm -r "$out"
[ $bad = 0 ] && echo "all quick checks passed" || { echo "SOME CHECK FAILED"; exit 1; }
