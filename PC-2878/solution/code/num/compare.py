"""Compare a recomputed table with the stored one, token by token.     usage: compare.py NEW STORED
status 0: identical, or the same words and all numbers equal up to 1e-6 (absolute or relative; other processors round differently); status 1: anything else"""
import sys,re,os
new,old=sys.argv[1:3]; name=os.path.basename(old)
if not os.path.exists(new) or os.path.getsize(new)==0: sys.exit(f"{name}: NOT PRODUCED")
a,b=open(new).read(),open(old).read()
if a==b: print(f"{name}: identical"); sys.exit(0)
num=re.compile(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'); la,lb=a.splitlines(),b.splitlines(); bad=[]; worst=0.0
for i in range(max(len(la),len(lb))):
    x=la[i] if i<len(la) else ''; y=lb[i] if i<len(lb) else ''
    if x==y: continue
    p,q=num.findall(x),num.findall(y); d=max((min(abs(float(s)-float(t)),abs(float(s)-float(t))/max(abs(float(t)),1e-300)) for s,t in zip(p,q)),default=0.0)
    if len(p)!=len(q) or num.sub('#',x).split()!=num.sub('#',y).split() or d>1e-6: bad.append(i+1)
    worst=max(worst,d)
if bad: sys.exit(f"{name}: DIFFERENT in {len(bad)} of {len(lb)} lines (first: line {bad[0]}); compare {new} with {old}")
print(f"{name}: equal up to rounding (largest difference {worst:.1e})")
