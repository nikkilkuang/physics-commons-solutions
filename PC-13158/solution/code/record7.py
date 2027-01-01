"""Reference fit + analysis variations at one or several fugacities (at7.fit).  Every variation is stored, with chi2 and convergence flag, in data/record7/xi_<xi>.json; nothing is dropped.
The reference fit is started from three points (five for xi<.05);  a second minimum with comparable evidence (ln E within 20) is stored and enters the error budget as a further variation.
usage: record7.py xi[,xi...] nproc [ref]      (ref: reference fits only)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import at7
from at7 import *
from multiprocessing import Pool
REF=dict(lmin=16.)      # partner levels (odd N): the same limit as the level itself (x_p'=x_p; x_t'=x_t and x_plaq'=x_plaq with common deviations from the AT values)
# The tables of the g^3, g^4 coefficients end at w=1.3 (theory.WMAX), and the last value is used up to w=1.8;  x_t (x_plaq) has a pole at w=3/2 with residue 1.6-1.7 (.2-.3).  Variation for the fugacities between (xi=.3, .4): the difference has a free amplitude, common to both geometries
GT='g^3,g^4 free beyond w=1.3'; XT=(('g4',('t',),lambda l,G,g:g**4,20.),('g4',('pl',),lambda l,G,g:g**4,5.),('g4',('p',),lambda l,G,g:g**4,.5),('g4',('c',),lambda l,G,g:g**4,.1),('g3',('pl',),lambda l,G,g:g**3,1.)); inT=lambda xi:START[xi][0]=='m' and 1.3<1/START[xi][1]-2<th.WG
def less(*x): return tuple(u for u in OPT['use'] if u not in x)
A={'lmin14':dict(lmin=14.),'lmin17':dict(lmin=17.),'s.1':dict(s=.1),'s1':dict(s=1.),'kG1':dict(kG=1.),'kG4':dict(kG=4.),'l0 x .8':dict(l0f=.8),'l0 x 1.25':dict(l0f=1.25),'no l^-8':dict(pw=()),'k3=3':dict(k3=3.),'flow: one order less':dict(k5=FLOW5),'flow: one order more':dict(k5=FLOW8),'pole at w=1 of g^2 b':dict(opt=dict(r1=True)),'orders g^7-g^10':dict(gmax=10),GT:dict(extra=XT),
   'sd1e-6':dict(sd=1e-6),'sd1e-7':dict(sd=1e-7),'s4=1':dict(s4=1.),'g12s=3':dict(g12s=3.),'w6s=200':dict(w6s=200.),'sX=-1':dict(opt=dict(sX=-1.)),'no g^3,g^4':dict(opt=dict(order=2)),'no gam^4':dict(opt=dict(use=less('E4')),kG=4.),
   'no gam^4g':dict(opt=dict(use=less('E5'))),'no gam^2g^2':dict(opt=dict(use=less('R'))),'no sigma':dict(opt=dict(use=less('S'))),'linear gam^2g':dict(opt=dict(lin=True)),'HS=1.5':dict(HS=1.5),'HS=3.5':dict(HS=3.5),'high=3':dict(high=3.),'partners: independent amplitudes':dict(epso=1.),'dual x 3':dict(dvs=3.),'without c':dict(withc=False),'without plaq':dict(levels_=('s','p','t')),
   'mixing amplitudes free':dict(mix='free'),'mixing: derivatives':dict(mixv='temperature derivatives fitted too'),'mixing: error x 3':dict(ef=3.)}
MIXV=('mixing amplitudes free','mixing: derivatives','mixing: error x 3')       # mixing of the energy level with the marginal-operator level (xi<=.1; the first one not for xi<.02, where the lowest level is not the energy level at all sizes)
KSIDE=('no gam^4g','no gam^2g^2','no sigma','linear gam^2g','HS=1.5','HS=3.5','high=3')       # without effect on the KT side (kind 'm'): not run there
B={'diag only':dict(rows=False,lmin=14.),'row only':dict(diag=False,lmin=14.,odd=()),'N,L<=20':dict(lmin=14.,drop=lambda g,n:n>20),'sizes 0 mod 4':dict(lmin=14.,drop=lambda g,n:n%4 in (2,3)),'sizes 2 mod 4':dict(lmin=14.,drop=lambda g,n:n%4 in (0,1)),
   'no partners':dict(odd=()),'no partner of x_p':dict(odd=('tb','plb')),'no partner of x_t':dict(odd=('pb','plb')),'no partner of x_plaq':dict(odd=('pb','tb'))}
C={'AT imposed':dict(fix=('s','t','pl','c')),'c=1 imposed':dict(fix=('c',)),'only x_t free':dict(fix=('s','pl','c')),'only x_s free':dict(fix=('t','pl','c')),'only plaq free':dict(fix=('s','t','c')),'only c free':dict(fix=('s','t','pl')),
   'partners AT':dict(common=()),'partner of x_p free':dict(dodd=.3),'partners of x_t, x_plaq free':dict(common=(),dodd=dict(pb=1e-12,tb=.3,plb=.3))}
P7='7: '; A7={P7+'ref':dict(common=(),dodd=.3),**{P7+n:dict(v,common=(),dodd=.3) for n,v in A.items()}}      # the same variations with a deviation of its own for every partner level (seven free deviations)
VAR={'ref':{},**A,**B,**C,**A7}; kskip=lambda xi,n:(n.replace(P7,'')==GT and not inT(xi)) or (START[xi][0]=='m' and n.replace(P7,'') in KSIDE) or (START[xi][0]!='m' and n.replace(P7,'')=='orders g^7-g^10') or (n.replace(P7,'') in MIXV and (xi>.1 or (xi<.02 and n.replace(P7,'')==MIXV[0])))
D=R=None
# 'orders g^7-g^10': KT side only (on the Potts side g<.07)
def fitx(xi,kw,st):
    global D,R
    if D is None: D=load_diag(); R=load_row()
    k=dict(REF,**kw); hs=k.pop('HS',HA); s=list(st)
    if s[0]=='e': s[2]*=math.exp((hs-HA)*s[4]**2)       # the same coupling in the other scheme
    S=dict(START); S[xi]=tuple(s); at7.SCH[0]=hs
    try: return fit(D,R,xi,start=S,nit=60,**k)
    finally: at7.SCH[0]=HA
def job(a):
    xi,n,sts=a; kw=VAR[n]; best=None; al=[]; rs=[]
    for st in sts:
        try: r=fitx(xi,kw,st)
        except Exception as e: al.append(str(e)); continue
        al.append((r['obj'],r['ev'],r['conv'],r['P'][2])); rs.append(r)
        if best is None or (r['conv'],r['ev'])>(best['conv'],best['ev']): best=r
    alt=[r for r in rs if r['conv'] and best is not None and best['ev']-r['ev']<20 and abs(r['P'][2]-best['P'][2])>.02]      # a second minimum with comparable evidence
    return xi,n,best,al,max(alt,key=lambda r:r['ev']) if alt else None
def starts(xi):
    s=START[xi]
    if xi<.15: return [s]+[(*s[:4],g,*s[5:]) for g in ((-.3,-.05,.1,.25) if xi<.05 else (-.2,.05,.2))]
    return [s,(*s[:2],.6*s[2],*s[3:]),(*s[:2],1.5*s[2],*s[3:])]
if __name__=='__main__':
    XI=[float(x) for x in sys.argv[1].split(',')]; out=os.path.join(DATA,'record7'); os.makedirs(out,exist_ok=True); O={}
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4) as P:
        for xi,n,r,al,alt in P.imap_unordered(job,[(xi,'ref',starts(xi)) for xi in XI]):
            O[xi]={'ref':r,'starts':al}; show(r,'REF')
            if alt: O[xi]['second minimum']=alt; show(alt,'SECOND MINIMUM')
        J=[(xi,n,[from_result(O[xi]['ref'])]+([START[xi]] if xi<.05 else [])) for xi in XI for n in VAR if n!='ref' and not kskip(xi,n)] if len(sys.argv)<4 else []
        for xi,n,r,al,alt in P.imap_unordered(job,J): O[xi][n]=r
    for xi in XI: json.dump(O[xi],open(f'{out}/xi_{xi:g}.json','w'))
