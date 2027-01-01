"""Lines of constant (Omega1,Omega2) whose largest S/S*_K is at the coldest solution used (marked ">=" in Secs. 6.4, 6.5): colder solutions of the same runs that fail the accuracy cut z<.01 but have z<.1
(z = xi^2 min(1,S^(2/3)) + error of the surface gravity) and pass the other cuts (error of the surface gravity <1e-3, conical defects); a run is followed up to its first failure (weak=True in tables6.py).  Phi along the runs as in tables6.py.  Printed: kappa_c and S/S* of the coldest solution used; kappa, S/S*, z of the colder ones.  S/S* is uncertain by about .01 there.  A few seconds."""
import numpy as np, tables6 as t6
def lines(rows,sel):
    G={}
    for t in rows:
        for r in rows[t]:
            if sel(r): G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    return G
z=lambda r:r['xi2']*min(1.,r['S']**(2/3))+r['kerr']
for name,f,sel in (('rings',t6.ring_rows,lambda r:r['O2']>0),('Saturns',t6.sat_rows,lambda r:True)):
    A,B=lines(f()[0],sel),lines(f(weak=True)[0],sel); o=[]; n=0; print('%s: line: kappa_c, largest S/S* of the solutions used | colder solutions: kappa S/S* (z)'%name)
    for k in sorted(A):
        q=A[k]; x=np.array([r['kap'] for r in q])
        if len(np.unique(x.round(3)))<4 or x.max()/x.min()<1.25: continue
        m=max(q,key=lambda r:r['ratio']); kc=x.min()
        if m['kap']>kc*1.0005: continue
        w=sorted([r for r in B[k] if r['kap']<kc*.9995],key=lambda r:-r['kap']); n+=1
        print('   (%.4g,%.3g): %.3f, %.4f | %s'%(*k,kc,m['ratio'],'; '.join('%.3f %.4f (%.3f)'%(r['kap'],r['ratio'],z(r)) for r in w) or 'none'))
        if w: t=max([m]+w,key=lambda r:r['ratio']); o.append((k,1-w[-1]['kap']/kc,t['ratio']-m['ratio'],t['ratio'],t['ratio']-w[-1]['ratio'],max(z(r) for r in w),min(z(r) for r in w)))
    g=max(o,key=lambda v:v[2]); print('SUM %s: %d of %d lines continued, kappa lower by %.1f to %.1f %%; z %.4f to %.4f; largest increase of S/S* %.4f at (%.4g,%.3g); largest S/S* %.4f at (%.4g,%.3g)'%(name,len(o),n,100*min(v[1] for v in o),100*max(v[1] for v in o),min(v[6] for v in o),max(v[5] for v in o),g[2],*g[0],max(v[3] for v in o),*max(o,key=lambda v:v[3])[0]))
    print('SUM %s: S/S* falls again at the end on %d lines: %s'%(name,sum(v[4]>0 for v in o),' '.join('(%.4g,%.3g):%.4f'%(*v[0],v[4]) for v in o if v[4]>0)))
