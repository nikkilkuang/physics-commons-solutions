"""Complete analysis from the stored spectra with one pool of processes: reference fits, all variations (record7.py), all checks (checks7.py), end point, tables.   usage: run_all.py nproc [xi,xi,...]     (about 15 CPU hours; with a list of fugacities: fits and checks only)
 Every task (one variation or one check at one fugacity) runs in a fresh process.  Results: data/record7/xi_*.json, check_*.json, check_*.txt, record7.txt, endpoint.*, ends.*, table7.txt"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import json,time,subprocess
from multiprocessing import Pool
from atdata import DATA,XIALL
ARGXI=tuple(float(x) for x in sys.argv[2].split(',')) if len(sys.argv)>2 else XIALL
if __name__=='__main__' and min(ARGXI)<=.1:      # separation of the energy level from the marginal-operator level, needed by the fits; before at7 is imported, which reads the result
    os.makedirs(os.path.join(DATA,'record7'),exist_ok=True); subprocess.run([sys.executable,os.path.join(HERE,'twolevel7.py')],capture_output=True,text=True,check=True); print(time.strftime('%H:%M:%S',time.gmtime()),'two-level analysis done',flush=True)
import record7 as rec
import at7
OUT=os.path.join(DATA,'record7')
# checks and rough duration (s) at one fugacity, for the order of the tasks; 'cross' needs check_minfree.json
COST=dict(minfree=900,wrongmin=350,light=130,minima=155,wrong=120,e3scan=115,e5scan=60,minimal=80,evidence=45,ghost=40,inject=370,split=40,natural=5,slopes=3,raw=3,pairs=3); XI=XI0=XIALL
def check(a):
    n,x=a; t=time.time(); import checks7; r=getattr(checks7,n)(x); return n,x,r,time.time()-t
def var(a): return rec.job(a)
def merge(n,c):
    """results of one check in the order of XI0; with a list of fugacities on the command line only these are replaced in the stored file"""
    f=f'{OUT}/check_{n}.json'; old={r['xi']:r for r in json.load(open(f))} if (os.path.exists(f) and len(c)<len(XI0)) else {}; old.update({x:c[x] for x in c}); return [old[x] for x in XI0 if x in old]
def listing():
    """record7.txt: one line per stored fit, all fugacities"""
    with open(f'{OUT}/record7.txt','w') as f:
        for x in XI0:
            if not os.path.exists(f'{OUT}/xi_{x:g}.json'): continue
            o=json.load(open(f'{OUT}/xi_{x:g}.json'))
            for n in rec.VAR:
                if o.get(n): r=o[n]; print(f"xi={x:<4} {n:14s} rt={r['rt'][0]:.5f}({r['rt'][1]*1e5:.0f}) xs={.125+r['d']['s'][0]:.6f}({r['d']['s'][1]*1e6:.0f}) c={1+r['d']['c'][0]:.5f}({r['d']['c'][1]*1e5:.0f}) chi2={r['chi']:.1f}/{r['n']} lnE={r['ev']:.1f}{'' if r['conv'] else ' NOCONV'}{' RUNAWAY' if r.get('run') else ''}",file=f)
                elif n in o: print(f"xi={x:<4} {n:14s} failed",file=f)
def log(*s): print(time.strftime('%H:%M:%S',time.gmtime()),*s,flush=True)
if __name__=='__main__':
    np_=int(sys.argv[1]); XI=ARGXI; assert min(XI)>.1 or at7.TL; os.makedirs(OUT,exist_ok=True); O={}; T0=time.time()
    with Pool(np_,maxtasksperchild=1) as P:
        for xi,n,r,al,alt in P.imap_unordered(var,[(x,'ref',rec.starts(x)) for x in XI]):
            O[xi]={'ref':r,'starts':al}
            if alt: O[xi]['second minimum']=alt
            json.dump(O[xi],open(f'{OUT}/xi_{xi:g}.json','w'))
        log('reference fits done'); 
        J=[(x,n,[rec.from_result(O[x]['ref'])]+([rec.START[x]] if x<.05 else [])) for x in XI for n in rec.VAR if n!='ref' and not rec.kskip(x,n)]
        C={n:{} for n in list(COST)+['cross']}; pend=[]
        for n in sorted(COST,key=lambda n:-COST[n]): pend+=[('c',P.apply_async(check,((n,x),))) for x in reversed(XI)]
        pend+=[('v',P.apply_async(var,(j,))) for j in J]; done=0; crossed=False
        while pend:
            q=[]
            for k,a in pend:
                if not a.ready(): q.append((k,a)); continue
                r=a.get(); done+=1
                if k=='v': xi,n,b,al,alt=r; O[xi][n]=b
                else:
                    n,x,s,dt=r; C[n][x]=s
                    if len(C[n])==len(XI): v=merge(n,C[n]); json.dump(v,open(f'{OUT}/check_{n}.json','w')); open(f'{OUT}/check_{n}.txt','w').write('\n'.join(s['text'] for s in v)+'\n'); log('check',n,'done')
            pend=q
            if len(C['minfree'])==len(XI) and not crossed: crossed=True; pend+=[('c',P.apply_async(check,(('cross',x),))) for x in XI]
            time.sleep(.5)
        for x in XI: json.dump(O[x],open(f'{OUT}/xi_{x:g}.json','w'))
        listing()
        log(done,'tasks,',f'{time.time()-T0:.0f} s')
    import checks7      # negative control beyond the end point
    if max(XI)<3.5: log("control not repeated"); sys.exit()
    CX=(3.2,3.4,3.5,4.0)
    with Pool(np_,maxtasksperchild=4) as P: F=dict(P.imap_unordered(checks7.cfit,[j for x in reversed(CX) for j in checks7.cjobs(x)]))
    v=[checks7.control(x,F) for x in CX]
    json.dump(v,open(f'{OUT}/check_control.json','w')); open(f'{OUT}/check_control.txt','w').write('\n'.join(s['text'] for s in v)+'\n'); log('control done')
    if len(sys.argv)>2: sys.exit()
    for p,o,a in (('blind7.py','blind24.txt',[]),('endpoint7.py','endpoint.txt',[str(np_)]),('ends7.py','ends.txt',[]),('table7.py','table7.txt',[]),('twist58_theory.py','twist58.txt',[]),('chiat7.py','chiat.log',[str(np_)]),('kside7.py','kside.txt',[str(np_)]),('margin7.py','margin.txt',[]),('pole32.py','pole32.txt',[]),('narrow7.py','narrow.txt',[str(np_),'.3,.4','g34']),('pole12.py','pole12.txt',[str(np_)]),('efscan7.py','efscan.txt',[]),('twolevel0.py','twolevel0.txt',[]),('crossing7.py','crossing.txt',[]),('kt0.py','kt0.txt',[]),('control2.py','control2.txt',[]),('sym7.py','sym.txt',[]),('hpt/r4fit.py','r4fit.txt',[]),('ttbar7.py','ttbar.txt',[str(np_)]),('xxz7.py','xxz.txt',[str(np_)])): open(f'{OUT}/{o}','w').write(subprocess.run([sys.executable,os.path.join(HERE,p)]+a,capture_output=True,text=True,check=True).stdout); log(p,'done')
    open(f'{OUT}/checks.done','w').write(time.strftime('%Y-%m-%d %H:%M:%S UTC\n',time.gmtime()))
