"""Theorem 8 (Section 15): short check of the stored run in nosym/proof/out/ (the complete run, nosym/proof/run_all.sh, takes 1.5 to 2 hours and 30 GB).
 1. the programs and data in nosym/proof/ are those of the stored run (md5);
 2. the steps that need only data.npz or the stored JSON files are repeated (check_identities, final, closeness, volume) and give the stored results;
 3. summary.py: all inequalities on which the theorem rests hold for the stored results;
 4. tests/chain.py and tests/compare_printed.py: the chain of inequalities evaluated from the printed numbers of Section 15.9, and every printed number against the run;
 5. the constants x_B and the brackets of Lemma 15.9 are computed again from sigma_B, k_B, c_e (own code, bisection);
 6. negative controls: with one changed number in a copy of the results summary.py (or the test of point 5) must fail.
usage: check17_theorem8_run.py      (about 2 minutes; last line ALL OK, exit status 0)"""
import sys,os,json,hashlib,subprocess,tempfile,shutil,math
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'nosym','proof'); O=os.path.join(D,'out'); ok=[]
env={k:v for k,v in os.environ.items() if k!='PYTHONOPTIMIZE'}
def test(c,txt): ok.append(c is True); print('%-6s %s'%('ok' if c is True else 'FAILED',txt),flush=True)
def run(*a): r=subprocess.run([sys.executable,*a],cwd=D,env=env,capture_output=True,text=True); return r.returncode,r.stdout
def same(a,b,tol):
    if isinstance(a,dict): return isinstance(b,dict) and a.keys()==b.keys() and all(same(a[k],b[k],tol) for k in a)
    if isinstance(a,list): return isinstance(b,list) and len(a)==len(b) and all(same(x,y,tol) for x,y in zip(a,b))
    if isinstance(a,float) and isinstance(b,float): return math.isfinite(a) and math.isfinite(b) and abs(a-b)<=tol*max(abs(a),abs(b))
    return a==b
def lemma159(g):
    """for both sectors: x_B = smallest x with max_{0<=a<=1} [a(sigma x+d)+(1-a^2)/La] <= x^2, d=(kappa+c_e+rounding) k_B, La=(M+1)(M+3)+nu, and the bracket (lamB^2+nu) x_B^2 + tB kappa < 1; compared with the stored numbers"""
    good=True
    for n in ('sector0','sector1'):
        s=g[n]; La=(g['M']+1)*(g['M']+3)+g['nu']; d=(g['kappa']+g['ce']+s['rho'])*s['k1']
        def top(x):
            t=s['sigma']*x+d; a=min(1.,La*t/2); return a*t+(1-a*a)/La
        lo,hi=0.,1.
        for i in range(80):
            m=.5*(lo+hi); lo,hi=(lo,m) if top(m)<=m*m else (m,hi)
        q=(g['lB']+g['nu'])*hi*hi+g['tB']*g['kappa']; good=good and abs(hi-s['x0'])<1e-7*hi and abs(q-s['q'])<1e-7*q and s['x0']>=hi and q<1 and s['q']<1
    return good
L=[l.split() for l in open(os.path.join(O,'programs.md5')) if l.strip()]
test(len(L)>=19 and all(hashlib.md5(open(os.path.join(D,n),'rb').read()).hexdigest()==m for m,n in L),'%d programs and data files identical with those of the stored run'%len(L))
T=tempfile.mkdtemp()
try:
    j=lambda n: os.path.join(O,n+'.json'); J=lambda f: json.load(open(f))
    s,o=run('check_identities.py'); test(s==0 and o==open(os.path.join(O,'identities.log')).read() and o.count(': True')==3,'algebraic identities, exact arithmetic')
    s,o=run('final.py',j('linear'),j('supnorms'),j('residual'),j('pointwise'),'2',T+'/final.json'); test(s==0 and same(J(T+'/final.json'),J(j('final')),1e-12),'final.py: fixed point argument, result as stored')
    s,o=run('closeness.py',j('supnorms'),T+'/final.json',j('gauge_killing'),T+'/closeness.json'); test(s==0 and same(J(T+'/closeness.json'),J(j('closeness')),1e-12),'closeness.py: kappa_1+kappa_2, result as stored')
    s,o=run('volume.py','data.npz',T+'/volume.json'); test(s==0 and same(J(T+'/volume.json'),J(j('volume')),1e-8),'volume.py: volume, result as stored')
    g=J(j('gauge_killing')); test(lemma159(g),'Lemma 15.9: x_B and the bracket computed again from sigma_B, k_B, c_e, both sectors, as stored')
    s,o=run('summary.py',O); print(o,end=''); test(s==0 and o.strip().endswith('\nALL VERIFIED'),'summary.py')
    s,o=run(os.path.join('tests','chain.py'),os.path.join('tests','printed.json')); test(s==0 and 'ALL INEQUALITIES HOLD' in o,'chain of inequalities from the printed numbers')
    s,o=run(os.path.join('tests','compare_printed.py'),O,os.path.join(H,'solution.md')); print(o,end=''); test(s==0 and o.strip().endswith('NO VIOLATION'),'printed numbers')
    C=T+'/copy'; os.mkdir(C)
    for f in os.listdir(O):
        if f.endswith('.json') or f=='identities.log': shutil.copy(os.path.join(O,f),C)
    for f,k,i,v in (('supnorms','z',1,1.01),('final','need2',None,1.0),('volume','lo',None,8.0)):
        x=J(j(f)); y=json.loads(json.dumps(x))
        if i is None: y[k]=v
        else: y[k][i]=v
        json.dump(y,open(os.path.join(C,f+'.json'),'w')); s,o=run('summary.py',C); test(s!=0 and 'ALL VERIFIED' not in o,'negative control: %s changed in %s.json is detected'%(k,f)); json.dump(x,open(os.path.join(C,f+'.json'),'w'))
    s,o=run('summary.py',C); test(s==0,'and the unchanged copy passes')
    test(not any(lemma159({**g,n:{**g[n],k:g[n][k]*f}}) for n in ('sector0','sector1') for k in ('sigma','k1') for f in (.99,1.01)),'negative control: sigma_B or k_B changed by 1 per cent is detected')
finally: shutil.rmtree(T)
print('ALL OK' if all(ok) and len(ok)==14 else 'FAILED'); sys.exit(0 if all(ok) and len(ok)==14 else 1)
