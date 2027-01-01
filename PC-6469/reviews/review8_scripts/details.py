# where is the defect 3.5e-2; what does (2.8,1) rest on; two-line version at kappa=1.137 for the Saturn (1.12,1.25); own test of crude's coldest values
import sys,json,numpy as np,io,contextlib
sys.path.insert(0,'scratch/r8/run/solution/code')
import check_lines as cl, tables6 as t6
R,_=t6.ring_rows(); o=cl.lines([r for t in R for r in R[t]]); st=cl.strings(); W=cl.test(o,1,st)+cl.test(o,2,st)
V=sorted(((abs(z[1]),z[1],z[2],a,b,z[0],z[3]) for a,b,q in W for z in q if z[2]>=2e-3),reverse=True)
for v in V[:8]: print('not counted: defect %.2e interp %.1e %s-%s kappa=%.3f n=%d'%(v[1],v[2],v[3],v[4],v[5],v[6]))
for a,b,q in W:
    if (2.8,1.0) in (a,b) or (2.8,1.0)==b: print(a,b,[(round(z[0],3),'%.1e'%z[1],'%.1e'%z[2]) for z in q])
# ratio and factor near the largest not-counted defect
from gg_entropy import sstar_d
for v in V[:3]:
    for l in (v[3],v[4]):
        r=min((r for t in R for r in R[t] if abs(r['O1']-l[0])<3e-5 and abs(r['O2']-l[1])<1e-3),key=lambda r:abs(np.log(r['kap']/v[5]))); h=1e-3*r['Phi']; f=float((sstar_d(r['delta']+h,r['J1'],r['J2'])-sstar_d(r['delta']-h,r['J1'],r['J2']))[0]/(2*h)*r['Phi']/r['Sst']); print('   at',l,'ratio %.3f factor %.3f -> change of S/S* %.4f'%(r['ratio'],f,v[0]*f*r['ratio']))
src=open('sat.py').read().split("print('Saturns 1.12')")[0]; buf=io.StringIO(); g={}
with contextlib.redirect_stdout(buf): exec(src,g)
print('two lines only at 1.137 and 1.35:'); g['test'](1.12,1.,1.25,(1.,1.25),(1.0,1.137,1.35),2.081)
