"""Verdict of a complete run: reads the output directory of run_all.sh, prints the decisive numbers of Section 15 and 'ALL VERIFIED' (exit status 0), or the list of failures (exit status 1).
usage: summary.py outdir"""
import sys,json,os,math
if not __debug__: raise SystemExit("do not run with python -O or PYTHONOPTIMIZE: the inequalities are enforced by assert")
O=sys.argv[1]; bad=[]
def J(n):
    try: return json.load(open(os.path.join(O,n+'.json')))
    except Exception as ex: bad.append('%s.json: %s'%(n,ex)); return {}
def need(c,txt):
    print('  %-9s %s'%('ok' if c is True else 'FAILED',txt))
    if c is not True: bad.append(txt)
pw,li,fi,gp,gk,cl,vo,su,rs=[J(n) for n in ('pointwise','linear','final','gk_pointwise','gauge_killing','closeness','volume','supnorms','residual')]
try:
    t=open(os.path.join(O,'identities.log')).read().split('\n'); t=[l for l in t if l.strip()]
    need(len(t)==3 and all(l.endswith(': True') for l in t),'algebraic identities (3 tests, exact arithmetic)')
    z,s_,P,h=[su[k] for k in ('z','s','P','sigh')]; S=fi['S']
    need(0<z[0]<=z[1]<1 and 0<s_[0]<=s_[1] and 0<P[0]<=P[1] and 0<h[0]<=h[1],'(15.4): z in [%.5f, %.5f], s in [%.4f, %.3f], eigenvalues of sY in [%.5f, %.5f], s(det Y)^(1/2) in [%.5f, %.5f]'%(*z,*s_,*P,*h))
    need(0<=S<=1e-3 and z[1]*(1+S)<1,'sup |h| and 4 sup |f| <= %.3e; max z < 1 also for the solution'%S)
    need(pw['verified'] is True,'pointwise inequality (15.13) on S^3: t=%g r=%g mphi=%g lam2=%g'%(pw['t'],pw['r'],pw['mphi'],pw['lam2']))
    need(0<li['sigma']<1,'sigma = %.6f (Lemma 15.4)'%li['sigma'])
    need(fi['lam2eps2']<1 and fi['alpha']>0,'(lam1^2+nu) x0^2 = %.4f < 1, 1/x0 = %.3f'%(fi['lam2eps2'],fi['eps_inv']))
    need(len(rs['L2_s2'])==4 and all(0<x<y for x,y in zip(rs['L2_s2'],fi['residual'])),'residual: %.4e, %.4e, %.4e, %.4e'%tuple(fi['residual']))
    need(fi['need2']<=fi['P2'] and fi['need1']<=fi['P1'] and fi['ok'] is True,'fixed point argument: %.4e <= %.4e and %.4e <= %.4e'%(fi['need2'],fi['P2'],fi['need1'],fi['P1']))
    need(gp['verified'] is True,'pointwise inequality of Lemma 15.9: t=%g lam2=%g'%(gp['tB'],gp['lB']))
    for s in ('sector0','sector1'): need(gk[s]['q']<1 and gk['tB']==gp['tB'] and gk['lB']==gp['lB'],'injectivity of the form b, %s: %.4f < 1 for kappa = %g'%(s,gk[s]['q'],gk['kappa']))
    need(cl['kappa1']+cl['kappa2']<=gk['kappa'] and cl['kappa']==gk['kappa'] and cl['ok'] is True,'kappa_1+kappa_2 = %.3e <= %.3e'%(cl['kappa1']+cl['kappa2'],gk['kappa']))
    f=math.exp(.75*S)*((1+S)/(1-S))**1.5*(1+1e-12); need(9.90<=vo['lo']/f and vo['hi']*f<=9.93,'volume/(2 pi^2): approximate solution in [%.6f, %.6f], solution in [%.6f, %.6f], contained in [9.90, 9.93]'%(vo['lo'],vo['hi'],vo['lo']/f,vo['hi']*f))
except Exception as ex: bad.append('%s: %s'%(type(ex).__name__,ex))
if bad: print('NOT VERIFIED:',*bad,sep='\n  '); sys.exit(1)
print('ALL VERIFIED')
