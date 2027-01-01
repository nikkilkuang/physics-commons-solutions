#!/usr/bin/env python3
"""runs the analysis commands listed in solution/tables/spec.txt ("name | command", '#' = comment) and stores the unedited output in solution/tables/<name>.txt. three processes at a time, one thread each.
 usage: tables.py [regular expression for names]"""
import sys,re,os,subprocess,time
from concurrent.futures import ThreadPoolExecutor
W='./'; T=W+'solution/tables/'; pat=re.compile(sys.argv[1] if len(sys.argv)>1 else '.'); env=dict(os.environ,OMP_NUM_THREADS='1'); J=[]
for l in open(T+'spec.txt'):
    l=l.strip()
    if l and l[0]!='#': n,c=[x.strip() for x in l.split('|',1)]; J.append((n,c)) if pat.search(n) else None
def go(j):
    n,c=j; t=time.time(); r=subprocess.run(['bash','-c',c],capture_output=True,text=True,env=env,cwd=W)
    if r.returncode or not r.stdout.strip(): return f'{n}: FAILED rc={r.returncode} {r.stderr[-300:]}'
    open(T+n+'.txt','w').write(r.stdout); return f'{n}: {len(r.stdout)} characters, {time.time()-t:.0f} s'
with ThreadPoolExecutor(3) as ex:
    for m in ex.map(go,J): print(m,flush=True)
