#!/usr/bin/env python3
"""expected end of every group of queued jobs: simulates the runner (16 threads, jobs in order, a job starts when enough threads are free) from the state in data/jobs.log. usage: qeta.py"""
import re,time,calendar,heapq
J='./data/jobs.txt'; G='./data/jobs.log'; st={}; done=set()
for l in open(G):
    if ' START ' in l: t,r=l.split(' START ',1); st[r.split(' ')[0]]=calendar.timegm(time.strptime(t.strip(),'%Y-%m-%d %H:%M:%S'))
    elif ' DONE ' in l: done.add(l.split(' DONE ',1)[1].split(' ')[0])
now=time.time(); run=[]; wait=[]
for l in open(J):
    if not l.strip() or l.startswith('#'): continue
    n,tag,cmd=[x.strip() for x in l.split('|',2)]; q=re.search(r'-tmax (\d+)',cmd); d=float(q.group(1)) if q else 600.; n=int(n)
    if tag in done: continue
    (run if tag in st else wait).append((tag,n,d))
free=16-sum(n for t,n,d in run); H=[(max(st[t]+d,now),n,t) for t,n,d in run]; heapq.heapify(H); t0=now; end={}; g=lambda t: re.sub(r'_[bc]?\d+$','',t)
for e,n,t in H: end[g(t)]=max(end.get(g(t),0),e)
for tag,n,d in wait:
    while free<n: e,m,x=heapq.heappop(H); free+=m; t0=max(t0,e)
    free-=n; e=t0+d+3; heapq.heappush(H,(e,n,tag)); end[g(tag)]=max(end.get(g(tag),0),e)
o={}
for k,e in end.items(): b=re.sub(r'_L\d+$','',k); o.setdefault(b,[]).append((k,e))
for b,v in o.items(): print(f'{b:10s}','  '.join(f"{k.split('_')[-1]} {time.strftime('%H:%M',time.gmtime(e))}" for k,e in v))
