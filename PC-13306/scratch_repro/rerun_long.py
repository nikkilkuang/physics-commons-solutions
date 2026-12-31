"""Reruns the long README commands from this clean copy (6 threads, one after the other) and compares every printed number with the stored output."""
import subprocess,re,time,sys
A='0.16666666666666666'
R=[('out_tp_a16_11_1e-2',[A,'1','1','1e-2','0.1','12','6']),('out_tp_a16_11_1e-3',[A,'1','1','1e-3','0.1','12','6']),('out_tp_a16_11_1e-4',[A,'1','1','1e-4','0.1','12','6']),
   ('out_tp_a16_12_1e-4',[A,'1','2','1e-4','0.1','8','6']),('out_tp_a16_1m1_1e-3',[A,'1','-1','1e-3','0.1','4','6']),('out_tp_a16_1m1_1e-4',[A,'1','-1','1e-4','0.1','12','6']),
   ('out_tp_a10_11_1e-4',['0.1','1','1','1e-4','0.1','12','6']),('out_tp_a16_11_1e-3_ref2',[A,'1','1','1e-3','0.1','12','6','2','0.1']),('out_tp_a10_11_1e-5_ref05',['0.1','1','1','1e-5','0.1','8','6','0.5']),
   ('out_tp_a16_11_1e-5',[A,'1','1','1e-5','0.1','12','6']),('out_tp_a16_1m1_1e-5',[A,'1','-1','1e-5','0.1','8','6']),('out_tp_a16_11_1e-5_dt01',[A,'1','1','1e-5','0.1','6','6','1','0.1']),
   ('out_tp_a10_11_1e-6_ref05',['0.1','1','1','1e-6','0.1','8','6','0.5'])]
num=lambda l:[float(x) for x in re.findall(r'[-+]?\d+\.?\d*(?:e[-+]?\d+)?',l)]
rows=lambda t:[num(l) for l in t.split('\n') if '|' in l and 'tau' not in l and num(l)]
for name,arg in R:
    t=time.time(); p=subprocess.run([sys.executable,'two_patches.py']+arg,capture_output=True,text=True); open('new_'+name+'.txt','w').write(p.stdout)
    a,b=rows(p.stdout),rows(open('num/'+name+'.txt').read()); n=min(len(a),len(b))
    d=max((abs(x-y) for u,v in zip(a,b) for x,y in zip(u,v)),default=float('nan')); same=all(len(u)==len(v) for u,v in zip(a,b))
    print(f'{name:28s} exit {p.returncode}  {time.time()-t:6.1f} s  rows new/stored {len(a)}/{len(b)}  same columns {same}  largest difference {d:.1e}',flush=True)
