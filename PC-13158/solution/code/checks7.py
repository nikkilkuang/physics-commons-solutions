"""Checks that go with at7.py.   usage: checks7.py {raw|slopes|light|minimal|minfree|wrongmin|wrong|inject|evidence|minima|e3scan|e5scan|cross|natural|ghost|control} [xi,xi,...|all] [nproc]   -> data/record7/check_<name>.json (and a readable line per fugacity on stdout)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import at7
from at7 import *
from record7 import from_result,starts,less
from multiprocessing import Pool
from atdata import XIALL as XALL
D=R=None; KEEP=('gam','bT','bW','g12','go','c3','eps','dv')
def ld():
    global D,R
    if D is None: D=load_diag(); R=load_row()
def ref(xi):
    r=json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['ref']; S=dict(START); S[xi]=from_result(r); return r,S
LOW={'m':('bg3','g5'),'e':('g5','s:G3','s:GGg','p:G3','t:G3','pl:G3','c:G3')}
# lowest terms that are not computed, i.e. the first missing order in every coupling.  KT side: spin-4 current x g^3, g^5 (all levels);  Potts side: g^5 (all levels; the same switch: gam^5 of the row splitting), gam^6 of all levels and c, gam^4 g of sigma
SDL=1e-9      # assumed data error of the low-parameter fits
npar=lambda q:sum(1 for v in q['p'].values() if v[3]>1e-4)      # amplitudes switched off (prior width x 1e-9) are not counted
rms=lambda q:float(np.sqrt(np.mean([v*v for _,v in q['res']])))
# ---------------------------------------------------------------- raw values at T_c, largest sizes; no extrapolation
def raw(xi):
    ld(); r,_=ref(xi); T=r['Tc']; o=dict(xi=xi)
    for g,X,O in (('diag',D,DIA),('row',R,ROW)):
        n=max(sizes(X,xi)); q={k:float(val(X[(xi,n)],O[k],T)[0]) for k in ('s','p','t','pl')}; q['t']+=at7.shift(g,xi,n)[0]
        if g=='diag': q['s2']=float(val(X[(xi,n)],lambda d:d['sg'][1],T)[0])
        else: q['split']=2*float(val(X[(xi,n)],O['sp'],T)[0])
        q.update(n=n,rt=q['t']/4/q['p'],rp=4*q['p']*q['pl']); o[g]=q
    for g,X,K in (('diag',D,12),('row',R,6)): ns=sizes(X,xi)[-2:]; f=[fval(D,xi,X[(xi,n)],g,T)[0] for n in ns]; o[g]['c']=float((f[0]-f[1])*K/np.pi/(1/ns[0]**2-1/ns[1]**2))
    o['text']=f"xi={xi:<4} "+' | '.join(f"{g} {q['n']}: x_s={q['s']:.5f} x_p={q['p']:.5f} x_t={q['t']:.5f} x_pl={q['pl']:.5f} x_t/4x_p={q['rt']:.4f} 4x_p*x_pl={q['rp']:.4f} c={q['c']:.4f}" for g,q in ((g,o[g]) for g in ('diag','row'))); return o
# ---------------------------------------------------------------- pairs of levels: even N against odd N, no theory
def dualexp(r,n1,n2):
    """local exponent between two sizes of the calculated size dependence of the first-order term of V~ (shape_0 of at7.dual, without the free polynomials), for the couplings of a stored fit"""
    P=r['P']; k=r['kind']; u=[math.log(n*R2/LREF) for n in (n1,n2)]; v=at7.flow(k,[*P[:4],P[4]/LREF**2,P[5]/LREF**2,P[6]],u); f=[at7.dual(k,t,th.xp_of(k,P[0]),th.xp_of(k,w[0]),P[1],w[1],P[2],w[2],4.)[0][0] for t,w in zip(u,v)]; return -math.log(f[1]/f[0])/math.log(n2/n1)
def pairs(xi):
    """energies e=x-c/12 of x_t, x_plaq, x_p (even N, interpolated in 1/N^2 to odd N by a polynomial through the six nearest sizes) minus those of the partner levels (odd N) at T_c;  local exponents of the differences"""
    ld(); r,_=ref(xi); T=r['Tc']; Ns=[n for n in sizes(D,xi) if n>=6]; f=np.array([fval(D,xi,D[(xi,n)],'diag',T)[0] for n in Ns]); m=Ns[-6:]; fi=float(np.linalg.solve(np.array([[n**(-2.*k) if k else 1. for k in range(6)] for n in m]),f[-6:]-f[-1])[0]+f[-1]); o=dict(xi=xi,xp=r['xp'][0],finf=fi); t=f'xi={xi:<4}'
    for k,kb in (('t','tb'),('pl','plb'),('p','pb')):
        e=np.array([val(D[(xi,n)],DIA[k],T)[0]-n*n*(f[i]-fi)/np.pi for i,n in enumerate(Ns)]); q=[]
        for (x,n),d in sorted(at7.ODDDATA.items()):
            if x!=xi or n<9 or 'd'+kb not in d: continue
            eo=-n*n*((d[kb]+d['d'+kb]*(T-d['T']))/n-fi)/np.pi; i=np.argsort(abs(np.array(Ns)-n))[:6]; ei=float(np.polyval(np.polyfit([1/Ns[j]**2-1/n**2 for j in i],e[i],5),0.)); q.append((n,ei+1/12,eo+1/12))
        ex=[-math.log((a[1]-a[2])/(b[1]-b[2]))/math.log(a[0]/b[0]) if (a[1]-a[2])*(b[1]-b[2])>0 else float('nan') for a,b in zip(q[:-1],q[1:])]; o[k]=dict(val=q,exp=ex); t+=f" | {k}: N={q[-1][0]} difference {q[-1][1]-q[-1][2]:+.6f}, local exponents "+' '.join(f'{v:.3f}' for v in ex)
    o['w']=(16*r['xp'][0]-2,1/r['xp'][0]-2); q=o['pl' if r['kind']=='e' else 't']['val']; o['dual']=dualexp(r,q[-2][0],q[-1][0]) if len(q)>1 and not r.get('run') else float('nan'); o['text']=t+f" | 16x_p-2={o['w'][0]:.3f} 1/x_p-2={o['w'][1]:.3f} | calculated exponent of the V~ term {o['dual']:.3f}"; return o
# ---------------------------------------------------------------- exponents-only fit: no structure constants, no flow, no relation between levels, geometries or amplitudes
def exponents(xp):
    w=[2*xp,4*xp,6*xp,2.,2+2*xp,4.,6.]+[w for w in [n*(16*xp-2) for n in (1,2,3,4)]+[n*(1/xp-2) for n in (1,2,3,4)]+[2*xp+1/xp-2] if .05<w<5.5]; o=[]
    for a in sorted(w):
        if not o or a-o[-1]>.02: o.append(round(a,4))      # nearly equal exponents are represented by one
    return o
def light1(xi,lmin,amp,l0,xp,ft=1.,U0=0.,lev=('s','p','t','pl','c','s2'),sd=3e-7,partners=True,own=False):
    """every level in every geometry: x + sum_w A_w l^-w with independent amplitudes (prior: amp*l0^w for w>=1, amp for w<1; sigma: 0.3 of it, c: 12 times; the three levels with large dimension, x_t, x_plaq, x_sigma': ft times);  x common to both geometries and to a level and its partner (odd N; own=True: a dimension of its own for every partner level);  T_c free.
    The partner levels (odd N) are treated like a third geometry: own amplitudes for every exponent; they are absolute energies x-c/12, the amplitudes of c are those of the diagonal geometry.
    T Tbar, which is present in every conformal theory, is treated exactly with one common coupling U=u l^2 (free): e=E(1+u E/4), l=l_e(1+u E/4) gives E=e-U e^2/(4 l^2), linear in U;  U0: value used for l_e.  T^2+Tbar^2 (spin 4), also present in every conformal theory on the square lattice: one common coupling B, zero mode 2(h^2-h/4+27/2880), h=x/2, opposite sign in the two geometries"""
    ld(); r,_=ref(xi); T=r['Tc']; W=exponents(xp); DF[xi]=fval(D,xi,D[(xi,max(sizes(D,xi)))],'diag',T)[1]; rows=[];y=[]; pr={'T':1e-2,'f':1.,'U':300.,'B':100.,**{'x_'+k:3. for k in lev+(('pb','tb','plb') if own else ())}}; f0=[None]
    def amps(a,g,k,le,fac=1.):
        for w in W: q=f'{g}{k}{w}'; a[q]=a.get(q,0.)+fac*le**-w; pr[q]=amp*(12 if k=='c' else 1)*(l0**w if w>=1 else 1.)*(.3 if k=='s' else ft if k in ('t','pl','s2') else 1.)
    for g,X,O in (('diag',D,DIA),('row',R,ROW)):
        for n in sizes(X,xi):
            l=n*R2 if g=='diag' else float(n)
            if l<lmin: continue
            for k in lev:
                if k=='s2' and g=='row': continue
                a={}
                if k=='c':
                    v=fval(D,xi,X[(xi,n)],g,T)[0]; K=(12 if g=='diag' else 6)*n*n/np.pi
                    if f0[0] is None: f0[0]=v
                    v=(v-f0[0])*K; dv=0.; a['f']=K
                else: v,dv=val(X[(xi,n)],(lambda d:d['sg'][1]) if k=='s2' else O[k],T); v+=at7.shift(g,xi,n)[0] if k=='t' else 0.
                e=-1/12 if k=='c' else v-1/12; le=l*(1-U0*e/(4*l*l)); a['x_'+k]=1.; a['T']=dv; a['U']=(e*e-1/144)/(4*l*l) if k!='c' else -12*e*e/(4*l*l); h=0. if k=='c' else v/2; a['B']=(1 if g=='row' else -1)*(2*(h*h-h/4) if k!='c' else -12*2*27/2880)/le**2
                amps(a,g,k,le); rows.append(a); y.append(v)
    if partners:      # absolute energies e=x-c/12 of the partner levels (odd N)
        for (x,n),d in sorted(at7.ODDDATA.items()):
            l=n*R2
            if x!=xi or l<lmin: continue
            for kb in ('pb','tb','plb'):
                k=kb[:-1]
                if k not in lev or (kb=='tb' and xp>at7.XMIX) or 'd'+kb not in d: continue
                K=n*n/np.pi; dT=T-d['T']; e=-K*((d[kb]+d['d'+kb]*dT)/n-f0[0]); de=-K*(d['d'+kb]/n-DF[xi]); le=l*(1-U0*e/(4*l*l)); h=(e+1/12)/2
                a={'x_'+(kb if own else k):1.,'x_c':-1/12,'f':-K,'T':de,'U':e*e/(4*l*l),'B':-2*(h*h-h/4+27/2880)/le**2}; amps(a,'odd',k,le); amps(a,'diag','c',le,-1/12); rows.append(a); y.append(e)
    names=sorted(pr); ix={n:i for i,n in enumerate(names)}; A=np.zeros((len(y),len(names)))
    for i,a in enumerate(rows):
        for n,v in a.items(): A[i,ix[n]]=v
    sg=np.array([pr[n] for n in names]); Q=np.vstack([A*sg/sd,np.eye(len(names))]); q=np.r_[np.array(y)/sd,np.zeros(len(names))]; U,sv,Vt=np.linalg.svd(Q,full_matrices=False); z=Vt.T@((U.T@q)/sv); C=((Vt.T/sv**2)@Vt)*np.outer(sg,sg); p=sg*z
    chi=float(((Q@z-q)**2).sum()); ev=float(-.5*chi-np.log(sv).sum()); e=lambda n:float(C[ix[n],ix[n]]**.5); o={k:(float(p[ix['x_'+k]]),e('x_'+k)) for k in lev}; o['Tc']=(float(T-p[ix['T']]),e('T')); o['U']=(float(p[ix['U']]),e('U')); o['B']=(float(p[ix['B']]),e('B')); i,j=ix['x_t'],ix['x_p']; rt=o['t'][0]/4/o['p'][0]; o['rt']=(rt,rt*float(np.sqrt(C[i,i]/o['t'][0]**2+C[j,j]/o['p'][0]**2-2*C[i,j]/o['t'][0]/o['p'][0])))
    i=ix['x_pl']; rp=4*o['p'][0]*o['pl'][0]; o['rp']=(rp,rp*float(np.sqrt(C[i,i]/o['pl'][0]**2+C[j,j]/o['p'][0]**2+2*C[i,j]/o['pl'][0]/o['p'][0]))); i,j=ix['x_t'],ix['x_pl']; r2=o['t'][0]*o['pl'][0]; o['r2']=(r2,r2*float(np.sqrt(C[i,i]/o['t'][0]**2+C[j,j]/o['pl'][0]**2+2*C[i,j]/o['pl'][0]/o['t'][0])))
    if own and 'x_tb' in ix and ('odd','t') in {(n[:3],n[3]) for n in names if n[:3]=='odd'}:      # ratio of the pair means (x_t+x_t~)/(4(x_p+x_p~)): does not depend on T_c in first order
        g=np.zeros(len(names)); N_=sum(p[ix[q]] for q in ('x_t','x_tb')); M_=sum(p[ix[q]] for q in ('x_p','x_pb')); v=N_/(4*M_)
        for q in ('x_t','x_tb'): g[ix[q]]=v/N_
        for q in ('x_p','x_pb'): g[ix[q]]=-v/M_
        o['rm']=(float(v),float(np.sqrt(g@C@g)))
    return ev,chi,len(y),len(names),o
DF={}
XMIN=.1285     # smallest x_p used in the exponents of light(): below 1/8 the marginal operator (exponent 16x_p-2) would drop out of the list; the AT line ends there
def light(xi):
    """exponents-only fit, with common dimensions of a level and its partner, and ('own') without this assumption"""
    r=light0(xi); q=light0(xi,True); r['own']={k:v for k,v in q.items() if k!='text'}; r['text']+=' || partners with dimensions of their own: '+q['text'].split(': ',1)[1]; return r
def light0(xi,own=False):
    """x_p in the exponents: value returned by the fit itself (iterated from the raw value at the largest size), but not below XMIN; prior scale from the evidence; error = posterior and largest shift among all prior choices whose log-evidence is within 10 of the best one, for lmin=14 and 11, and among shifts of x_p in the exponents by its own error"""
    ld(); n=max(sizes(D,xi)); xp=max(XMIN,float(val(D[(xi,n)],DIA['p'],ref(xi)[0]['Tc'])[0])); A_=(.001,.003,.01,.03,.1,.3,1.); L_=(2.,3.,4.,5.,6.,8.); F_=(1.,3.,10.,30.,100.); U=0.; G_=[(a,l0,f) for a in A_ for l0 in L_ for f in F_]; W=G_
    for it in range(25):
        T=[(light1(xi,14.,a,l0,xp,f,U,own=own),14.,a,l0,f) for a,l0,f in W]; b=max(T,key=lambda t:t[0][0]); W=[t[2:] for t in T if t[0][0]>b[0][0]-12]; o_=xp; xp=max(XMIN,b[0][4]['p'][0]); d=xp-o_; dU=b[0][4]['U'][0]-U; U+=dU
        if abs(d)<2e-5 and abs(dU)<.1: break
    dx=b[0][4]['p'][1]; T=[(light1(xi,lm,a,l0,x,f,U,own=own),lm,a,l0,f,x) for lm in (11.,14.) for x in (xp,) for a,l0,f in G_]; W={lm:[t[2:5] for t in T if t[1]==lm and t[0][0]>max(s[0][0] for s in T if s[1]==lm)-25] for lm in (11.,14.)}      # shifted x_p: only for prior choices within 25 of the best
    T+=[(light1(xi,lm,a,l0,x,f,U,own=own),lm,a,l0,f,x) for lm in (11.,14.) for x in sorted({max(XMIN,xp-dx),xp+dx}-{xp}) for a,l0,f in W[lm]]
    b=max((t for t in T if t[1]==14. and t[5]==xp),key=lambda t:t[0][0]); o=b[0][4]; oth=[t[0][4] for lm in (11.,14.) for t in T if t[1]==lm and t[0][0]>max(s[0][0] for s in T if s[1]==lm)-10]
    r=dict(xi=xi,xpe=xp,atmin=xp<=XMIN,it=it,nexp=len(exponents(xp)),amp=b[2],l0=b[3],ft=b[4],edge=[b[2] in (A_[0],A_[-1]),b[3] in (L_[0],L_[-1]),b[4] in (F_[0],F_[-1])],chi=b[0][1],n=b[0][2],npar=b[0][3],**{k:(o[k][0],float(np.hypot(o[k][1],max(abs(q[k][0]-o[k][0]) for q in oth)))) for k in o}); g=lambda k,n=4:f"{r[k][0]:.{n}f}({r[k][1]*10**n:.0f})"
    r['text']=f"xi={xi:<4} amp={b[2]} l0={b[3]} ft={b[4]}: x_s={g('s')} x_p={g('p')} x_t={g('t')} x_pl={g('pl')} x_s'={g('s2')} c={g('c')} x_t/4x_p={g('rt')}{' pair means '+g('rm') if 'rm' in r else ''} U={g('U',0)} B={g('B',1)} chi2={r['chi']:.0f}/{r['n']} ({r['npar']} parameters, {r['nexp']} exponents, {it} iterations, x_p in the exponents {xp:.4f}{' (lower limit)' if r['atmin'] else ''})"; return r
# ---------------------------------------------------------------- fits without any free higher-order amplitude: what the computed terms alone achieve;  all AT relations imposed
def minimal(xi):
    ld(); r,S=ref(xi); o=dict(xi=xi); t=f'xi={xi:<4}'
    for ex in ('','+'):      # '+': with the lowest omitted terms (LOW), priors five times wider than usual
        kw=dict(keep=KEEP+LOW[r['kind']],kG=5.,k3=5.) if ex else dict(keep=KEEP)
        for lm in (14.,17.):
            try: q=fit(D,R,xi,start=S,lmin=lm,mini=True,fix=('s','t','pl','c'),full=True,nit=80,sd=SDL,**kw); e={}
            except Exception: o[f'{lm:.0f}{ex}']=None; t+=f' | lmin={lm:.0f}{ex}: failed'; continue
            for (g,n,k),v in q['res']: e.setdefault(k,[]).append(v)
            o[f'{lm:.0f}{ex}']=dict(P=q['P'],kind=q['kind'],rms=rms(q),max=max(abs(v) for _,v in q['res']),n=q['n'],npar=npar(q),xp=q['xp'][0],Tc=q['Tc'],conv=q['conv'],lev={k:float(np.sqrt(np.mean(np.square(v)))) for k,v in e.items()},b=q['b'],low={n:q['p'][n][:2] for n in ('E_g3','E_g5','A_s_g5','A_t_g5') if n in q['p']}); m=o[f'{lm:.0f}{ex}']
            t+=f" | lmin={lm:.0f}{ex}: rms {m['rms']:.1e} max {m['max']:.0e}, {m['n']} data, {m['npar']} parameters, x_p={m['xp']:.5f} Tc={m['Tc']:.6f}{'' if m['conv'] else ' NOCONV'}"
    o['text']=t; return o
MINV={'S1':'temperature derivatives fitted too','S2':'c^1.5 term, derivatives','S3':'M quadratic in ln l'}      # xi<=.1: the energy level (shift S) from other versions of the two-level model (twolevel7.py)
def minfree(xi):
    """the same fits with the four deviations from the AT relations free: plain least squares (data error set to SDL=1e-9, far below the residuals, so that no prior has any influence); errors from the scatter: posterior error x rms residual x sqrt(n/(n-p)) / SDL.
    '+': additionally the lowest terms that are not computed;  '7 ': the partner levels with deviations of their own (seven free deviations instead of four);  '+ S1' ... '+ S3' (xi<=.1): S from other versions of the two-level model.  Fits with fewer than 8 degrees of freedom are not made"""
    ld(); r,S0=ref(xi); o=dict(xi=xi); t=f'xi={xi:<4}'
    for p7,ex in (('',''),('','+'),('7 ',''),('7 ','+')):
        kw=dict(keep=KEEP+LOW[r['kind']],kG=5.,k3=5.) if ex else dict(keep=KEEP)
        if p7: kw.update(common=(),dodd=.3)
        for lm,mv in ((14.,None),(16.,None),(17.,None))+(tuple((16.,k) for k in MINV) if ex and xi<=.1 else ()):
            if mv: ex='+ '+mv
            try:
                q=fit(D,R,xi,start=S0,lmin=lm,mini=True,full=True,nit=80,sd=SDL,mixv=mv and MINV[mv],**kw)
                for _ in range(3):      # slow convergence along a flat direction: continue from the result
                    if q['conv']: break
                    q=fit(D,R,xi,start=dict(S0)|{xi:at7.from_result(q)},lmin=lm,mini=True,full=True,nit=80,sd=SDL,mixv=mv and MINV[mv],**kw)
            except Exception as e: o[f'{p7}{lm:.0f}{ex}']=None; t+=f' | {p7}lmin={lm:.0f}{ex}: failed'; continue
            p=npar(q); f=rms(q)*math.sqrt(q['n']/max(q['n']-p,1))/SDL;
            if q['n']-p<8: o[f'{p7}{lm:.0f}{ex}']=None; t+=f' | {p7}lmin={lm:.0f}{ex}: fewer than 8 degrees of freedom'; continue
            h=lambda v,c=0.:(v[0]+c,v[1]*f)
            o[f'{p7}{lm:.0f}{ex}']=m=dict(rms=rms(q),scale=f,n=q['n'],npar=p,conv=q['conv'],run=q['run'],x20=q['x20'],xs=h(q['d']['s'],.125),rt=h(q['rt']),rp=h(q['rp']),c=h(q['d']['c'],1.),xp=h(q['xp']),Tc=(q['Tc'],q['dTc']*f),P=q['P'],b={k:h(v) for k,v in q['b'].items()},**({'rm':h(q['rm'])} if 'rm' in q else {})); g=lambda v,n:f'{v[0]:.{n}f}({v[1]*10**n:.0f})'
            t+=f" | {p7}lmin={lm:.0f}{ex}: {m['n']} data {p} parameters rms {m['rms']:.1e} x_s={g(m['xs'],5)} rt={g(m['rt'],5)} rp={g(m['rp'],5)} c={g(m['c'],5)}{'' if m['conv'] else ' NOCONV'}{' RUNAWAY' if m['run'] else ''}"
    o['text']=t; return o
# ---------------------------------------------------------------- wrong theories with the same freedom
def patch(n):
    s=th.Sj; d=th.Dv; b=at7.beta; e3=th.E3; kw={}
    if n=='S=0': th.Sj=lambda g,k,x:0.
    if n=='S->-S': th.Sj=lambda g,k,x:-s(g,k,x)
    if n=='S->2S': th.Sj=lambda g,k,x:2*s(g,k,x)
    if n=='S row<->diag': th.Sj=lambda g,k,x:s('row' if g=='diag' else 'diag',k,x)
    if n=='D=0': th.Dv=lambda k,w:0.
    if n=='kappa=-1': at7.beta=lambda kind,v,k5=at7.FLOW:tuple(x+(.5*v[1]**3 if i==1 else 0.) for i,x in enumerate(b(kind,v,k5)))
    if n=='no E3': kw=dict(opt=dict(use=less('E3','E5')))
    if n=='no E5': kw=dict(opt=dict(use=less('E5')))
    if n=='no R': kw=dict(opt=dict(use=less('R')))
    def undo(): th.Sj=s; th.Dv=d; at7.beta=b; th.E3=e3
    if n=='no V,O x T^2': kw=dict(opt=dict(bx=False))
    if n=='no (1,2)': kw=dict(opt=dict(x12=False),fixg=('g12',))
    if n=='no dim 6': kw=dict(w6s=0.)
    return undo,kw
WR=('S=0','S->-S','S->2S','S row<->diag','D=0','kappa=-1','no E3','no E5','no R','no V,O x T^2','no (1,2)','no dim 6')
def wrong(xi):
    ld(); r,S=ref(xi); o=dict(xi=xi,ref=(r['chi'],r['n'])); t=f"xi={xi:<4} reference {r['chi']:.0f}/{r['n']}"
    for n in WR:
        u,kw=patch(n)
        try: q=fit(D,R,xi,start=S,nit=40,**kw); o[n]=(q['chi'],q['rt'][0]-1,q['conv'])
        except Exception: o[n]=(float('nan'),float('nan'),False)
        finally: u()
        t+=f" | {n}: {o[n][0]:.0f}{'' if o[n][2] else '*'} ({o[n][1]:+.4f})"
    o['text']=t; return o
def wrongmin(xi):
    """the same wrong theories, and wrong relations, in the low-parameter fit (computed terms and the lowest omitted ones): rms residual"""
    ld(); r,S=ref(xi); K=dict(start=S,lmin=16.,mini=True,keep=KEEP+LOW[r['kind']],kG=5.,k3=5.,fix=('s','t','pl','c'),full=True,nit=80,sd=SDL); q=fit(D,R,xi,**K); o=dict(xi=xi,ref=rms(q),npar=npar(q),n=q['n']); t=f"xi={xi:<4} rms {rms(q):.1e}"
    for n in WR:
        u,kw=patch(n)
        try: o[n]=rms(fit(D,R,xi,**K,**kw))
        except Exception: o[n]=float('nan')
        finally: u()
        t+=f" | {n}: {o[n]:.1e}"
    for n,f in (('x_t=1.01*4x_p',dict(t=lambda l,x=4*r['xp'][0]:-.01*x)),('x_s=.126',dict(s=lambda l:-.001)),('c=1.01',dict(c=lambda l:-.01))): o[n]=rms(fit(D,R,xi,inject=f,**K)); t+=f" | {n}: {o[n]:.1e}"      # the data are shifted by the opposite amount
    o['text']=t; return o
# ---------------------------------------------------------------- injected violations: constant and slowly decaying, both signs
INJ=(('s',.001,('s',),False),('c',.01,('c',),False),('t+tb',.01,('t',),False),('t',.01,('t','tb'),False),('t7',.01,('t','tb'),True),('pb',.003,('pb',),False),('pl+plb',.01,('pl',),False),('pl',.01,('pl','plb'),False),('tm',.01,('t','tb'),False),('tm7',.01,('t','tb'),True))
def inject(xi):
    """violations e (l/20)^-w, w=0 and .3, both signs, added to the data; the fit is the unchanged reference fit.  s: x_sigma+.001;  c: c+.01;  t+tb: x_t+.01 of the level and of its partner (the case in which the common deviation of the fit describes it);  t: x_t+.01 of the level only (even N);
    t7: the same, fit with seven free deviations;  tm, tm7: x_t+.01 and the partner -.01 (the mean of the pair does not change), fit with common and with seven free deviations;  pb: only the partner of x_p, x_p(1+.003);  pl+plb, pl: x_plaq+.01, with and without the partner.  Stored: shift of the deviation (t.., pb: of x_t/4x_p;  pl..: of 4x_p x_plaq), its error, chi2"""
    ld(); r,S=ref(xi); q7=fit(D,R,xi,start=S,nit=60,common=(),dodd=.3); o=dict(xi=xi,ref=(r['chi'],r['n']),ref7=(q7['chi'],q7['n'],*q7['rt'])); t=f"xi={xi:<4} chi2 {r['chi']:.1f}, seven free {q7['chi']:.1f}"; xp=r['x20'] if r.get('run') else r['xp'][0]
    for nm,e,ks,sv in INJ:
        for sg in (1,-1):
            for pw in (0.,.3):
                a=e*sg*(xp if nm=='pb' else 1.); f=lambda l,a=a,pw=pw:a*(l/LREF)**-pw; d={ks[0]:f}
                if len(ks)>1: d[ks[1]]=(lambda l,f=f:-f(l)) if nm[:2]=='tm' else (lambda l:0.)
                try: q=fit(D,R,xi,start=S,inject=d,nit=40,rep=8,**(dict(common=(),dodd=.3) if sv else {}))
                except Exception: o[f'{nm} {sg:+d} {pw}']=None; continue
                b=q7 if sv else r; v=(q['rp'][0]-b['rp'][0],q['rp'][1]) if nm[:2]=='pl' else (q['rt'][0]-b['rt'][0],q['rt'][1]) if nm[0] in 'tp' else (q['d'][ks[0]][0]-r['d'][ks[0]][0],q['d'][ks[0]][1]); w=e*sg*4*xp if nm[:2]=='pl' else e*sg/(4*xp) if nm[0]=='t' else e*sg
                o[f'{nm} {sg:+d} {pw}']=dict(shift=v[0],err=v[1],inj=w,chi=q['chi'],dchi=q['chi']-b['chi'],conv=q['conv'],ev=q['ev']); t+=f" | {nm} {a:+.4f}(l/20)^-{pw}: returned {v[0]/w:+.2f} (error {v[1]:.1e}), chi2 {q['chi']-b['chi']:+.1f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
def split(xi):
    """the splitting of x_t and its partner by the marginal operator (first order +-g/sqrt2, Potts side) is an input of the fits also when all seven deviations are free: e*g(l)/sqrt2, e=+-.2, added to the partner level only; shift of the ratio of the pair means and of x_t/4x_p, and change of chi2.  g(l): running coupling of the reference fit ('run'), or g(20)*(l/20)^-w(20), a pure power that decays more slowly ('pow')"""
    ld(); r,S=ref(xi); o=dict(xi=xi,runs=[])
    if S[xi][0]!='e': o['text']=f'xi={xi:<4} not done (x_t is not split by g)'; return o
    P=r['P']; q0=fit(D,R,xi,start=S,nit=60,common=(),dodd=.3); g20=P[1]; w=16*P[0]-2; G=lambda l:at7.flow('e',[*P[:4],P[4]/400,P[5]/400,P[6]],[math.log(l/LREF)])[0][1]
    o['g']={f'{N}':G(N*R2) for N in (11,21)}; t=f"xi={xi:<4} g(20)={g20:.4f} w(20)={w:.3f} g(N=11)={o['g']['11']:.4f} g(N=21)={o['g']['21']:.4f} seven free: chi2 {q0['chi']:.1f} pair means {q0['rm'][0]:.6f}({q0['rm'][1]*1e6:.0f})"
    for n,f in (('run',G),('pow',lambda l:g20*(l/LREF)**-w)):
        for e in (.2,-.2):
            try: q=fit(D,R,xi,start=S,nit=60,common=(),dodd=.3,inject={'tb':lambda l,e=e,f=f:e*f(l)/R2})
            except Exception: o['runs'].append(None); continue
            o['runs'].append(dict(shape=n,e=e,dm=q['rm'][0]-q0['rm'][0],dt=q['rt'][0]-q0['rt'][0],err=q['rm'][1],chi=q['chi'],dchi=q['chi']-q0['chi'],conv=bool(q['conv']))); t+=f" | {n} {e:+.1f}: pair means {q['rm'][0]-q0['rm'][0]:+.2e}, x_t/4x_p {q['rt'][0]-q0['rt'][0]:+.2e}, chi2 {q['chi']-q0['chi']:+.1f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
# ---------------------------------------------------------------- which prior widths do the data prefer?
EV=((.3,1.,2.),(.1,1.,2.),(1.,1.,2.),(.3,.6,2.),(.3,.8,2.),(.3,1.25,2.),(.3,1.5,2.),(.3,1.,1.),(.3,1.,4.),(.1,1.25,2.),(.1,1.5,2.),(.1,1.25,1.),(.1,1.5,1.),(.3,1.25,1.),(.3,.8,1.),(.1,1.,1.))      # (s, factor of l0, kG)
def evidence(xi):
    """log-evidence of the reference fit (deviations free) for several prior widths (s,l0,kG)"""
    ld(); r,S=ref(xi); o=dict(xi=xi,ev=[])
    for s_,l0,kG in EV: q=fit(D,R,xi,start=S,s=s_,l0f=l0,kG=kG,nit=40); o['ev'].append((s_,l0,kG,q['ev'],q['chi'],q['conv'],q['rt'][0],q['rt'][1]))
    o['text']=f'xi={xi:<4} '+' | '.join(f"({a[0]},{a[1]:g},{a[2]:.0f}): {a[3]:.1f}{'' if a[5] else '*'}" for a in o['ev']); return o
# ---------------------------------------------------------------- thermal exponent from exact temperature derivatives
def slopes(xi):
    ld(); r,_=ref(xi); T=r['Tc']; xp=r['x20'] if r.get('run') else r['xp'][0]; xt=4*xp+r['d']['t'][0]; res=[]      # (runaway: running x_p at l=20)
    for lm,amp in ((11.,1.),(11.,3.),(14.,1.),(14.,3.)):
        W=sorted(set(round(w,4) for w in [2*xp,4*xp,2.,2+2*xp,4.]+[w for w in (16*xp-2,1/xp-2) if .1<w<6])); par=['y','as','ap']+[f'{k}{w}' for k in 'sp' for w in W]; A=[];y=[]
        for N in sizes(D,xi):
            l=N*R2
            if l<lm: continue
            for k in 'sp':
                a=np.zeros(len(par)); a[0]=math.log(l); a[1 if k=='s' else 2]=1
                for w in W: a[par.index(f'{k}{w}')]=l**-w
                A.append(a); y.append(math.log(val(D[(xi,N)],DIA[k],T)[1]))
        A=np.array(A); sg=np.array([3.,10.,10.]+[amp*(.3 if w<1.2 else 2.5**w) for k in 'sp' for w in W]); m=np.zeros(len(par)); m[0]=1.; sd=3e-6; Q=np.vstack([A*sg/sd,np.eye(len(par))]); q=np.r_[(np.array(y)-A@m)/sd,np.zeros(len(par))]; U,sv,Vt=np.linalg.svd(Q,full_matrices=False); z=Vt.T@((U.T@q)/sv); C=((Vt.T/sv**2)@Vt)*np.outer(sg,sg); p=m+sg*z; d=np.zeros(len(par)); d[2]=1; d[1]=-1; ra=math.exp(p[2]-p[1]); res.append((2-p[0],C[0,0]**.5,ra,ra*float(np.sqrt(d@C@d)),float(((Q@z-q)**2).sum()),len(y)))
    e,de,ra,dr,chi,n=res[0]; o=dict(xi=xi,xe=(float(e),float(np.hypot(de,max(abs(a[0]-e) for a in res)))),xt=xt,ra=(ra,float(np.hypot(dr,max(abs(a[2]-ra) for a in res)))),ra_th=2**(8*xp-1),chi=chi,n=n)
    o['text']=f"xi={xi:<4} x_eps(slopes)={e:.4f}({o['xe'][1]*1e4:.0f}) level x_t={xt:.4f} | slope ratio p/sigma={ra:.4f}({o['ra'][1]*1e4:.0f}) 2^(8x_p-1)={o['ra_th']:.4f} chi2={chi:.1f}/{n}"; return o
# ---------------------------------------------------------------- other minima of the objective of the reference fit
def minima(xi):
    """reference fit started from several values of gam(20) and g(20): which minima exist?"""
    ld(); r,S0=ref(xi); s=S0[xi]; o=dict(xi=xi,ref=(r['chi'],r['ev'],r['P'][2],r['P'][1]),runs=[]); st=[(s[2],a) for a in (-1.2,-.6,-.2,.2,.6,1.2)]+[(b,s[4]) for b in (.01,.1)]
    for g,gam in st:
        S=dict(S0); S[xi]=(*s[:2],g,s[3],gam,*s[5:])
        try: q=fit(D,R,xi,start=S,nit=40)
        except Exception as e: o['runs'].append((g,gam,None)); continue
        o['runs'].append((g,gam,q['chi'],q['ev'],q['conv'],q['P'][2],q['P'][1],q['rt'][0],q['rt'][1],.125+q['d']['s'][0]))
    o['text']=f"xi={xi:<4} reference chi2 {r['chi']:.1f} lnE {r['ev']:.1f} gam {r['P'][2]:+.3f} g {r['P'][1]:+.4f} | "+' | '.join(f"start g={a[0]:.3f} gam={a[1]:+.2f}: "+('failed' if a[2] is None else f"chi2 {a[2]:.1f} dlnE {a[3]-r['ev']:+.1f} gam {a[5]:+.3f} g {a[6]:+.4f} rt {a[7]:.4f}{'' if a[4] else ' NOCONV'}") for a in o['runs']); return o
# ---------------------------------------------------------------- is the computed gam^2 g coefficient of the levels supported by the low-parameter fits?
def e3scan(xi):
    """low-parameter fit (all relations imposed): the computed gam^2 g coefficient E3 of the levels, or the computed gam^4 g term of x_t, multiplied by f: rms residual and the free gam^6 amplitude of the energy level in the diagonal geometry"""
    ld(); r,S=ref(xi); o=dict(xi=xi,natural=max(.01,abs(th.E4('diag','t',r['xp'][0]))),runs=[]); t=f"xi={xi:<4} E3(diag,t)={th.E3('diag','t',r['xp'][0]):.3f}, natural gam^6 {o['natural']:.3f}"; e3=th.E3
    if r['kind']!='e': o['text']=t+' (KT side: not used)'; return o
    for lm in (16.,17.):
        for nm,f in (('E3',0.),('E3',.5),('E3',1.),('E3',1.5),('E5',0.),('E5',2.)):
            if nm=='E3': th.E3=lambda g,k,x,f=f:f*e3(g,k,x)
            else: at7.FE5[0]=f
            try: q=fit(D,R,xi,start=S,lmin=lm,mini=True,keep=KEEP+LOW['e'],kG=5.,k3=5.,fix=('s','t','pl','c'),full=True,nit=80,sd=SDL)
            finally: th.E3=e3; at7.FE5[0]=1.
            o['runs'].append((lm,nm,f,rms(q),q['p']['A_diag_t_G3'][0],q['conv'])); t+=f" | l>={lm:.0f} {nm} x {f}: rms {rms(q):.1e} gam^6 {q['p']['A_diag_t_G3'][0]:+.3f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
def e5scan(xi):
    """reference fit with E5-E3^2/sqrt2 (computed gam^4 g coefficient minus the exponentiated gam^2 g term) multiplied by f=0,1,2, the prior width of the remainder unchanged; deviations free, and all relations imposed"""
    ld(); r,S=ref(xi); o=dict(xi=xi,runs=[]); t=f"xi={xi:<4}"
    if r['kind']!='e' or xi<2: o['text']=t+' (E5 not used)'; return o
    for f in (0.,1.,2.):
        at7.FE5[0]=f
        try: q=fit(D,R,xi,start=S,nit=60); a=fit(D,R,xi,start=S,nit=60,fix=('s','t','pl','c'))
        finally: at7.FE5[0]=1.
        o['runs'].append((f,q['rt'][0],q['rt'][1],q['chi'],q['ev'],q['conv'],a['chi'],a['ev'],a['conv'])); t+=f" | x {f}: rt={q['rt'][0]:.4f}({q['rt'][1]*1e4:.0f}) chi2 {q['chi']:.1f} lnE {q['ev']:.1f}; AT imposed: chi2 {a['chi']:.1f} lnE {a['ev']:.1f}"
    o['text']=t; return o
# ---------------------------------------------------------------- are the central values of the low-parameter fits compatible with omitted terms of natural size?
def cross(xi):
    """reference fit with the four deviations fixed to the central values of the low-parameter fits (versions '16+','17+','17'): chi2 and the largest pulls of the omitted amplitudes against their priors"""
    ld(); r,S=ref(xi); M={m['xi']:m for m in json.load(open(os.path.join(DATA,'record7/check_minfree.json')))}[xi]; o=dict(xi=xi,ref=(r['chi'],r['ev'],r['n']),runs=[]); t=f"xi={xi:<4} reference {r['chi']:.0f}/{r['n']}"
    q=fit(D,R,xi,start=S,nit=40,fix=('s','t','pl','c')); o['AT']=(q['chi'],q['ev'],q['conv']); t+=f" | AT values: {q['chi']:.0f}"
    for k in ('16+','17+','17'):
        m=M[k]
        if m is None: o['runs'].append((k,float('nan'),0.,False,{})); continue
        xp=r['xp'][0]; v=dict(s=m['xs'][0]-.125,t=4*xp*(m['rt'][0]-1),pl=(m['rp'][0]-1)/(4*xp),c=m['c'][0]-1)
        q=fit(D,R,xi,start=S,nit=40,fix=('s','t','pl','c'),inject={a:(lambda l,b=b:-b) for a,b in v.items()}); o['runs'].append((k,q['chi'],q['ev'],q['conv'],v)); t+=f" | values of {k}: {q['chi']:.0f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
# ---------------------------------------------------------------- prediction of the largest sizes from the smaller ones
def ghost(xi):
    """reference fit to N,L<=20; the numbers of N=22 and L>=22 are predicted: (data-prediction)/error, the error from the posterior of all parameters;  for comparison a polynomial in 1/size through the last six sizes <=20 (no theory)"""
    from predtools import poly,value
    ld(); r,S=ref(xi); q=fit(D,R,xi,start=S,nit=60,ghost=lambda g,n:n>20); T=q['Tc']; f0=float(fval(D,xi,D[(xi,min(n for n in sizes(D,xi) if n*R2>=16))],'diag',T)[0]); rows=[]
    for t,v,e in q['ghost']: X=D if t[0]=='diag' else R; rows.append((*t,v,e,value(D,X,xi,*t,T,f0)-poly(D,X,xi,*t,T,f0) if t[0]!='odd' else float('nan')))
    p=[v/e for *_,v,e,_ in rows]; o=dict(xi=xi,rows=rows,conv=q['conv'],chi=(q['chi'],q['n']),rt=q['rt'],rms=float(np.sqrt(np.mean(np.square(p)))),max=max(p,key=abs))
    q2=fit(D,R,xi,start=S,nit=60,lmin=14.,ghost=lambda g,n:n>20); o['l14']=dict(rows=[(*t,v,e) for t,v,e in q2['ghost']],conv=q2['conv'],chi=(q2['chi'],q2['n']),rt=q2['rt'])      # the same with the sizes 14<=l<16
    o['text']=f"xi={xi:<4} fit chi2 {q['chi']:.1f}/{q['n']}{'' if q['conv'] else '*'} rt={q['rt'][0]:.5f}({q['rt'][1]*1e5:.0f}); pulls: "+' '.join(f"{g}{n}{k}:{v/e:+.2f}({v*1e7:+.0f};{b*1e7:+.0f})" for g,n,k,v,e,b in rows)+f" | rms {o['rms']:.2f} max {o['max']:+.2f} | l>=14: chi2 {q2['chi']:.1f}/{q2['n']}{'' if q2['conv'] else '*'} "+' '.join(f"{g}{n}{k}:{v/e:+.2f}" for g,n,k,v,e in o['l14']['rows']); return o
# ---------------------------------------------------------------- negative control beyond the end point
CVAR={'free':{},'AT':dict(fix=('s','t','pl','c')),'free3':dict(dvs=3.),'AT3':dict(dvs=3.,fix=('s','t','pl','c')),'free14':dict(lmin=14.),'AT14':dict(lmin=14.,fix=('s','t','pl','c')),'free314':dict(dvs=3.,lmin=14.),'AT314':dict(dvs=3.,lmin=14.,fix=('s','t','pl','c'))}      # free3, AT3: prior widths of the V~ term x 3;  14: sizes l>=14
def cstarts(xi):
    if xi>3.6: return [('e',y,g,.29705,G,-.03,-20.,1.8,0.) for y,g,G in ((.1156,.072,.80),(.1165,.09,.78),(.114,.06,.82),(.116,.08,.79),(.118,.05,.79),(.120,.09,.76),(.114,.07,.82),(.117,.10,.80))]
    r0=from_result(json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['ref']); return [(r0[0],r0[1]+a,r0[2]+b,r0[3],r0[4]+c,*r0[5:]) for a,b,c in ((0.,0.,0.),(.004,.02,-.03),(-.004,-.02,.03))]
def cjobs(xi): n=len(cstarts(xi)); return [(xi,v,i) for v in CVAR for i in range(n)]+([(xi,'cut',0)] if xi<3.6 else [])
def cfit(a):
    """one fit of the control: (xi, variant, number of the starting point, or the starting point itself)"""
    from endpoint7 import runaway
    xi,v,i=a; ld(); kw=dict(drop=lambda g,n:n>(18 if g=='row' else 20)) if v=='cut' else CVAR[v]      # cut: the sizes that exist at xi=4.0
    try: b=fit(D,R,xi,start=dict(START)|{xi:i if isinstance(i,tuple) else cstarts(xi)[i]},nit=80,full=True,**kw)
    except Exception: return a,None
    pu=sorted((((t[0]-t[2])/t[3],n) for n,t in b['p'].items() if t[3]>1e-11),key=lambda t:-abs(t[0])); return a,dict(data=sum((t/3e-7)**2 for _,t in b['res']),dual=sum(t*t for t,n in pu if n[:3]=='dv_'),pulls=pu[:6],chi=b['chi'],n=b['n'],ev=b['ev'],conv=b['conv'],rep=b['rep'],Tc=(b['Tc'],b['dTc']),xs=(.125+b['d']['s'][0],b['d']['s'][1]),rt=b['rt'],rp=b['rp'],c=(1+b['d']['c'][0],b['d']['c'][1]),w=(16*b['P'][0]-2,16*b['err'][0]),g=(b['P'][1],b['err'][1]),gam=b['P'][2],run=b['run'],efolds=runaway(b['P']),P=b['P'])
def control(xi,F):
    """unchanged reference fit at a fugacity beyond the end point (xi=4.0; N<=20, L<=18, odd N<=19), and at the last points of the line for comparison: deviations free, and all relations imposed; running couplings at l=20 and number of e-folds until the flow has run away.
    F: results of cfit for all jobs of cjobs(xi).  Several starting points; every different minimum of the free fit (l>=16) is stored"""
    o=dict(xi=xi)
    for nm in CVAR:
        q=[F.get((xi,nm,i)) for i in range(len(cstarts(xi))) if (xi,nm,i) in F]; g=[a for a in q if a]; o[nm]=max(g,key=lambda a:(a['conv'],a['ev'])) if g else None
        if nm=='free':      # different minima: converged, w(20) or g(20) differ by more than .01
            m=[]
            for a in sorted((a for a in g if a['conv']),key=lambda a:-a['ev']):
                for c in m:
                    if abs(a['w'][0]-c['w'][0])<.01 and abs(a['g'][0]-c['g'][0])<.01: c['hits']+=1; break
                else: m.append(dict(a,hits=1))
            o['minima']=m; o['starts']=len(q); o['failed']=len(q)-sum(c['hits'] for c in m)
    if (xi,'cut',0) in F: o['cut']=F[xi,'cut',0]
    for a,b in (('free','AT'),('free3','AT3'),('free14','AT14'),('free314','AT314')):      # a free fit that is worse than the one with the relations imposed has not reached its minimum: start it from there
        o[a+' first']=o[a]['chi'] if o[a] else None
        if o[a] and o[b] and o[b]['chi']<o[a]['chi']+.01:
            ld(); n=cfit((xi,a,('e',th.xp_of('e',o[b]['P'][0]),o[b]['P'][1],o[b]['Tc'][0],*o[b]['P'][2:])))[1]
            if n and n['chi']<o[a]['chi']: o[a]=n
    f=lambda v,n=4:f"{v[0]:.{n}f}({v[1]*10**n:.0f})"; h=lambda a,b:f"x_s={f(a['xs'])} x_t/4x_p={f(a['rt'],3)} 4x_p*x_plaq={f(a['rp'],3)} c={f(a['c'],3)} chi2={a['chi']:.1f}/{a['n']}{'' if a['conv'] else '*'} w(20)={f(a['w'])} g(20)={f(a['g'])} runaway after {a['efolds']} e-folds | imposed: chi2={b['chi']:.1f}/{b['n']}{'' if b['conv'] else '*'} w(20)={f(b['w'])} g(20)={f(b['g'])} runaway after {b['efolds']} e-folds"
    o['text']=f"xi={xi:<4} deviations free: {h(o['free'],o['AT'])} | V~ widths x 3: {h(o['free3'],o['AT3'])} | l>=14: free {f(o['free14']['rt'],3)} {o['free14']['chi']:.0f}/{o['free14']['n']}{'' if o['free14']['conv'] else '*'}, imposed {o['AT14']['chi']:.0f}{'' if o['AT14']['conv'] else '*'} | l>=14, V~ x 3: free {f(o['free314']['rt'],3)} {o['free314']['chi']:.0f}/{o['free314']['n']}{'' if o['free314']['conv'] else '*'}, imposed {o['AT314']['chi']:.0f}{'' if o['AT314']['conv'] else '*'} | minima from {o['starts']} starts: "+'; '.join(f"{c['hits']}x chi2={c['chi']:.1f} lnE={c['ev']:.1f} w={c['w'][0]:+.3f} x_s={f(c['xs'])} rt={f(c['rt'],3)} rp={f(c['rp'],3)} c={f(c['c'],3)}" for c in o['minima']); return o
# ---------------------------------------------------------------- size of the omitted terms in the reference fit
def natural(xi):
    """omitted terms in the reference fit: largest |amplitude-mean|/prior width, and largest contribution to a level at the largest diagonal and row sizes"""
    ld(); r,S=ref(xi); q=fit(D,R,xi,start=S,full=True); xr=S[xi][1]; P=q['P']; kind=q['kind']; om=dict(kG=2.,s=.3,k3=1.,l0=L0(xi),mini=False,keep=(),s4=.3,extra=(),high=1.,use=OPT['use'],pw=(8,10)); pu=[];co=[]
    for n,(v,e,m,w) in q['p'].items():
        if n[:2] in ('A_','E_') and w>1e-9: pu.append((abs(v-m)/w,n))
    for g,l,n0 in (('diag',max(sizes(D,xi))*R2,max(sizes(D,xi))),('row',float(max(sizes(R,xi))),max(sizes(R,xi)))):
        v=flow(kind,[P[0],P[1],P[2],P[3],P[4]/LREF**2,P[5]/LREF**2,P[6]],[math.log(l/LREF)])[0]; G=v[2]
        for k in LV+('c',):
            for nm,vl,mean,w in nuis(kind,g,k,l,v,G,xr,om): a=q['p'][f'A_{"" if nm in SHARED else g+"_"}{k}_{nm}'][0]; co.append((abs(a*vl)/(12 if k=='c' else 1),g,n0,k,nm))
    pu.sort(reverse=True); co.sort(reverse=True); o=dict(xi=xi,chi=q['chi'],pull=pu[:5],contr=co[:5],npull=len(pu),above2=sum(a>2 for a,_ in pu)); o['text']=f"xi={xi:<4} {len(pu)} amplitudes, largest |a-mean|/width: "+' '.join(f'{b}:{a:.1f}' for a,b in pu[:3])+' | largest contributions at the largest sizes: '+' '.join(f'{g}{n}{k}_{m}:{a:.1e}' for a,g,n,k,m in co[:4]); return o
if __name__=='__main__':
    f=globals()[sys.argv[1]]; XI=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else XALL; O=[]
    with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 4) as P:
        if f is control:
            XI=[3.2,3.4,3.5,4.0] if XI is XALL else XI; F=dict(P.imap_unordered(cfit,[j for x in XI for j in cjobs(x)])); O=[control(x,F) for x in XI]; print('\n'.join(s['text'] for s in O)); sys.exit()
        for s in P.imap(f,XI): print(s['text'],flush=True); O.append(s)
    if len(XI)==len(XALL): json.dump(O,open(os.path.join(DATA,f'record7/check_{sys.argv[1]}.json'),'w'))
