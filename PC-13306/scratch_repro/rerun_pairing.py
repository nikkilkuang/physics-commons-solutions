"""Reruns the pairing_nonlinear.py commands of the README from this clean copy (6 threads) and compares every printed number (except wall times) with the stored output."""
import subprocess,re,time,sys
A='0.16666666666666666'
R=[('out_pairing_a',[[A,'1','1','1e-3','0.1','8','6'],[A,'1','1','1e-4','0.1','8','6']]),('out_pairing_d',[[A,'1','1','1e-5','0.1','8','6','0.5','0.2','nobase']]),
   ('out_pairing_b',[[A,'1','1','1e-5','0.1','8','6','1','0.2','nobase']]),('out_pairing_c',[[A,'1','1','1e-6','0.1','8','6','0.5','0.2','nobase']])]
num=lambda l:[float(x) for x in re.findall(r'[-+]?\d+\.\d*(?:e[-+]?\d+)?',l)]
rows=lambda t:[num(l) for l in t.split('\n') if 'wall time' not in l and num(l)]
for name,cmds in R:
    t=time.time(); out=''; rc=[]
    for c in cmds:
        p=subprocess.run([sys.executable,'pairing_nonlinear.py']+c,capture_output=True,text=True); out+=p.stdout; rc.append(p.returncode)
    open('new_'+name+'.txt','w').write(out); a,b=rows(out),rows(open('num/'+name+'.txt').read())
    d=max((abs(x-y) for u,v in zip(a,b) for x,y in zip(u,v)),default=float('nan'))
    print(f'{name:14s} exit {rc}  {time.time()-t:6.1f} s  rows new/stored {len(a)}/{len(b)}  same columns {all(len(u)==len(v) for u,v in zip(a,b))}  largest difference {d:.1e}',flush=True)
