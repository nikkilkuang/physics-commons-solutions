#!/usr/bin/env python3
"""response of the two models with evaporation in the skewness and in ln P (src/n2ratio.py for d = 3 and 4) -> solution/tables/n2ratio.txt. usage: n2ratiotab.py"""
import re,subprocess
from concurrent.futures import ThreadPoolExecutor
Q='2,3,4,6,8,12'; A=[f'3 0,1 0e5,1e5 {Q} 2 .63 1.39 1.24 .19',f'3 0,1 0e5,1e5 {Q} 4 .63 1.39 1.24 .19',f'4 0,1 0e5,1e5 {Q} 2 .5 1.51 1.08 .15']
L=['| d | blocks | slow exponent | fast exponent | response of m = 1 relative to m = 0 in the skewness | in ln P_n |','|---|---|---|---|---|---|']
with ThreadPoolExecutor(3) as E: R=list(E.map(lambda a: subprocess.run(['python3','./src/n2ratio.py']+a.split(),capture_output=True,text=True).stdout,A))
for r in R:
    m=re.search(r'd=(\d) blocks>=(\d) slow ([.\d]+) fast ([.\d]+): .*?in S_q: ([.\d]+)\(([.\d]+)\).*?in ln P: ([.\d]+)\(([.\d]+)\)',r); L.append('| {0} | >= {1} | {2} | {3} | {4}({5}) | {6}({7}) |'.format(*m.groups()))
open('./solution/tables/n2ratio.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
