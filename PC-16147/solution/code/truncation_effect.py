"""Effect of the truncation error of the operator (5,1,4) on the exponents of T1 and T2 at d/R = 6, K = 1.2e6 to 4.85e6 (section 6.6). The zeros of
(5,1,4) lie too high there. In A2, where (6,1,4) is available, the mean error is known (shift_sign.py): 5.7e-5 at k = 2.2e6 and D at 4.85e6. Every
zero of the extension lists is moved down by D*(k/4.85e6)^4, and the rule of final_exponents.py is applied again (median of the 18 fits), with the
constant at its predicted value and with a free constant.
    python3 truncation_effect.py D [D ..]          D = shift at k = 4.85e6: 1.1e-3 (mean in A2), 5.9e-3 (largest shift in T2)"""
import sys, os, glob, tempfile, numpy as np
import analyze, fit_all
from final_exponents import RULE
from fit_harm import solve
from fit_all import CHI
fit_all.EXT=True; src=fit_all.DATA; P=np.log(3)/analyze.DH[6]
def med(irr):
    v=[]; w=[]; top=[]
    for C in RULE[6]:
        for km in (300,1000,3000):
            k,r,n=fit_all.gather(6,irr,C,km,1.2e7); b=CHI[irr]*4/(4*np.pi); v+=[solve(k,np.log(r),J,P,b)[0][1] for J in (2,3)]; w+=[solve(k,np.log(r),J,P,b,freeb=True)[0][1] for J in (2,3)]
        top.append(r[k>1.2e6])
    return 1+np.array(v),1+np.array(w),np.array(top)
print("d/R=6, rule of section 6.1, zeros with K > 1.2e6 moved down by D*(k/4.85e6)^4 (medians of the 18 fits; changes in units of 1e-5)\n| sector | D | constant fixed: median | change of the median | largest change of a fit | constant free: median | change of the median | largest change of a fit | largest and median change of a density in the new range |\n|---|---|---|---|---|---|---|---|---|")
for irr in ('T1','T2'):
    v0,w0,r0=med(irr); print(f"| {irr} | 0 | {np.median(v0):.5f} | | | {np.median(w0):.5f} | | | |")
    for D in [float(x) for x in sys.argv[1:]]:
        with tempfile.TemporaryDirectory() as t:
            for f in glob.glob(f'{src}d6_{irr}_*.npz'):
                q=dict(np.load(f))
                if '_ext_' in f: q['z']=q['z']-1j*D*(q['z'].real/4.85e6)**4
                np.savez(os.path.join(t,os.path.basename(f)),**q)
            fit_all.DATA=t+'/'; v,w,r=med(irr); fit_all.DATA=src
        c=np.abs(r/r0-1); z=lambda x,x0:f"{np.median(x):.5f} | {(np.median(x)-np.median(x0))*1e5:+.0f} | {(x-x0)[np.argmax(abs(x-x0))]*1e5:+.0f}"; print(f"| {irr} | {D:.1e} | {z(v,v0)} | {z(w,w0)} | {c.max()*100:.1f} %, {np.median(c)*100:.2f} % |",flush=True)
