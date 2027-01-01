"""Markdown tables of solution.md, Section 5/6, generated from the data files (no numbers typed by hand).
Rule: for every (T,L) use the largest population available; average runs with the same guide exponent; keep the exponent with the largest mean ln rho~ (finite-population bias is downward).
  A run with a smaller population (M >= 1200) and another exponent replaces it if its ln rho~ is larger by more than two standard errors (the guide of the large run was too strong or too weak).
Where runs with improved proposals and adapted guide exist (key aq), only these are used.
Tensorial model, e = 0: ln rho~ and s* are means over the runs with good guides at the largest population plus the correction for the finite population (point); k is the mean over the same runs; tables with e > 0 use one population, without the correction (tb).
usage: make_tables.py sstar|kstar|ratios|branch|compact|chi|kexp|pop|popq|lowT|k0low|cc|variants|runs|gscan  (scalar)   tsstar|tkstar|tkexp|tratios|tbranch|tcompact|tchi|tpop|tguide|tguide32|tdrift|tstart|tindep|tsimple|tsimpleruns  (tensorial)"""
import sys,os,json,numpy as np
D=os.environ.get('EPM_DATA',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')); load=lambda *f:sum([json.load(open(os.path.join(D,x))) for x in f if os.path.exists(os.path.join(D,x))],[])
SC=('guided_E0_a.json','guided_E0_b.json','guided_E0_L6.json','guided_E0_big.json','guided_E0_big2.json','guided_branch2.json','guided_branch3.json','guided_E0_moreT.json','guided_E0_q.json','guided_branch_new.json'); TE=('tensor_E0_new.json',); TB=('tensor_E0_new.json','tensor_branch_new.json')
RS=1.5                                                                     # error of one run = RS x block error: independent runs with equal parameters scatter by 1.0-1.7 times the block error (section 5), because the blocks are short
def er(r): return RS*r['err']
def cum(r):
    """second-cumulant correction D/2 of ln rho~ for the finite population (4.2; test: population_correction.py): D = b Var(mean over b events), from the last 6 of 9 parts of the run (key bl)"""
    return .5*float(np.var(r['bl'][3:],ddof=1))*r['nu']*r['L']**2/9 if r.get('bl') else 0.0
def groups(R,T,L,x):
    v=[r for r in R if r['T']==T and r['L']==L and abs(r['e']/(T or 1)-x)<1e-6 and r['rc']==0]
    if not v: return []
    g={}
    for r in v: g.setdefault((r['M'],round(r['alpha'],4),r.get('aq',0),round(r.get('a2',0),4),r.get('b2',0)),[]).append(r)      # aq: guide with the adapted one-body part; a2, b2: exponent and quadratic term of the elastic energy (tensorial model)
    out=[]
    for (M,a,q_,a2,b2),w in g.items(): l=np.array([r['lnrho'] for r in w]); e=max(np.sqrt(np.sum([er(r)**2 for r in w]))/len(w),l.std(ddof=1)/len(l)**.5 if len(l)>2 else 0); out.append(dict(M=M,a=a,a2=a2,b2=b2,aq=q_,n=len(w),l=l.mean(),e=e,c=np.mean([cum(r) for r in w]),kT=np.mean([r['kT'] for r in w]),kTe=np.std([r['kT'] for r in w])/max(1,len(w)-1)**.5,u=np.mean([r['u'] for r in w]),nu=max(r['nu'] for r in w)))
    return sorted(out,key=lambda g:-g['l'])
def best_imp(R,T,L):
    """tensorial model, e = 0 (key 'imp'): largest population; of the two guides the one with the larger ln rho~ (mean over the runs with this guide).  Error: error of the mean and half the difference between the guides, in quadrature (k: half the difference, at least 2 %).  Of the guide scans at L = 12, M = 1200 (more than three guides) only those within .006 of the best count."""
    g=groups([r for r in R if r.get('imp')],T,L,0)
    if not g: return None
    g=[q for q in g if q['M']==max(r['M'] for r in g)]; g=[q for q in g if len(g)<=3 or q['l']>g[0]['l']-.006]; b=dict(g[0]); d=(b['l']-g[-1]['l'])/2; k=abs(b['kT']-g[-1]['kT'])/2; b.update(e=float(np.hypot(b['e'],d)),kTe=float(max(k,.02*b['kT'])),alt=g[-1]['l'],imp=1); return b
def common(R,T):
    """tensorial model: guides that were run with the largest population at two or more sizes L >= 8 (a guide used at one size only, e.g. a weaker one at L = 24, would bias the dependence of k on the size)"""
    R=[r for r in R if r.get('imp')==2 and r['T']==T and r['e']==0 and r['rc']==0 and r['L']>=8]; g={}
    for L in {r['L'] for r in R}:
        v=[r for r in R if r['L']==L]; M=max(r['M'] for r in v)
        for r in v:
            if r['M']==M: g.setdefault((round(r['alpha'],4),round(r.get('a2',0),4),r.get('b2',0)),set()).add(L)
    return {k for k,v in g.items() if len(v)>1}
def point(R,T,L,M=None,cut=.015):
    """tensorial model, e = 0: ln rho~ at the largest population (or M), mean m over the runs with good guides (used at two or more sizes, function common, and not more than cut below the best), plus the population correction c=D/2.
    Error: statistical (RS x block error), the correction itself and half the difference between the guides (divided by the root of their number), in quadrature.  k: mean over the same runs, error 5 % (scatter between runs) divided by the root of their number"""
    K=common(R,T); g=[q for q in groups([r for r in R if r.get('imp')==2],T,L,0) if (q['a'],q['a2'],q['b2']) in K]
    if not g: return None
    M=M or max(q['M'] for q in g); g=[q for q in g if q['M']==M]
    if not g: return None
    g=[q for q in g if q['l']>g[0]['l']-cut]; n=np.array([q['n'] for q in g]); l=np.array([q['l'] for q in g]); w=n/n.sum(); m=float(w@l); c=float(w@[q['c'] for q in g]); st=np.sqrt(((w*[q['e'] for q in g])**2).sum()); sp=(l.max()-l.min())/2/len(g)**.5
    k=float(w@[q['kT'] for q in g]); return dict(M=M,n=int(n.sum()),m=m,c=c,l=m+c,e=float(np.sqrt(st**2+c**2+sp**2)),kT=k,kTe=.05*k/n.sum()**.5,imp=1)
def tb(complete=False):
    """tensorial model, active branch.  T <= 0.3: complete guide, M = 1200 (e = 0, L = 16: 2400).  T >= 0.5, L = 12: simple guide at e = 0 (M = 9600) and for 0 < e/T <= 0.2 (M = 3600, tensor_branch_simple.json), complete guide with M = 4800 otherwise; where both were run at e > 0 the run with the largest ln rho~ counts.  L = 16, T >= 0.5: not used (complete guide, population too small)"""
    hi=lambda r:r['T'] is None or r['T']>=.5
    if complete: return [r for r in load(*TB) if r['e']>0 or r['M']==(2400 if r['L']>=16 else 4800 if r['L']==12 and hi(r) else 1200)]        # earlier version: complete guide in all rows
    B=[r for r in load(*TB) if (r['e']>0 or r['M']==(2400 if r['L']>=16 else 1200)) and not (hi(r) and (r['e']==0 or r['L']>12))]
    for r in load('tensor_branch_simple.json'):
        c=[q for q in B if (q['T'],q['L'])==(r['T'],r['L']) and abs(q['e']-r['e'])<1e-9]
        if all(q['lnrho']<r['lnrho'] for q in c): B=[q for q in B if not any(q is z for z in c)]+[r]
    return B+[r for r in load('tensor_simple_guide.json') if r['L']==12]
def best(R,T,L,x,minM=0):
    if x==0 and minM==0 and any(r.get('imp') and r['T']==T for r in R): return best_imp(R,T,L)
    g=groups(R,T,L,x)
    if not g: return None
    if any(q['aq'] for q in g): g=[q for q in g if q['aq']]       # runs with improved proposals and adapted guide are preferred to older ones
    Mm=max(q['M'] for q in g); h=[q for q in g if q['M']==Mm] if minM==0 else g; b=h[0]; b['alt']=h[1]['l'] if len(h)>1 else np.nan
    o=[q for q in g if q['aq'] and 1200<=q['M']<Mm and q['l']-b['l']>2*np.hypot(q['e'],b['e'])] if minM==0 and x==0 else []      # a better guide that was run with a smaller population only (groups are sorted by ln rho~)
    if o: b=dict(o[0],alt=b['l'])
    return b
def pm(x,e):
    """x(e): error with one digit, in units of the last digit of x; powers of ten for |x| < 10^-3"""
    if 0<abs(x)<1e-3: q=int(np.floor(np.log10(abs(x)))); return pm(x/10.**q,e/10.**q)+'·10'+str(q).translate(str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻'))
    d=-int(np.floor(np.log10(float('%.0e'%e)))); return '%.*f(%.0f)'%(d,x,e*10**d) if d>0 else '%.0f(%.0f)'%(round(x/10**-d)*10**-d,round(e/10**-d)*10**-d)
nz=lambda x:0.0 if abs(x)<5e-5 else x      # no '-0.0000' in the tables
def f(T): return '∞' if T is None else '%g'%T
def lab(q): return '(%.2f, %.2f%s)'%(q['a'],q['a2'],', %g'%q['b2'] if q.get('b2') else '')
def Ts(R): return sorted({r['T'] for r in R if r['T']})+([None] if any(r['T'] is None for r in R) else [])
def sstar(R,Ls):
    """s*(T) for every size, best population and guide; last column: ln rho~ at the largest size"""
    print('| T | '+' | '.join('L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(len(Ls)+1))
    for T in Ts(R):
        if T is not None and T<(.1 if 'ts' in sys.argv[1] else .15): continue                      # below this the resolution of ln rho~ is not sufficient: use lowT
        row=[]
        for L in Ls: b=(point(R,T,L) if 'ts' in sys.argv[1] else best(R,T,L,0)); row.append('%.4f(%.0f)'%((np.log(T) if T else 0)+b['l'],max(1,1e4*b['e'])) if b else '')
        print('| %s | %s |'%('%s'%f(T) if T else '∞: log ρ̃',' | '.join(row)))
def kstar(R,Ls):
    """T k(s*-)/r0 for every size (e -> 0+): does the jump survive N -> infinity?  Error: scatter between runs of the best guide."""
    print('| T | '+' | '.join('L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
    for T in Ts(R):
        if T is not None and T<(.1 if sys.argv[1][0]=='t' else .15): continue
        c=[]
        for L in Ls: b=point(R,T,L) if sys.argv[1][0]=='t' else best(R,T,L,0); s=b and b['kT']<10; c.append((('%.3f(%.0f)'%(b['kT'],max(1,1e3*b['kTe'])) if s else '%.1f(%.1f)'%(b['kT'],b['kTe'])) if b['n']>1 or b.get('imp') else ('%.3f' if s else '%.1f')%b['kT']) if b else '')
        print('| %s | '%f(T)+' | '.join(c)+' |')
def ratios(R,model,Ls):
    """k(s*-)/k(0): largest size with data, k(0) from direct simulation (L=32)"""
    K={r['T']:r for r in load('k0_table.json') if r['model']==model}; o=[]
    for T in Ts(R):
        if T is None or T not in K or T<(.1 if model=='tensor' else .15): continue
        b=[point(R,T,L) if model=='tensor' else best(R,T,L,0) for L in Ls]; b=[q for q in b if q]; v=[q['kT']/T/K[T]['k32'] for q in b[-2:]]; rv=revised(simple_runs(),T) if model=='tensor' and T>=.5 else None; v=[rv['k']/T/K[T]['k32']] if rv else v; o.append('%.2f (T = %g)'%(np.mean(v),T))
    print(', '.join(o),end='')
def branch(R,Ls,TT):
    for T in TT:
        xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T}); print('\nT = %s\n'%f(T)); print('| ψ/r₀ | '%() + ' | '.join('%s, L=%d | %s, L=%d'%('s' if T else 'log ρ̃',L,'k/r₀' if T else 'T k/r₀',L) for L in Ls)+' |'); print('|'+'---|'*(1+2*len(Ls)))
        for x in xs:
            c=[]
            for L in Ls: b=best(R,T,L,x); c.append('%.4f(%.0f) | %.3g'%(nz((np.log(T) if T else 0)+b['l']),max(1,1e4*b['e']),b['kT']/(T or 1)) if b else ' | ')
            print('| %.2f | '%(x-1)+' | '.join(c)+' |')
def compact(R,L,TT):
    """one size, all temperatures"""
    xs=sorted({round(r['e']/(T or 1)-1,6) for T in TT for r in R if r['T']==T and r['L']==L}); print('| ψ/r₀ | '+' | '.join('s | k/r₀' if T else 'log ρ̃ | T k/r₀' for T in TT)+' |'); print('|'+'---|'*(1+2*len(TT))); print('| | '+' | '.join('**T = %s** | '%f(T) for T in TT)+' |')
    for x in xs:
        c=[]
        for T in TT: b=best(R,T,L,x+1); c.append('%.4f(%.0f) | %.3g'%(nz((np.log(T) if T else 0)+b['l']),max(1,1e4*b['e']),b['kT']/(T or 1)) if b else ' | ')
        if any(q!=' | ' for q in c): print('| %.2f | '%x+' | '.join(c)+' |')
def chi(R,Ls,TT,deg=4,x0=.08,Tn=False):
    """chi_s = -dk/ds on the active branch.  For every (T,L) s is fitted by a polynomial in y=ln(x+x0), x=psi/r0+1, jointly to s(x_i) and to ds/dx = -r0/k(x_i) (k from the Hellmann-Feynman formula, error 4 %); then k/r0=-1/s', chi/r0=-s''/s'^3 (derivatives with respect to x). '—': error above 30 %."""
    X=(0.,.05,.2,.5,1.0); print('| T | L | '+' | '.join('ψ/r₀ = %.2f'%(x-1) for x in X)+' | s = 0, direct (L = 16) | χ²/dof |'); print('|'+'---|'*(4+len(X))); P=np.arange(deg+1)
    cd={(r['T'],r['L']):r for r in load('chi0_direct.json') if r['model']==('tensor' if Tn else 'scalar')}
    D0=lambda y:y[:,None]**P; D1=lambda y:P*y[:,None]**np.maximum(P-1,0); D2=lambda y:P*(P-1)*y[:,None]**np.maximum(P-2,0)
    for T in TT:
        for L in Ls:
            xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T and r['L']==L}); g=[(x,best(R,T,L,x)) for x in xs if best(R,T,L,x)]
            if len(g)<8: continue
            x=np.array([q[0] for q in g]); y=np.log(x+x0); s=np.array([(np.log(T) if T else 0)+q[1]['l'] for q in g]); e=np.maximum([q[1]['e'] for q in g],3e-4); d=-np.array([(T or 1)/q[1]['kT'] for q in g]); de=.04*abs(d)
            A=np.concatenate([D0(y)/e[:,None],D1(y)/(x+x0)[:,None]/de[:,None]]); b=np.concatenate([s/e,d/de]); c,*_=np.linalg.lstsq(A,b,rcond=None); C=np.linalg.inv(A.T@A); c2=((A@c-b)**2).sum()/(len(b)-deg-1); S=np.random.default_rng(0).multivariate_normal(c,C*max(1,c2),400)
            def val(c,z): yy=np.log(np.array([z+x0])); s1=(D1(yy)@c)[0]/(z+x0); s2=((D2(yy)@c)[0]-(D1(yy)@c)[0])/(z+x0)**2; return -s2/s1**3
            cell=[]
            for z in X: a=val(c,z); er=np.std([val(q,z) for q in S]); cell.append(pm(a,er) if z<=x.max()+1e-9 and er<.3*abs(a) else '—')
            r=cd.get((T,L)); print('| %s | %d | '%(f(T),L)+' | '.join(cell)+' | %s | %.1f |'%(pm(r['chi'],r['echi']) if r else '',c2))
def pop(R,Ls):
    """population dependence at e=0: for each M the exponent with the largest ln rho~"""
    print('| T | L | s* (population M; guide exponent per site) |'); print('|---|---|---|')
    for T in Ts(R):
        for L in Ls:
            g=groups(R,T,L,0); Ms=sorted({q['M'] for q in g})
            if len(Ms)>1: print('| %s | %d | %s |'%(f(T),L,', '.join('%.4f(%.0f) (%d; %g)'%((np.log(T) if T else 0)+b['l'],max(1,1e4*b['e']),M,b['a']) for M in Ms for b in [max([q for q in g if q['M']==M],key=lambda q:q['l'])])))
def popq(R,Ls,Ms=(300,1200,4800,19200)):
    """runs with the adapted guide at e=0: s* and T k/r0 against the population M, for the guide exponent that is used in the table of s* (+-0.015)"""
    R=[r for r in R if r.get('aq') and r['e']==0]; print('| T | L | '+' | '.join('M = %d'%M for M in Ms)+' |'); print('|'+'---|'*(2+len(Ms)))
    for T in Ts(R):
        for L in Ls:
            c=[]
            b0=best(R,T,L,0)
            for M in Ms: g=[q for q in groups(R,T,L,0) if q['M']==M and abs(q['a']-b0['a'])<.0151]; c.append('%.4f(%.0f), %.3f'%((np.log(T) if T else 0)+g[0]['l'],max(1,1e4*g[0]['e']),g[0]['kT']) if g else ' ')
            if sum(q!=' ' for q in c)>1: print('| %s | %d | '%(f(T) if T else '∞: log ρ̃',L)+' | '.join(c)+' |')
def lowT_rows():
    """s* = int_0^1 dx r0/k(x), x=psi/r0+1, trapezoidal rule in x with the measured r0/k (largest size)"""
    R=load('lowT_branch.json'); out=[]
    for T in Ts(R):
        for L in sorted({r['L'] for r in R}):
            xs=sorted({round(r['e']/T,6) for r in R if r['T']==T and r['L']==L}); q=[[T/r['kT'] for r in R if r['T']==T and r['L']==L and abs(r['e']/T-x)<1e-6 and r['rc']==0] for x in xs]
            if len(xs)<3 or xs[-1]<1 or any(not a for a in q): continue
            m=np.array([np.mean(a) for a in q]); e=np.array([np.std(a)/max(1,len(a)-1)**.5 for a in q]); w=np.zeros(len(xs)); d=np.diff(xs); w[:-1]+=d/2; w[1:]+=d/2; out.append(dict(model='scalar',T=T,L=L,s=float((w*m).sum()),e=float(np.sqrt(((w*e)**2).sum())),k0=float(1/m[-1]),ks=float(1/m[0])))
    return out
def lowT():
    g=lambda x:'%.4g'%x if x<1e4 else '%.0f'%float('%.4g'%x); h=lambda x:'%.3g'%x if x>=1e-3 else (lambda q:'%.2f·10%s'%(x/10.**q,str(q).translate(str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻'))))(int(np.floor(np.log10(x))))
    K=load('k0_table.json'); print('| T | L | s* from (5.1) | k(s*⁻)/r₀ | k(0)/r₀ (chain) | k(0)/r₀ (direct simulation, L = 16 / 32) | r₀/k(0) |'); print('|'+'---|'*7)
    for r in lowT_rows(): k=[q for q in K if q['model']=='scalar' and q['T']==r['T']][0]; print('| %g | %d | %s | %s | %s | %s / %s | %s |'%(r['T'],r['L'],pm(r['s'],r['e']),g(r['ks']),g(r['k0']),g(k['k16']),g(k['k32']),h(1/k['k32'])))
def k0low():
    """temperature range of arXiv:2305.00219: unbiased activity k(0), s* = r0/k(0) (lower bound (F2), sharp at low T), k(0)exp(E_c/T) with E_c = x_c^(3/2) and the thresholds x_c of the source, Fano factor F = chi_s(0)/k(0)"""
    K=load('k0_lowT.json'); XC=dict(scalar=.281,tensor=.560); g={(r['model'],r['T'],r['L']):r for r in K}; Ls=sorted({r['L'] for r in K})
    sup=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻'); num=lambda x,d=2:(lambda m,q:'%s·10%s'%(m,str(int(q)).translate(sup)))(*('%.*e'%(d,x)).split('e'))
    print('| T | '+' | '.join('%s: k(0), L = %s | s* = r₀/k(0) | k(0)e^{E_c/T} | F'%(n,' / '.join(map(str,Ls))) for n in ('scalar','tensorial'))+' |'); print('|'+'---|'*9)
    for T in sorted({r['T'] for r in K},reverse=True):
        c=[]
        for m in ('scalar','tensor'): q=[g[(m,T,L)] for L in Ls]; b=q[-1]; c.append('%s | %s | %.2f | %d'%(' / '.join(num(r['k0'],1) for r in q),num(10**b['log10_s_low'],1),b['k0']*np.exp(XC[m]**1.5/T),float('%.2g'%b['F'])))
        print('| %g | '%T+' | '.join(c)+' |')
def variants():
    V=load('guided_E0_variants.json'); R0=load(*SC); print('| kernel | T | log ρ̃(0⁺), L = 8 | L = 12 | T·k(s*⁻)/r₀, L = 8 | L = 12 |'); print('|'+'---|'*6)
    for v,n in (('OBc','(a) OBc, adopted'),('sym','(c) sym'),('OB','(b) OB')):
        for T in (0.3,1.0,None):
            g=[best(R0 if v=='OBc' else [r for r in V if r['variant']==v],T,L,0) for L in (8,12)]; print('| %s | %s | '%(n,f(T))+' | '.join('%.4f(%.0f)'%(q['l'],max(1,1e4*q['e'])) for q in g)+' | '+' | '.join('%.3g'%q['kT'] for q in g)+' |')
def cc():
    d=json.load(open(os.path.join(D,'crosscheck_L4.json'))); print('| s | log Z: brute force | TPS | guided cloning | k/r₀: brute force | TPS | guided cloning |'); print('|'+'---|'*7)
    for r in d['rows']: print('| %.3f | '%r['s']+' | '.join('%.3f(%.0f)'%(r[a][i],max(1,1e3*r[a][i+1])) if a in r and r[a] else '' for i in (0,2) for a in ('brute','tps','clone0.15'))+' |')
def runs(R,Ls):
    """e=0: population M, length of the runs in events per site (in brackets) and guide exponents alpha of the runs from which the table of s* is taken (* = exponent used, the one with the largest ln rho~; o = older runs: old proposals, guide without adapted part)"""
    print('| T | '+' | '.join('L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(len(Ls)+1))
    for T in Ts(R):
        if T is not None and T<.15: continue
        row=[]
        for L in Ls:
            g=groups(R,T,L,0); g=[q for q in g if q['aq']] if any(q['aq'] for q in g) else g
            if not g: row.append(''); continue
            b=best(R,T,L,0); M0=max(q['M'] for q in g); A={}; nu={M:b['nu'] if M==b['M'] else max(q['nu'] for q in g if q['M']==M) for M in {q['M'] for q in g}}
            for q in sorted(g,key=lambda q:-q['M']):                       # every exponent with its largest population
                if q['a'] not in {a for v in A.values() for a in v} and (q['M']==M0 or q['aq'] and q['M']>=1200): A.setdefault(q['M'],[]).append(q['a'])
            row.append('; '.join('%d (%g)%s: %s'%(M,nu[M],'' if g[0]['aq'] else ' o',', '.join('%.2f%s'%(a,'*' if (M,a)==(b['M'],b['a']) else '') for a in sorted(A[M]))) for M in sorted(A,reverse=True)))
        print('| %s | '%f(T)+' | '.join(row)+' |')
def gscan(R,Ls):
    """scalar model, e = 0, adapted guide: ln rho~ and T k/r0 against the guide exponent alpha (every exponent with its largest population); * = value used"""
    R=[r for r in R if r.get('aq') and r['e']==0]; print('| T | '+' | '.join('L = %d'%L for L in Ls)+' |'); print('|'+'---|'*(1+len(Ls)))
    for T in Ts(R):
        row=[]
        for L in Ls:
            b=best(R,T,L,0); g={}
            for q in groups(R,T,L,0):
                if q['a'] not in g or q['M']>g[q['a']]['M']: g[q['a']]=q
            row.append('; '.join('%.2f%s (%d): %.4f(%.0f), %.3g'%(a,'*' if (q['M'],a)==(b['M'],b['a']) else '',q['M'],q['l'],max(1,1e4*q['e']),q['kT']) for a,q in sorted(g.items())))
        if any(c.count(':')>1 for c in row): print('| %s | '%f(T)+' | '.join(row)+' |')
def tpop(R,Ls):
    """tensorial model, e = 0: every guide (a1, a2[, b2]) at every population, T >= 0.5 all sizes, lower T the largest size with two populations"""
    R=[r for r in R if r.get('imp')==2 and r['e']==0 and r['rc']==0]; print('| T | L | M | guide (α₁, α₂[, β]) m, T k/r₀ | D/2 | m+D/2 |'); print('|'+'---|'*6)
    for T in Ts(R):
        for L in Ls:
            g=groups(R,T,L,0); Ms=sorted({q['M'] for q in g})
            if len(Ms)<2: continue
            for M in Ms: b=point(R,T,L,M); print('| %s | %d | %d | %s | %.4f | %.4f(%.0f) |'%(f(T),L,M,'; '.join(lab(q)+' '+('%.4f(%.0f), %.3g'%(q['l'],max(1,1e4*q['e']),q['kT']) if q['l']>max(r['l'] for r in g)-.1 else 'lost') for q in sorted(g,key=lambda q:(q['b2']>0,-q['a'],-q['a2'])) if q['M']==M),b['c'],b['l'],max(1,1e4*b['e'])))
def tguide():
    """tensorial model: effect of the factors of the guide (L = 12, M = 1200, 90 events per site)"""
    G=[r for r in load('tensor_guide_test.json') if r['L']==12]; R=G+[r for r in load('tensor_E0_new.json') if r['L']==12 and r['M']==1200 and r['nu']==90]; N={(0,0):'cost X only',(1,1):'complete (cost, elastic energy, one-body part)'}
    print('| T | factors of the guide | (α₁, α₂): log ρ̃, T k(s*⁻)/r₀ |'); print('|---|---|---|')
    for T in sorted({r['T'] or 99 for r in G},reverse=True):
        for k in N:                                 # (the one-body part was fitted together with the factor Phi; without this factor the population runs away: those runs are in the data file, aq=1, a2=0)
            v=sorted(groups([r for r in R if (int(r['a2']>0),int(r['aq']>0))==k],None if T==99 else T,12,0),key=lambda q:(-q['a'],q['a2']))
            if v: print('| %s | %s | %s |'%('∞' if T==99 else '%g'%T,N[k],'; '.join(lab(q)+' %.4f(%.0f), %.3f'%(q['l'],1e4*q['e'],q['kT']) for q in v)))
def tguide32():
    """tensorial model, L = 32, guide X^{-alpha N} only: a comparison of populations does not show the error of an incomplete guide"""
    G=[r for r in load('tensor_guide_test.json') if r['L']==32]; print('| T | M | α: log ρ̃, T k(s*⁻)/r₀ |'); print('|---|---|---|')
    for T in sorted({r['T'] or 99 for r in G}):
        for M in sorted({r['M'] for r in G if (r['T'] or 99)==T}): print('| %s | %d | %s |'%('∞' if T==99 else '%g'%T,M,'; '.join('%.2f: %.4f(%.0f), %.3f'%(r['alpha'],r['lnrho'],max(1,1e4*er(r)),r['kT']) for r in sorted(G,key=lambda r:r['alpha']) if (r['T'] or 99)==T and r['M']==M)))
def tindep():
    """tensorial model, e = 0: the values of this work (point) against those of a separately written program (internal AI reviewer 15b, data/independent_tensor.json)"""
    R=load(*TE); print('| L | T | log ρ̃(0⁺): this work | separate program | T k(s*⁻)/r₀: this work | separate program | largest M: this work / separate program |'); print('|'+'---|'*7)
    for r in json.load(open(os.path.join(D,'independent_tensor.json')))['rows']: b=point(R,r['T'],r['L']); print('| %d | %s | %s | %s | %s | %s | %d / %d |'%(r['L'],f(r['T']),'%.4f(%.0f)'%(b['l'],1e4*b['e']),'%.4f(%.0f)'%(r['lnrho'],1e4*r['err']),'%.3f(%.0f)'%(b['kT'],1e3*b['kTe']),'%.3f(%.0f)'%(r['kT'],1e3*r['ekT']),b['M'],r['Mmax']))
def simple_runs():
    """tensorial model, e = 0, guide X^(-a1 N) Phi^(-a2 N/2) without one-body part: runs of our program (tensor_simple_guide.json), runs of the separately written program (independent_tensor_large.json) and the values of review 15b (independent_tensor.json).  m: ln rho~ with the second cumulant, e: error (statistical and second cumulant)"""
    o=[dict(T=r['T'],L=r['L'],a1=r['alpha'],a2=r['a2'],M=r['M'],u=r['lnrho'],m=r['lnrho']+cum(r),e=float(np.hypot(er(r),cum(r))),k=r['kT'],by='own') for r in load('tensor_simple_guide.json') if r['rc']==0]
    o+=[dict(T=r['T'],L=r['L'],a1=r['a1'],a2=r['a2'],M=r['M'],u=r['lnrho'],m=r['lnrho']+r['bias'],e=float(np.hypot(r['err'],r['bias'])),k=r['kT'],by='independent') for r in load('independent_tensor_large.json')]
    return o+[dict(T=r['T'],L=r['L'],a1=None,a2=None,M=r['Mmax'],u=r['lnrho'],m=r['lnrho'],e=r['err'],k=r['kT'],by='review') for r in json.load(open(os.path.join(D,'independent_tensor.json')))['rows']]
def simple_best(Q,T,L,nm=.055):
    """best value at (T,L): runs with N/M <= nm are averaged for every guide (weights 1/e^2, k: weights M); the guide with the largest mean ln rho~ WITHOUT the correction D/2 counts (a finite population lowers this value for every guide); the value with the correction is returned; error: statistical and half the difference to the next guide"""
    g={}
    for r in Q:
        if r['T']==T and r['L']==L and L*L/r['M']<=nm: g.setdefault((r['a1'],r['a2']),[]).append(r)
    o=[]
    for k,v in g.items(): w=np.array([1/r['e']**2 for r in v]); M=np.array([r['M'] for r in v],float); o.append((float((w*[r['u'] for r in v]).sum()/w.sum()),float((w*[r['m'] for r in v]).sum()/w.sum()),float(w.sum()**-.5),float((M*[r['k'] for r in v]).sum()/M.sum()),k,len(v)))
    o.sort(key=lambda q:-q[0])
    if not o: return None
    b=o[0]; d=(b[1]-o[1][1])/2 if len(o)>1 else 0; return dict(l=b[1],e=float(np.hypot(b[2],d)),k=b[3],guide=b[4],n=b[5],ng=len(o),all=o)
def revised(Q,T):
    """estimate for N -> infinity: mean of L = 12 and 16; error: largest deviation of L = 8, 12, 16 from it, at least the error of the mean and 0.001; k: mean of L = 12 and 16, error: half the range over L = 8, 12, 16, at least 3 %"""
    b={L:simple_best(Q,T,L) for L in (8,12,16)}; h=[b[L] for L in (12,16) if b[L]]; g=[q for q in b.values() if q]
    if len(h)<2: return None
    l=[q['l'] for q in h]; k=[q['k'] for q in h]; return dict(l=float(np.mean(l)),e=float(max(max(abs(q['l']-np.mean(l)) for q in g),np.hypot(h[0]['e'],h[1]['e'])/2,1e-3)),k=float(np.mean(k)),ke=float(max(np.ptp([q['k'] for q in g])/2,.03*np.mean(k))),n=len(g))
def tcheck():
    """simple guide: check runs that do not enter the values of section 6.3 (tensor_simple_guide_check.json), against the runs used there: T <= 0.3: complete guide with the same M; T >= 0.5: simple guide"""
    R=sorted(load('tensor_simple_guide_check.json'),key=lambda r:(r['T'] or 99,r['L'],r['M'],r['alpha'])); E=load(*TE); S=load('tensor_simple_guide.json'); g=lambda r:'(%.2f, %.2f), %d: %.4f(%.0f), %.3f'%(r['alpha'],r['a2'],r['M'],r['lnrho']+cum(r),max(1,1e4*float(np.hypot(er(r),cum(r)))),r['kT'])
    print('| T | L | check, simple guide (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀ | runs used in §6.3 |'); print('|---|---|---|---|')
    for r in R: print('| %s | %d | %s | %s |'%(f(r['T']),r['L'],g(r),'; '.join(g(q) for q in (E if r['T'] is not None and r['T']<.5 else S) if (q['T'],q['L'])==(r['T'],r['L']) and q['e']==0 and (q['M']==r['M'] or q in S))))
def tsimple(which):
    Q=simple_runs(); LS=(6,8,12,16,24); R=load(*TE); fl=lambda x,e:'%.4f(%.0f)'%(x,max(1,1e4*e))
    if which=='runs':
        print('| T | L | (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀; our program | the same, separately written program |'); print('|---|---|---|---|')
        for T in Ts(Q):
            for L in LS:
                c=[]
                for by in ('own','independent'): c.append('; '.join('(%.2f, %.2f), %d: %s, %.3f'%(r['a1'],r['a2'],r['M'],fl(r['m'],r['e']),r['k']) for r in sorted(Q,key=lambda r:(r['a1'] or 0,r['M'])) if r['T']==T and r['L']==L and r['by']==by))
                if c[0] or c[1]: print('| %s | %d | %s | %s |'%(f(T),L,c[0],c[1]))
        return
    print('| T | '+' | '.join('L = %d'%L for L in LS[:4])+' | N → ∞: s* | T k(s*⁻)/r₀ | complete guide (tables above): s* | T k(s*⁻)/r₀, two largest sizes |'); print('|'+'---|'*9); import extrapolate as ex; ex.R=R; E={r['T']:r for r in ex.rows()} if hasattr(ex,'rows') else {}
    for T in (.5,1.0,2.0,None):
        v=revised(Q,T)
        if not v: continue
        s=np.log(T) if T else 0; c=[simple_best(Q,T,L) for L in LS[:4]]; p=[point(R,T,L) for L in (8,12,16,24)]; p=[q for q in p if q]
        print('| %s | %s | **%s%s** | **%.2f(%.0f)** | %s%s | %.2f |'%(f(T),' | '.join('%s, %.3f'%(fl(s+q['l'],q['e']),q['k']) if q else '' for q in c),'' if T else 'log T+',fl(s+v['l'],v['e']),v['k'],max(1,1e2*v['ke']),'' if T else 'log T+',fl(s+E[T]['l'],E[T]['e']) if T in E else '',np.mean([q['kT'] for q in p[-2:]])))
def tdrift():
    """tensorial model: guided dynamics without selection (guide_drift.py)"""
    R=load('guide_drift.json'); print('| L | M | (α₁, α₂, β) | mean log-weight per event | Φ/N at the start and at the end |'); print('|---|---|---|---|---|')
    for r in R: print('| %d | %d | (%.2f, %.2f, %g) | %s | %.2f, %.2f |'%(r['L'],r['M'],r['a1'],r['a2'],r['b2'],', '.join('%.2f'%x for x in r['lw']),r['phi'][0],r['phi'][-1]))
def tstart(R):
    """tensorial model, e = 0: runs from scaled unbiased states against runs from Gaussian stresses in which every mode has its stationary relative amplitude (key eq), same guide and population"""
    print('| T | L | M | guide (α₁, α₂) | unbiased state, rescaled (runs): log ρ̃, T k/r₀ | all modes with stationary amplitude (runs): log ρ̃, T k/r₀ |'); print('|'+'---|'*6)
    R=[r for r in R if r.get('imp')==2 and r['e']==0]; K=sorted({(-(r['T'] or 1e9),r['L'],r['M'],-r['alpha'],r['a2']) for r in R if r.get('eq')})
    for t,L,M,a,a2 in K:
        c=[]
        for q in (0,1): v=[r for r in R if (r['T'] or 1e9)==-t and (r['L'],r['M'],r['alpha'],r['a2'],r.get('eq',0))==(L,M,-a,a2,q)]; l=[r['lnrho'] for r in v]; e=max(np.sqrt(sum(er(r)**2 for r in v))/len(v),np.std(l,ddof=1)/len(l)**.5 if len(l)>2 else 0) if v else 0; c.append('%.4f(%.0f), %.3f (%d)'%(np.mean(l),1e4*e,np.mean([r['kT'] for r in v]),len(v)) if v else '—')
        print('| %s | %d | %d | (%.2f, %.2f) | %s |'%('∞' if t<-1e8 else '%g'%-t,L,M,-a,a2,' | '.join(c)))
def kexp(R,Ls):
    """fit T k(s*-)/r0 = A N^-x over the sizes L >= 8 with improved runs (unweighted in log k; error from the residuals); last column: k(largest L)/k(smallest L)"""
    print('| T | sizes | x | last/first |'); print('|---|---|---|---|')
    for T in Ts(R):
        v=[(L,b['kT']) for L in Ls for b in [point(R,T,L) if sys.argv[1]=='tkexp' else best([r for r in R if r.get('aq')],T,L,0)] if b]
        if T is not None and T<.15 or len(v)<4: continue
        x=np.log([q[0]**2 for q in v]); y=np.log([q[1] for q in v]); c,C=np.polyfit(x,y,1,cov=True); print('| %s | %d–%d (%d) | %.3f(%.0f) | %.2f |'%(f(T),v[0][0],v[-1][0],len(v),-c[0],1e3*C[0,0]**.5,v[-1][1]/v[0][1]))
if __name__=='__main__':
    w=sys.argv[1]
    if w=='tstart': tstart(load(*TE))
    if w=='tdrift': tdrift()
    if w=='tindep': tindep()
    if w=='tsimple': tsimple('best')
    if w=='tsimpleruns': tsimple('runs')
    if w=='tguide32': tguide32()
    if w in ('kexp','tkexp'): kexp(load(*(SC if w=='kexp' else TE)),(8,12,16,20,24,32,48,64))
    if w=='runs': runs(load(*SC),(6,8,12,16,20,24,32,48,64))
    if w=='gscan': gscan(load(*SC),(32,48))
    if w=='cc': cc()
    if w=='variants': variants()
    if w=='k0low': k0low()
    if w=='lowT': lowT()
    if w=='compact': compact(load(*SC),16,(0.2,0.3,0.5,1.0,2.0,None))
    if w=='tcheck': tcheck()
    if w=='tcompact': compact(tb(),12,(0.2,0.3,0.5,1.0,2.0,None))
    if w=='chi': chi(load(*SC),(8,12,16),(0.2,0.3,0.5,1.0,2.0,None))
    if w=='tchi': chi(tb(),(12,),(0.2,0.3,0.5,1.0,2.0,None),Tn=True)
    if w=='pop': pop(load(*SC),(6,8,12,16,20,24,32,48,64))
    if w=='popq': popq(load(*SC),(8,12,16,24,32,48,64))
    if w=='tpop': tpop(load(*TE),(8,12,16,24,32))
    if w=='tguide': tguide()
    if w=='sstar': sstar(load(*SC),(6,8,12,16,20,24,32,48,64))
    if w=='kstar': kstar(load(*SC),(6,8,12,16,20,24,32,48,64))
    if w=='tkstar': kstar(load(*TE),(6,8,12,16,24,32))
    if w=='ratios': ratios(load(*SC),'scalar',(8,12,16,20,24,32,48,64))
    if w=='tratios': ratios(load(*TE),'tensor',(8,12,16,24,32))
    if w=='branch': branch(load(*SC),(8,12,16),(0.2,0.3,0.5,1.0,2.0,None))
    if w=='tsstar': sstar(load(*TE),(6,8,12,16,24,32))
    if w=='tbranch': branch(tb(),(12,16),(0.2,0.3,0.5,1.0,2.0,None))
