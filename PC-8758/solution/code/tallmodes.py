#!/usr/bin/env python3
"""d=4: comparison of the two explanations (src/s1s2.py) with ALL modes of the window k <= 0.8 that were measured at two sizes, correlations tied more strongly to class averages (n0 = 1000). T for the exponent w tied to alpha and free, k^w amplitude with prior .1 and free.
 Writes solution/tables/headline_ta.json and prints a table. usage: tallmodes.py (two processes, about 20 s)"""
import subprocess,os,re,json
E=dict(os.environ,N2MAX='1e9',RHON0='1000',OMP_NUM_THREADS='1'); B='python3 ./src/s1s2.py 4 1,0 24 0.8 0.2537 0.0008 q=0.5 lo=.0165 hi=.0585 na=40 brief=1'.split(); P={k:subprocess.Popen(B+x,env=E,stdout=subprocess.PIPE,text=True) for k,x in (('p',[]),('f',['iw=free']))}; J={}
print('| amplitude of the k^(2 - 2 alpha) term | T, w = 2 - 2 alpha | T, w free | w |'); print('|---|---|---|---|')
for k,p in P.items():
    l=[x for x in p.communicate()[0].splitlines() if x.startswith('| 4 |')][-1]; m=re.findall(r'\| ([-+][0-9.]+), w ([0-9.]+) \|',l); m=m if len(m)==2 else re.findall(r'([-+][0-9.]+), w ([0-9.]+)',l); J[k]=dict(tied=float(m[0][0]),free=float(m[1][0]),w=float(m[1][1]))
    print(f"| {'prior of width 0.1' if k=='p' else 'free'} | {m[0][0]} | {m[1][0]} | {m[1][1]} |")
json.dump(J,open('./solution/tables/headline_ta.json','w'),indent=1)
