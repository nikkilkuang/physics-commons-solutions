"""Reference fit + analysis variations at one or several fugacities (at4.fit).  Every variation is stored, with chi2 and convergence flag, in data/record4/xi_<xi>.json; nothing is dropped.
The reference fit is started from three points (five for xi<.05);  a second minimum with comparable evidence (ln E within 20) is stored and enters the error budget as a further variation.
usage: record4.py xi[,xi...] nproc"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from at4 import *
from multiprocessing import Pool
REF=dict(lmin=14.)
A={'lmin11':dict(lmin=11.),'lmin16':dict(lmin=16.),'s.1':dict(s=.1),'s1':dict(s=1.),'kG1':dict(kG=1.),'kG4':dict(kG=4.),'l0=3':dict(l0=3.),'l0=5':dict(l0=5.),'k3=3':dict(k3=3.),'k5=+3':dict(k5=3.),'k5=-3':dict(k5=-3.),
   'sd1e-6':dict(sd=1e-6),'sd1e-7':dict(sd=1e-7),'s4=1':dict(s4=1.),'g12s=3':dict(g12s=3.),'w6s=200':dict(w6s=200.),'sX=-1':dict(opt=dict(sX=-1.)),'no g^3,g^4':dict(opt=dict(order=2)),'no gam^4':dict(opt=dict(use=('E3',)),kG=4.),'no gam^2g':dict(opt=dict(use=('E4',)),extra=(('GgF',('t','p'),'G2g',3.),)),'without c':dict(withc=False),'without plaq':dict(levels_=('s','p','t'))}
B={'lmin17':dict(lmin=17.),'diag only':dict(rows=False),'row only':dict(diag=False,lmin=11.),'N<=18,L<=18':dict(lmin=11.,lmax=26.),'sizes 0 mod 4':dict(lmin=11.,drop=lambda g,n:n%4==2),'sizes 2 mod 4':dict(lmin=11.,drop=lambda g,n:n%4==0)}
C={'AT imposed':dict(fix=('s','t','pl','c')),'c=1 imposed':dict(fix=('c',))}
VAR={'ref':{},**A,**B,**C}
D=R=None
def fitx(xi,kw,st):
    global D,R
    if D is None: D=load_diag(); R=load_row()
    k=dict(REF,**kw); k['extra']=tuple((n,ls,(lambda l,G,g:G*G*g) if p=='G2g' else p,w) for n,ls,p,w in k.get('extra',())); S=dict(START); S[xi]=st; return fit(D,R,xi,start=S,**k)
def job(a):
    xi,n,sts=a; kw=VAR[n]; best=None; al=[]; rs=[]
    for st in sts:
        try: r=fitx(xi,kw,st)
        except Exception as e: al.append(str(e)); continue
        al.append((r['obj'],r['ev'],r['conv'])); rs.append(r)
        if best is None or (r['conv'],r['ev'])>(best['conv'],best['ev']): best=r
    alt=[r for r in rs if r['conv'] and best is not None and best['ev']-r['ev']<20 and abs(r['P'][2]-best['P'][2])>.02]      # a second minimum with comparable evidence
    return xi,n,best,al,max(alt,key=lambda r:r['ev']) if alt else None
def from_result(r): return (r['kind'],th.xp_of(r['kind'],r['P'][0]),r['P'][1],r['Tc'],*r['P'][2:])
if __name__=='__main__':
    XI=[float(x) for x in sys.argv[1].split(',')]; out=os.path.join(DATA,'record4'); O={}
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4) as P:
        J=[]
        for xi in XI:
            s=START[xi]; J.append((xi,'ref',[s]+([(*s[:4],g,*s[5:]) for g in ((-.06,.05,-.1,-.2) if xi<.05 else (-.06,.05))] if xi<.15 else [(*s[:2],.6*s[2],*s[3:]),(*s[:2],1.5*s[2],*s[3:])])))
        for xi,n,r,al,alt in P.imap_unordered(job,J):
            O[xi]={'ref':r,'starts':al}; show(r,'REF')
            if alt: O[xi]['second minimum']=alt; show(alt,'SECOND MINIMUM')
        J=[(xi,n,[from_result(O[xi]['ref'])]+([START[xi]] if xi<.05 else [])) for xi in XI for n in VAR if n!='ref']
        for xi,n,r,al,alt in P.imap_unordered(job,J): O[xi][n]=r
    for xi in XI: json.dump(O[xi],open(f'{out}/xi_{xi:g}.json','w'))
