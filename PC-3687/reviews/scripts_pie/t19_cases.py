"""Claim, case by case: f' of the tracked (definition based) zeros against the limits stated in the proof."""
import pickle,glob,cmath,math,re
from collections import defaultdict
rows=[]
for fn in sorted(glob.glob('zeros_*_*.pkl'),key=lambda s:(s.split('_')[1],int(re.findall(r'(\d+)\.pkl',s)[0]))):
    w=fn.split('_')[1]; n=int(re.findall(r'(\d+)\.pkl',fn)[0]); R=pickle.load(open(fn,'rb'))
    a=[r for r in R if r[1].real>=0.5]; b=[r for r in R if r[1].real<0.5]
    m1=max((abs(r[2]) for r in a),default=0); m1r=max((abs(r[2]+1) for r in a),default=0)
    dev=0;cnt=0;mxchi=0;worst=None
    for t,s,fp,ok in b:
        chi=(1-s)/t; 
        if abs(chi.imag)>0.15:
            c=chi if chi.imag<0 else chi.conjugate()
            f=fp if chi.imag<0 else fp.conjugate()
            lim=-cmath.log(c-1)/(math.log(2)-cmath.log(c)+cmath.log(c-1)); d=abs(f-lim); cnt+=1
            if d>dev: dev=d;worst=(t,s)
        mxchi=max(mxchi,chi.real)
    far=[r for r in b if ((1-r[1])/r[0]).real>1.3]
    mf=min((r[2].real for r in far),default=float('nan'))
    left=min(( (r[1]+r[0]).real+(r[0].real-1) for r in b),default=0)
    rows.append((w,n,len(a),m1,m1r,cnt,dev,mxchi,mf,left))
print(" M    n  #Re s>=1/2  max|f'|  max|f'+1| | #chi nonreal  max|f'-limit(chi)|  max Re chi  min Re f' (Re chi>1.3)  min[Re w+(T-1)]")
for r in rows: print(f"{r[0]:>2s} {r[1]:4d} {r[2]:7d}     {r[3]:.4f}   {r[4]:.4f}  |  {r[5]:5d}        {r[6]:.4f}            {r[7]:.4f}      {r[8]:.4f}            {r[9]:.3f}")
