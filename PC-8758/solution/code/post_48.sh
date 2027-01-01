#!/bin/bash
# all analysis steps after the runs d = 6, L = 48 (m = 0) have ended: reduction, fits, tables, forecast tests, start-up check, treatment of the set, synthetic data, derived numbers. No simulation runs at that time, so up to 12 processes. usage: post_48.sh
cd .; export OMP_NUM_THREADS=1; T=$(date -u +%H%M); O=data/an/post48; mkdir -p $O; date -u
mkdir -p data/an/old_tables_d6_L32 && cp -p solution/tables/* data/an/old_tables_d6_L32/ && cp -p data/red/d6m*.npz data/an/old_tables_d6_L32/
bash src/post_d6.sh > $O/post_d6.txt 2>&1; echo "-- post_d6 done"; date -u
python3 src/tables.py '^(d6_(pred48|pred32_48|pred32|test48|test32|top48|data|aeff)|powprof|onepw4)$' > $O/tab1.txt 2>&1 &
python3 src/tables.py '^(slowshare|lmaxdep)$' > $O/tab2.txt 2>&1 &
bash src/burntab.sh 6 > $O/burn.txt 2>&1 &
python3 src/synth3.py 6 1,0 12,16,24,32,48 12 .8 100 6 > $O/synth3_d6.txt 2> $O/synth3.err &
wait; echo "-- tables done"; date -u
grep -q '^| k^0.5, +0.3' $O/synth3_d6.txt && cp $O/synth3_d6.txt solution/tables/synth3_d6.txt
python3 - <<'P' # row for d = 6 in the table of the comparison of the two explanations
r=[l for l in open('./data/an/s1s2_row6.txt') if l.startswith('| 6 |')]; p='./solution/tables/s1s2.txt'; L=open(p).read().split('\n')
if len(r)==1: open(p,'w').write('\n'.join(r[0].rstrip('\n') if l.startswith('| 6 |') else l for l in L)); print('row of s1s2 replaced')
else: print('!! no row for s1s2')
p='./src/table_index.py'; s=open(p).read(); a="synth3.py 6 1,0 12,16,24,32 12 .8 100"; print('command of synth3_d6 in the index:',s.count(a)); open(p,'w').write(s.replace(a,"synth3.py 6 1,0 12,16,24,32,48 12 .8 100"))
P
python3 src/rulepower.py > $O/rulepower.txt 2>&1; python3 src/derived.py > $O/derived.txt 2>&1; tail -2 $O/derived.txt | cut -c1-200; cat $O/*.err | tail -5; date -u
