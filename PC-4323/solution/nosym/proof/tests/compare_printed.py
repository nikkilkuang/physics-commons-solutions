"""Compares the numbers printed in Section 15.9 of solution.md with the output files of a run of run_all.sh, each in the direction in which it is used.
(1) printed.json (certified numbers of the run, rounded in the safe direction; the input of chain.py) against the JSON files;
(2) the numbers that chain.py computes from printed.json (these are the other printed numbers) against the values of final.py, gauge_killing.py and closeness.py;
(3) if the file solution.md is given: every number of printed.json and of (2) that Section 15.9 prints is looked up there.
usage: compare_printed.py outdir [solution.md]     (exit status 0 if there is no violation)"""
import sys,json,os,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import chain as CH
O=sys.argv[1]; J=lambda n: json.load(open(os.path.join(O,n+'.json'))); su,li,fi,re_,gk,cl,vo,pw,gp=[J(n) for n in ('supnorms','linear','final','residual','gauge_killing','closeness','volume','pointwise','gk_pointwise')]
p=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'printed.json'))); n=bad=0; least=1e9
def ub(name,a,c):
    """printed upper bound a of the certified number c"""
    global n,bad,least; n+=1; ok=a>=c; bad+=not ok
    if c: least=min(least,abs(a/c-1))
    if not ok: print('VIOLATED: %s: printed %.8g < certified %.10g'%(name,a,c))
def lb(name,a,c):
    global n,bad,least; n+=1; ok=a<=c; bad+=not ok; least=min(least,abs(a/c-1))
    if not ok: print('VIOLATED: %s: printed %.8g > certified %.10g'%(name,a,c))
# (1)
for k,(a,i) in dict(z=('z',0),s=('s',0),P=('P',0),h=('sigh',0)).items(): lb(k+'min',p[k+'min'],su[a][0]); ub(k+'max',p[k+'max'],su[a][1])
lb('s2zmin',p['s2zmin'],su['s2z'][0])
for k,a in dict(N='N',kap='kap',si='si',p='p',cd='cd',b2='b',al='ci',gam='gam',g='G',H='H',v1='v1',dv='dv',Z='Z').items(): ub(k,p[k],su[a])
ub('del',p['del'],su['del']); ub('zeta',p['zeta'],su['s2z'][1]); ub('sz3',p['sz3'],su['sz3'][1]); ub('V2',p['V2'],fi['V2']); ub('T2',p['T2'],fi['T2']); ub('A2',p['A2'],fi['A2']); ub('C21',p['C21'],160*su['ci'])
ub('rho (with Ric-S)',p['rho_'],-su['ricmin']+2*fi['supRic']); ub('K (with Ric-S)',p['K_'],su['K']+2*fi['supRic']); ub('supRic',p['supRic'],fi['supRic'])
for i in range(3):
    for j in range(4): ub('eps[%d][%d]'%(i,j),p['eps'][i][j],li['E'][i][j])
ub('sigma',p['sigma'],li['sigma']); ub('Delta',p['Delta'],li['Delta'])
for a,k in (('kEw','Ew'),('kw','w'),('kb','b')): ub(a,p[a],li['kt'][k])
for c,f in enumerate(('f2','f1')):
    for j,a in enumerate(('Ew','w','Eb','b')): ub('K %s<-%s'%(a,f),p['K'][c][j],li['K'][a+'<-'+f])
    for r,a in enumerate(('rows2','rows1')): ub('d %s<-%s'%(a,f),p['d'][r][c],li['d'][a+'<-'+f])
for i in range(4): ub('residual %d'%(i+1),p['residual'][i],fi['residual'][i])
ub('c_e',p['ce'],gk['ce'])
for a,b in (('minus','sector0'),('plus','sector1')): ub('sigma_B '+a,p[a]['sigma'],gk[b]['sigma']); ub('k_B '+a,p[a]['k'],gk[b]['k1'])
lb('volume, lower end',p['vol'][0],vo['lo']); ub('volume, upper end',p['vol'][1],vo['hi'])
par=[pw['t']==4.5,pw['r']==1.13,pw['mphi']==.6,pw['eta']==.02,pw['lam2']==494,li['nu']==20,(li['M1'],li['M'],li['DX'])==(36,34,52),gp['tB']==gk['tB']==4.5,gp['lB']==gk['lB']==75,(gk['M1'],gk['M'],gk['DX'])==(24,22,52),gk['nu']==20,gk['kappa']==.01]
if not all(par): bad+=1; print('VIOLATED: parameters',par)
# (2)
o=CH.chain(p); bad+=not o['ok']
ub('x0',1/o['x0inv'],1/fi['eps_inv']); ub('(lam1^2+nu)x0^2',o['lx2'],fi['lam2eps2'])
for a,b in dict(eta2='eta2',eta1='eta1',W='W',B='B',EW='EW',EB='EB',J='J',Jb='Jb',R='R',S='S',N2='N2',G4='G4',a4='a4',need2='need2',need1='need1',P2='P2',P1='P1').items(): ub(a,o[a],fi[b])
for a,b in (('minus','sector0'),('plus','sector1')): ub('x_B '+a,1/o['xBinv_'+a],gk[b]['x0']); ub('bracket '+a,o['br_'+a],gk[b]['q'])
ub('kappa1',o['kappa1'],cl['kappa1']); ub('kappa2',o['kappa2'],cl['kappa2'])
print('%d printed numbers compared, violations: %d (smallest relative reserve %.1e); chain of inequalities from the printed numbers: %s'%(n,bad,least,'ok' if o['ok'] else 'FAILED'))
# (3)
if len(sys.argv)>2:
    t=open(sys.argv[2]).read(); t=t[t.index('### 15.9'):t.index('### 15.10')]; q=open(sys.argv[2]).read(); i=q.index('    (15.4)'); t+=q[i:q.index('\n',i)]; T=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
    import re; seen=set()
    for m in re.finditer(r'(?<![\d.])(\d+(?:\.\d+)?)(?:·10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+))?',t): seen.add('%.5e'%(float(m.group(1))*10.**int(m.group(2).translate(T)) if m.group(2) else float(m.group(1))))
    flat=lambda k,v: [y for i,x in enumerate(v) for y in flat('%s[%d]'%(k,i),x)] if isinstance(v,list) else [y for a,x in v.items() for y in flat(k+'.'+a,x)] if isinstance(v,dict) else [(k,v)]
    L=flat('printed',p)+flat('chain',[{k:o[k] for k in ('eta2','eta1','x0inv','lx2','D','W','B','EW','EB','J','Jb','R','S','N2','G4','a4','q1','q2','q3','q4','need2','need1','xBinv_minus','br_minus','xBinv_plus','br_plus','kappa1','kappa2','ksum','vol')}])
    miss=[(k,v) for k,v in L if '%.5e'%v not in seen and v!=0]; print('%d numbers looked up in Section 15.9 and (15.4), not found: %s'%(len(L),miss or 'none')); bad+=len(miss)
print('NO VIOLATION' if not bad else 'FAILED'); sys.exit(1 if bad else 0)
