#!/usr/bin/env python3
# minimal job queue: reads data/jobs.txt ("threads | tag | command"), never exceeds MAXT threads, logs to data/jobs.log
# jobs are started in file order; new lines can be appended while it runs; stops when data/jobs.stop exists and nothing is running
import subprocess,time,os,shlex
W='.'; J=W+'/data/jobs.txt'; LOG=W+'/data/jobs.log'; MAXT=16
def log(m): open(LOG,'a').write(time.strftime('%Y-%m-%d %H:%M:%S ',time.gmtime())+m+'\n')
started=set(); run=[]
if os.path.exists(LOG):
    for l in open(LOG):
        if ' START ' in l: started.add(l.split(' START ')[1].split(' ')[0])
log('QUEUE up pid=%d'%os.getpid())
while True:
    for r in run[:]:
        if r[0].poll() is not None: run.remove(r); log(f'DONE {r[2]} rc={r[0].returncode} wall={time.time()-r[3]:.0f}s')
    used=sum(r[1] for r in run)
    for l in open(J):
        l=l.strip()
        if not l or l.startswith('#'): continue
        t,tag,cmd=[x.strip() for x in l.split('|',2)]; t=int(t)
        if tag in started: continue
        if used+t>MAXT: break
        started.add(tag); used+=t; e=open(f'{W}/data/log/{tag}.err','w'); p=subprocess.Popen(shlex.split(cmd),cwd=W,stdout=e,stderr=e); run.append([p,t,tag,time.time()]); log(f'START {tag} T={t} {cmd}')
    if not run and os.path.exists(W+'/data/jobs.stop'): log('QUEUE exit'); break
    time.sleep(1)
