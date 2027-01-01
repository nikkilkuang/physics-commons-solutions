#!/usr/bin/env python3
"""Part N (NUMERICAL, no proof): scan of the zero-dipole horizons of small and medium size in numN_start.json (all names except the large horizons L...), both signs of the amplitude.

  numN_scan.py run PROCS OUT [NAME ...]     series (numN_flow.py, resolution 'res' of the start file) and summation (numN_eval.py scan) for every horizon, one line per horizon in OUT (about 40 minutes with 13 processes)
  numN_scan.py table OUT                    summary of the lines in OUT"""
import os,sys,re,json,subprocess,tempfile,collections
import numpy as np
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ST=json.load(open(os.path.join(HERE,'numN_start.json')))
def one(n):
    env=dict(os.environ,NPROC='1',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
    with tempfile.TemporaryDirectory(dir=os.getcwd()) as d:
        f=os.path.join(d,n+'.pkl'); a=subprocess.run([sys.executable,os.path.join(HERE,'numN_flow.py'),n,*map(str,ST[n]['res']),f],env=env,capture_output=True,text=True)
        if a.returncode: return '%s: FAILED %s'%(n,a.stderr[-200:])
        return subprocess.run([sys.executable,os.path.join(HERE,'numN_eval.py'),'scan',f],env=env,capture_output=True,text=True).stdout.strip()
def meridian(n):
    """length of the meridian times |Lambda|^(1/2), from the start values (Legendre coefficients of even functions of xi)"""
    s=ST[n]; t=(np.arange(4000)+0.5)/4000*np.pi/2; xi=np.sin(t); c=s['c']; ev=lambda k: np.polynomial.legendre.legval(xi,np.ravel(np.column_stack([s[k],np.zeros(len(s[k]))]))); d=2*sum(c[j]*np.sin(j*(np.pi/2-t)/2)**2 for j in range(len(c)))
    return 2*np.sum(np.sqrt(s['l']*np.exp(ev('U'))/(ev('q')*d*(2-d)))*np.polynomial.chebyshev.chebval(xi,np.polynomial.chebyshev.chebder(c))*np.cos(t))*np.pi/8000
def table(fn):
    R=[]; P=re.compile(r'r=(\S+): top degrees (\S+), r_c (\S+), z/z0 (\S+) \(x=(\S+)\) to (\S+), s min (\S+), error (\S+), stop: (\S+)')
    for s in open(fn):
        m=re.match(r'(\S+): lambda=(\S+) l=(\S+) chi0=(\S+)',s)
        if not m: print('not evaluated:',s[:120]); continue
        for sg,t in re.findall(r'\| ([+-]): (.*?)(?= \| [+-]: |$)',s.strip()): q=P.match(t); R.append((m[1],float(m[2]),float(m[3]),float(m[4]),sg)+tuple(float(v) for v in q.groups()[:8])+(q[9],))
    print('%d horizons, number for every lambda: %s; |Lambda|Gamma(0) between %.4f and %.4f, 2 chi0 between %.1f and %.1f'%(len({r[0] for r in R}),dict(sorted(collections.Counter(r[1] for r in R if r[4]=='+').items())),min(r[2] for r in R),max(r[2] for r in R),2*min(r[3] for r in R),2*max(r[3] for r in R)))
    L=collections.defaultdict(list); [L[r[1]].append(meridian(r[0])) for r in R if r[4]=='+']; print('meridian*|Lambda|^(1/2) for every lambda: '+', '.join('%g: %.2f-%.2f'%(k,min(v),max(v)) for k,v in sorted(L.items())))
    for sg in '+-':
        S=[r for r in R if r[4]==sg]; print('amplitude %s: reasons for the end of the summation %s; at the last radius:'%(sg,dict(collections.Counter(r[13] for r in S)))); print('   smallest maximum over the latitude of z/z(0): ',', '.join('%.3f (%s, %s)'%(r[10],r[0],'min s %.3g'%r[11] if r[11]>-1e50 else 'D^2<=0 somewhere') for r in sorted(S,key=lambda r:r[10])[:6])); print('   smallest minimum over the latitude of z/z(0): ',', '.join('%.3f (%s)'%(r[8],r[0]) for r in sorted(S,key=lambda r:r[8])[:6]))
    print('D^2<=0 somewhere at the last radius (s is then printed as -10^146 or similar): '+'; '.join('amplitude %s: %s'%(sg,' '.join(r[0] for r in R if r[4]==sg and r[11]<-1e50)) for sg in '+-'))
    print('s negative before the end (amplitude +): %s of %s'%(dict(sorted(collections.Counter(r[1] for r in R if r[4]=='+' and r[11]<0).items())),sum(r[4]=='+' for r in R)))
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)==2 and a[0]=='table': table(a[1])
    elif len(a)>=3 and a[0]=='run':
        names=a[3:] or sorted((n for n in ST if not n.startswith('L')),key=lambda n:-ST[n]['res'][0])
        with ThreadPoolExecutor(int(a[1])) as ex, open(a[2],'w') as f:
            for s in ex.map(one,names): f.write(s+'\n'); f.flush()
        table(a[2])
    else: sys.exit(__doc__)
