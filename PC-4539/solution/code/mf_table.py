"""Tables of solution.md, Section 5.8: mf_table.py compare (saddle point against the lattice, N -> infinity and largest size) | sim (finite-N simulation of the mean-field model against the saddle point)"""
import sys,os,json,numpy as np, make_tables as mt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/'); Q=json.load(open(D+'meanfield.json')); MF={r['T']:r for r in Q['rows']}
if sys.argv[1]=='compare':
    sys.argv=['x','scalar']; import extrapolate as ex; E={r['T']:r for r in ex.rows()}; R=mt.load(*mt.SC); import summary_table as st; A=st.column('scalar')      # T <= 0.15: same entries as in the table of section 0
    print('| T | s*, mean field | s*, 2D (N → ∞) | T k(s*⁻)/r₀, mean field | T k(s*⁻)/r₀, 2D (L = 16) | k(s*⁻)/k(0), mean field | barrier −min e_D |'); print('|'+'---|'*7)
    for T in sorted([t for t in MF if t is not None])+[None]:
        m=MF[T]; e=E.get(T); b=mt.best(R,T,16,0); lt=np.log(T) if T else 0
        if T is not None and (T==.12 or (e is None and T>.15)): continue
        print('| %s | %s | %s | %.3g | %s | %s | %.3f |'%(mt.f(T) if T else '∞ (log ρ̃)','%.4f'%m['s'] if m['s']>.01 else '%.3g'%m['s'],'%.4f(%.0f)'%(lt+e['l'],max(1,1e4*e['e'])) if e else A[T][0]+('' if '(L' in A[T][0] else ' (L = 16)') if T in A else '',m['kT'],'%.3g'%b['kT'] if b and (T is None or T>=.15) else '','%.2f'%(m['kT']/T/m['k0']) if T else '',-m['barrier']))
else:
    R=json.load(open(D+'meanfield_sim.json')); print('| T | N | population M | guide exponent/N | log ρ̃(0⁺) | T k(s*⁻)/r₀ |'); print('|'+'---|'*6)
    for T in sorted({r['T'] for r in R if r['T']})+[None]:
        for N in sorted({r['L']**2 for r in R if r['T']==T}):
            for M in sorted({r['M'] for r in R if r['T']==T and r['L']**2==N}):
                g={}; [g.setdefault(r['alpha'],[]).append(r) for r in R if r['T']==T and r['L']**2==N and r['M']==M]; a,w=max(g.items(),key=lambda q:np.mean([r['lnrho'] for r in q[1]])); l=np.array([r['lnrho'] for r in w]); k=np.array([r['kT'] for r in w])
                print('| %s | %d | %d | %.2f | %.4f(%.0f) | %.3f(%.0f) |'%(mt.f(T),N,M,a,l.mean(),max(1,1e4*max(l.std()/max(1,len(l)-1)**.5,np.mean([r['err'] for r in w])/len(w)**.5)),k.mean(),max(1,1e3*k.std()/max(1,len(k)-1)**.5)))
        print('| %s | ∞ (saddle point) | | | %.4f | %.3f |'%(mt.f(T),MF[T]['lnrho'],MF[T]['kT']))
