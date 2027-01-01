"""Resolution and gauge test: solutions at the same (kappa,Omega1,Omega2) stored by different runs (different grid or reference metric).  Relative differences of S, J1, J2,
binned by z = xi^2 size^2 (the larger value of the pair; size=min(1,S^(1/3))), the quantity on which the data cut of tables6.py acts, and separately for the region of the largest S/S*_K
and for the runs Qm*: the solution with the largest S/S*_K of a line, solved again on a finer grid.
usage: resolution.py"""
import sys; from tables6 import *; from itertools import combinations
z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
def pairs(tags,saturn):
    D={}; out=[]
    for t in have(tags):
        for r in load(t):
            if ('Sc' in r)==saturn and r['kerr']<1e-3 and max(r.get('axes',[0.]))<AXC: D.setdefault((round(np.log(r['kap']),5),round(np.log(r['O1']-1),5),round(r['O2'],5)),[]).append((t,r))
    for k,v in D.items():
        for (t,a),(u,b) in combinations(v,2):
            if t!=u and (a['n']!=b['n'] or abs(a['a']-b['a'])>1e-4 or abs(a['nu']-b['nu'])>1e-4 or abs(a['S']/b['S']-1)>1e-9): out.append(dict(z=max(z(a),z(b)),dS=abs(a['S']/b['S']-1),dJ1=abs(a['J1']/b['J1']-1),dJ2=abs(a['J2']/b['J2']-1) if min(a['O2'],b['O2'])>0 else 0.,kap=a['kap'],O1=a['O1'],O2=a['O2'],t=t,u=u))
    return out
def maxima_change():
    """runs Qm*, Qc*, QS*: S/S*_K of the finer solution against the stored ones at the same parameters.  Phi is taken from the net (it does not depend on the single solution), delta=Phi+kappa S/2pi+(Omega1-1)J1+(Omega2-1)J2"""
    R,_=ring_rows(); T,_=sat_rows(); A=[(t,r) for X in (R,T) for t in X for r in X[t]]; out=[]
    for t in have([t for t in CHECK if re.match('Q[mcS]',t)]):
        for q in load(t):
            if q['kerr']>1e-3 or max(q.get('axes',[0.]))>AXC: print('   %s: outside the cut (kappa error %.1e)'%(t,q['kerr'])); continue
            for u,r in A:
                if ('Sc' in r)==('Sc' in q) and abs(r['kap']/q['kap']-1)<1e-5 and abs(r['O1']-q['O1'])<1e-6 and abs(r['O2']-q['O2'])<1e-6:
                    d=r['Phi']+q['kap']*q['S']/(2*np.pi)+(q['O1']-1)*q['J1']+(q['O2']-1)*abs(q['J2']); x=q['S']/float(sstar_d(np.array([d]),np.array([q['J1']]),np.array([abs(q['J2'])]))[0]); out.append((t,u,q['kap'],q['O1'],q['O2'],r['n'],q['n'],z(r),z(q),q['S']/r['S']-1,q['J1']/r['J1']-1,abs(q['J2']/r['J2'])-1 if q['O2'] else 0.,r['ratio'],x,'Sc' in q))
    return out
def row(q,lab,two):
    f=lambda k:'%.0e, %.0e, %.0e'%(np.median([p[k] for p in q]),np.quantile([p[k] for p in q],.95),max(p[k] for p in q)); return '| %s | %d | %d | %s | %s | %s |'%(lab,len(q),len({tuple(sorted((p['t'],p['u']))) for p in q}),f('dS'),f('dJ1'),f('dJ2') if two else '–')
if __name__=='__main__':
    e=[0,1e-4,1e-3,1e-2,.1]; A=pairs(S1+COLD+DS+CHECK,False); B=pairs(SAT+SDS+CHECK,True); near=lambda p:p['kap']<(1.1 if p['O2']==0 else .8)*p['O1']
    for name,P,two in (('singly spinning rings',[p for p in A if p['O2']==0],0),('doubly spinning rings',[p for p in A if p['O2']>0],1),('black Saturns',B,1)):
        print(name+'\n| z = ξ²·size² | pairs of solutions | pairs of runs | S: median, 95 %, max | J₁: median, 95 %, max | J₂: median, 95 %, max |')
        for lo,hi in zip(e,e[1:]):
            q=[p for p in P if lo<=p['z']<hi]
            if q: print(row(q,'%.0e–%.0e'%(lo,hi),two))
        q=[p for p in P if p['z']<ZC and near(p)]
        m=[p for p in P if p['z']<ZC and 'Qm' in (p['t'][:2],p['u'][:2])]
        if m: print(row(m,'maxima of the lines, finer grid',two))
        if q: print(row(q,'cold part, all z<%g'%ZC,two)); print('   cold part = kappa/Omega1 < 1.1 (Omega2=0) or < 0.8 (Omega2>0): Omega1 from %.3f to %.3f, kappa/Omega1 from %.3f'%(min(p['O1'] for p in q),max(p['O1'] for p in q),min(p['kap']/p['O1'] for p in q)))
        print('   largest differences for z<%g:'%ZC); [print('  z %(z).1e dS %(dS).1e dJ1 %(dJ1).1e dJ2 %(dJ2).1e at (%(kap).4f,%(O1).4f,%(O2).2f) %(t)s/%(u)s'%p) for p in sorted([p for p in P if p['z']<ZC],key=lambda p:-p['dS'])[:5]]
    print('\nfiner grids (Qm: largest S/S*_K of a line, Qc: cold end, QS: Saturns)\n| run | stored in | κ | Ω₁ | Ω₂ | grid | finer grid | z | z, finer | dS | dJ₁ | dJ₂ | S/S* | S/S*, finer |'); M=maxima_change()
    for m in sorted(M,key=lambda m:(m[0][:2],m[4],m[3])): print('| %s | %s | %.4f | %.4f | %.2f | %s | %s | %.0e | %.0e | %+.1e | %+.1e | %+.1e | %.4f | %.4f |'%(m[:5]+(','.join(map(str,m[5])),','.join(map(str,m[6])))+m[7:14]))
    for lab,f in (('maxima, one spin',lambda m:m[0][:2]=='Qm' and m[4]==0),('maxima, two spins',lambda m:m[0][:2]=='Qm' and m[4]>0),('cold ends',lambda m:m[0][:2]=='Qc'),('Saturns',lambda m:m[14])):
        v=[abs(m[13]-m[12]) for m in M if f(m)]
        if v: print('change of S/S*, %s: %d pairs, median %.1e, max %.1e'%(lab,len(v),np.median(v),max(v)))
