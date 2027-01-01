#!/usr/bin/env python3
"""solution/tables/INDEX.md: every table with its command and the place where the text uses it. Tables of earlier steps that the present text does not use are listed at the end. usage: table_index.py"""
import re,glob,os
S='./solution/'; KEY={'STATEMENT':'statement.md','C5ISO':'tables/d5_isoamp.txt','EVAP2':'s9b_d2.md','STRONG':'s9c_strong.md','D4PUB':'s11a_text.md','SKEW':'s9f_skew.md','MODELS64':'t_models64.md','BLOCKTEXT5':'t_block5.md','DIMTEXT':'s9g_text.md'}
use={}
def scan(f,doc,seen):
    if f in seen or not os.path.exists(S+f): return
    seen.add(f); t=open(S+f).read()
    if f=='template.md': t=t.replace('@@F:s10_val.md@@','@@F:s10_val.md@@ @@F:s10c.md@@')
    for k,g in KEY.items():
        if f'@@{k}@@' in t:
            if g.startswith('tables/'): use.setdefault(g[7:-4],set()).add(doc)
            else: scan(g,doc,seen)
    for m in re.finditer(r'@@F:([^@]+)@@',t): scan(m.group(1),doc,seen)
    for m in re.finditer(r'@@[TCXYLK]:([^:@]+)',t): use.setdefault(m.group(1),set()).add(doc)
    for m in re.finditer(r'tables/([\w{},]+)\.txt',t): use.setdefault(m.group(1),set()).add(doc)
scan('main/template.md','solution.md',set()); scan('template.md','appendix.md',set())
for f in ('README_template.md','status_template.json'): scan(f,f.split('_')[0],set())
cmd={}
for l in open(S+'tables/spec.txt'):
    if ' | ' in l and not l.startswith('#'): a,b=l.rstrip('\n').split(' | ',1); cmd[a]=b
W='1,0'
for a,b in {'bslope':'python3 src/bslopetab.py','collapse':'python3 src/figure_collapse.py (arguments: src/refresh.sh)','fig_collapse':'python3 src/figure_collapse.py (arguments: src/refresh.sh)','evtab':'python3 src/evtab.py 4','fig_local':'python3 src/figure_local.py (arguments: src/refresh.sh)','fig_slow':'python3 src/shelltab.py','shell_all':'python3 src/shelltab.py','n2ratio':'python3 src/n2ratiotab.py','onepw':'python3 src/onepw.py with 2 1,0 32 .8,.5,.3; 3 1,0 24 .8,.5; 4 1,0 24 .8,.6,.5; 5 1,0 16 1.0,.8,.65,.5; 6 1,0 12 1.0,.8,.65, then python3 src/onepwtab.py','slowev':'python3 src/slowev.py solution/tables/slowev.txt','slowev_short':'python3 src/slowev.py solution/tables/slowev.txt','stepR':'python3 src/stepR.py 4','burn_d4':'bash src/burntab.sh 4 (needs the raw time series, not in the package)','burn_d5':'bash src/burntab.sh 5 (needs the raw time series, not in the package)','burn_d6':'bash src/burntab.sh 6 (needs the raw time series, not in the package)','synth3_d4':'python3 src/synth3.py 4 1,0 24,32,48,64,96,128,192 24 .8 150 4','synth3_d5':'python3 src/synth3.py 5 1,0 16,24,32,48,64 16 .8 200 2','synth3_d6':'python3 src/synth3.py 6 1,0 12,16,24,32,48 12 .8 100 4 0.1667','lengths':'python3 src/derived.py','powprof':'python3 src/powprof.py > solution/tables/powprof.txt','slowshare':'python3 src/slowshare.py > solution/tables/slowshare.txt','widthexp_w':'python3 src/widthexp.py > solution/tables/widthexp.txt (first table; split in src/refresh.sh)','widthexp_m':'python3 src/widthexp.py > solution/tables/widthexp.txt (second table)','wfree':'python3 src/wfree.py D 1,0 Lmin .8 > data/an/wfree_D.txt for every d (Lmin = 32, 24, 24, 16, 12 for d = 2 to 6), then python3 src/wtab.py'}.items(): cmd.setdefault(a,b)
T=sorted(os.path.basename(x)[:-4] for x in glob.glob(S+'tables/*.txt') if not x.endswith('spec.txt'))
o=['# Tables: command and use','','`python3 src/tables.py \'^NAME$\'` runs the command of a table in `spec.txt`. The other commands write their tables themselves.','','| table | used in | command |','|---|---|---|']
q=lambda s: '`'+(s if len(s)<330 else s[:300]+' ...')+'`'
o+=[f"| {t} | {', '.join(sorted(use[t]))} | {q(cmd[t].replace('|','&#124;')) if t in cmd else '**no command**'} |" for t in T if t in use]
r=[t for t in T if t not in use]; o+=['','Not used in the present text (earlier steps or raw output of a check): '+', '.join(r)+'.','','The tables of this list, and d3_tr3, d4_tr3, d5_tr3 (appendix, section 9h: an approach that failed its test), were made when the step was taken. Those of the steps that were given up (d2_errlike4, d2_flex, d4_flex, d5_flex, d4_transfer, d5_transfer, d4_tr3, d5_tr3, d4_tr3var, d5_tr3var, dimchange, dimlin) contain only the data of 31 December, 15:00 to 20:00 UTC (at d = 4 sizes up to 96, at d = 5 a part of the runs with L = 64), as their first lines show; the same commands give other numbers with the present data. The tables d4_top192, d5_top64, d6_top48 and burn_d4, burn_d5, burn_d6 need the raw time series, which are not in the package.']
open(S+'tables/INDEX.md','w').write('\n'.join(o)+'\n'); print(len(T),'tables, not used:',len(r)); print('no command:',[t for t in T if t in use and t not in cmd]); print(', '.join(r))
