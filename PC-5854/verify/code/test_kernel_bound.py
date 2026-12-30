"""Independent numerical test of the per-level Green bound (PC-980 (R3): Lemmas A9, A7, B5) at and away from the thresholds.
Bound tested: |K| <= C N w(y) w(y'), T^-1|K_y| <= C N w w' on [log(|d|/T), log(T/|w|)]^2, T = 300 N^2.
Lemma A8(e) predicts sup ratio about 2 C_2 = 600 from the arm-arm corner; the core value should be O(1)."""
import sys,numpy as np
from radial import kernel_test
m=int(sys.argv[1]); worst=[0,0,0,0]; n=0
for zeta in sorted({0.0,m/2}):
    for e in (1e-1,1e-2,1e-4,1e-6,1e-8,1e-10):
        row=[0,0,0]
        for s in (1,-1):
            for k in (0,1,3):
                for sg in (1,-1):
                    R,R1,sp,lam,Rc=kernel_test(m,s,k,zeta+sg*e); n+=1
                    row=[max(row[0],R),max(row[1],R1),max(row[2],Rc)]; worst[2]=max(worst[2],sp)
        worst[0]=max(worst[0],row[0]); worst[1]=max(worst[1],row[1]); worst[3]=max(worst[3],row[2])
        print('m=%d threshold %.1f distance %.0e: sup|K| ratio %.3f  sup|K_y|/T ratio %.3f  core ratio %.4f'%(m,zeta,e,*row),flush=True)
for w in (-3.0,-1.0,0.3*max(m,1)+.05,1.7,4.0):
    row=[0,0,0]
    for s in (1,-1):
        for k in (0,1,3,8):
            R,R1,sp,lam,Rc=kernel_test(m,s,k,w); n+=1; row=[max(row[0],R),max(row[1],R1),max(row[2],Rc)]; worst[2]=max(worst[2],sp)
    worst[0]=max(worst[0],row[0]); worst[1]=max(worst[1],row[1]); worst[3]=max(worst[3],row[2])
    print('m=%d w=%.2f: sup|K| ratio %.3f  sup|K_y|/T ratio %.3f  core ratio %.4f'%(m,w,*row),flush=True)
print('m=%d cases %d WORST |K| %.3f |K_y| %.3f core %.4f, Wronskian drift %.1e'%(m,n,worst[0],worst[1],worst[3],worst[2]))
