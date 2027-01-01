import sys,os; sys.path.insert(0,'scratch/r7/run/solution/code'); os.chdir('scratch/r7/run/solution/code')
import numpy as np, warnings; warnings.filterwarnings('ignore')
import check_lines as cl, tables6 as t6
R,_=t6.ring_rows(); T,_=t6.sat_rows(); lim=2e-3
for name,Q in (('rings',R),('Saturns',T)):
    o=cl.lines([r for t in Q for r in Q[t]]); st=cl.strings() if name=='rings' else {}
    for w in (1,2):
        X=[(abs(z[1]),z[2],a,b,z[0],z[3]) for a,b,q in cl.test(o,w,st) for z in q]; e=[x for x in X if x[1]>=lim]; u=[x for x in X if x[1]<lim]
        print(name,'which',w,'used',len(u),'largest',max(u)[:5],'| excluded',len(e),'largest defects:',[('%.1e'%x[0],'%.1e'%x[1],x[2],x[3],'%.3f'%x[4]) for x in sorted(e,reverse=True)[:4]])
        n=[x for x in u if x[0]>3*max(x[1],1e-4)]; print('   used tests with a defect more than 3 times the estimated interpolation error (and >3e-4):',len(n),[('%.1e'%x[0],'%.1e'%x[1],x[2],x[3],'%.3f'%x[4]) for x in sorted(n,reverse=True)[:6]])
# line (1.03,1.15) coarse test: kappa values
cl.GAP=.6; o=cl.lines([r for t in R for r in R[t]])
for a,b,q in cl.test(o,2):
    if a[0]==1.03 and 1.15 in (a[1],b[1]): print('coarse',a,b,[('%.3f'%z[0],'%.1e'%z[1],'%.1e'%z[2]) for z in q])
# cold doubly spinning Saturns: two-line test, J2/Omega2 linear in Omega2^2
o=cl.lines([r for t in T for r in T[t]]); print(sorted(o))
def g(k,n,x): return float(np.exp(o[k][2][n](np.log(x))))
for a,b in (((1.12,1.0),(1.12,1.25)),((1.12,.5),(1.12,1.0)),((1.2,.5),(1.2,1.0))):
    lo=max(np.exp(o[a][0]),np.exp(o[b][0])); hi=min(np.exp(o[a][1]),np.exp(o[b][1]))
    for x in np.geomspace(lo,hi,6):
        d=g(b,'Phi',x)-g(a,'Phi',x); I=-.5*(b[1]**2-a[1]**2)*.5*(g(a,'J2',x)/a[1]+g(b,'J2',x)/b[1]); print('Saturn lines',a,b,'kappa %.3f dPhi/Phi %.4f defect %.1e'%(x,d/g(a,'Phi',x),(d-I)/g(a,'Phi',x)))
