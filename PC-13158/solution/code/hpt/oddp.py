"""Off-diagonal parts (|n> -> |-n>) of the O,O,O,O and O,O,V,V integrals for the levels p (n=1) and t (n=2); the Z2-odd partners of these levels have E = E(even) - 2 E(off).
 usage: oddp.py x lev OOOO|OOVV off|dir   (same parameters as oooo_grid.py, oovv.py);  oddp.py grid nproc -> data/hpt/kjs/ODD.jsonl"""
import sys,os,json,time,inspect,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import kjs,numpy as np
D=os.path.join(os.environ.get('ATDATA',os.path.dirname(os.path.abspath(__file__))+'/../../data'),'hpt/kjs/ODD.jsonl')
def coef(part):
    s=inspect.getsource(kjs.coef); a="if s==0 or (lev in ('p','t') and s==-2*n0):"; assert a in s
    ns=kjs.__dict__; exec(s.replace(a,"if s==-2*n0:" if part=='off' else "if s==0:").replace('def coef(','def coef_part('),ns); return ns['coef_part']
def one(x,lev,ops,part):
    t0=time.time(); f=coef(part)
    if ops=='OOOO' and lev=='p':      # quadrature of kjs2.py (as for the table of the even level): with the one of kjs.py these integrals take more than 40 minutes each
        import kjs2; kjs2.Q.update(TH=.4,K=30,NG=9); v,pol,_=f(x,lev,ops,(1.,1.,1.)); E={g:v[g].real for g in v}; po={g:[float('%.1e'%t) for t in pol[g][-3:]] for g in pol}; dE=None
    elif ops=='OOOO':
        kjs.PAR.update(nc=40,ns=10,nr=16,h=.24,h1=.17); v,pol,_=f(x,lev,ops,dirs=(1.,1.,1.)); E={g:v[g].real for g in v}; po={g:[float('%.1e'%t) for t in pol[g][-3:]] for g in pol}; dE=None
    else:
        kjs.VAUX=[1.,-1.,.7,-.7]; r=[]
        if lev=='t': kjs.VPAIR=[[0,0,1.,.6],[0,0,-1.,-.6],[1.,-1.,0,0],[.6,-.6,0,0]]
        for s in (1,-1): kjs.EPSX=s*1e-3; v,pol,_=f(x,lev,'OOVV',dirs=(1.,1.,.6,0.)); r.append((v,pol))
        E={g:(r[0][0][g].real+r[1][0][g].real)/2 for g in ('row','diag')}; dE={g:float('%.1e'%((r[0][0][g].real-r[1][0][g].real)/2)) for g in ('row','diag')}; po={g:[float('%.1e'%((a+b)/2)) for a,b in zip(r[0][1][g][-3:],r[1][1][g][-3:])] for g in ('row','diag')}
    return dict(x=x,lev=lev,ops=ops,part=part,E={g:round(E[g],9) for g in E},dE=dE,poles=po,sec=round(time.time()-t0,1))
if __name__=='__main__':
    if sys.argv[1]!='grid': print(json.dumps(one(float(sys.argv[1]),*sys.argv[2:5])),flush=True); sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    done={(r['x'],r['lev'],r['ops'],r['part']) for r in map(json.loads,open(D))} if os.path.exists(D) else set()
    X4=[.13,.145,.16,.12,.19,.22,.175,.205,.235,.137,.1525]; XR=[.15,.13,.14,.16,.12,.115,.145,.135,.165,.155,.17,.18,.19]; J=[(.145,'t','OOOO','dir'),(.145,'t','OOOO','off')]+[(x,'t','OOOO','off') for x in X4]+[(x,'p','OOOO','off') for x in X4 if x!=.145]+[(x,'p','OOVV','off') for x in XR]+[(.16,'p','OOOO','dir'),(.15,'p','OOVV','dir')]; J=[j for i,j in enumerate(J) if j not in done and j not in J[:i]]
    def run(a):
        r=subprocess.run(['nice','-n','5',sys.executable,os.path.abspath(__file__),*map(str,a)],capture_output=True,text=True)
        if r.returncode: print(a,'failed',r.stderr[-300:],flush=True); return
        open(D,'a').write(r.stdout); print(r.stdout[:-1],flush=True)
    with ThreadPoolExecutor(int(sys.argv[2])) as p: list(p.map(run,J))
