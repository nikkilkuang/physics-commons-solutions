"""Checks that go with at4.py.   usage: checks4.py {raw|slopes|light|minimal|minfree|wrongmin|wrong|inject|evidence|minima|e3scan|cross|natural} [xi,xi,...|all] [nproc]   -> data/record4/check_<name>.json (and a readable line per fugacity on stdout)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import at4
from at4 import *
from record4 import from_result
from multiprocessing import Pool
XALL=(.02,.05,.1,.15,.2,.3,.4,.6,.8,1.0,1.4,1.8,2.2,2.6,3.0,3.2)
D=R=None; KEEP=('gam','bT','bW','g12','go','c3','eps')
def ld():
    global D,R
    if D is None: D=load_diag(); R=load_row()
def ref(xi):
    r=json.load(open(os.path.join(DATA,f'record4/xi_{xi:g}.json')))['ref']; S=dict(START); S[xi]=from_result(r); return r,S
LOW={'m':('bg3','s:g3','s:g4'),'e':('g3','s:G2','s:Gg','p:G3','t:G3','pl:G3','c:G3')}
# lowest terms that are not computed.  KT side: spin-4 current x g^3 (all levels), g^3 and g^4 of sigma;  Potts side: gam^6 of p,t,pl,c, gam^4 and gam^2 g of sigma, gam^3 of the row splitting ('g3', together with g^3 of sigma)
npar=lambda q:sum(1 for v in q['p'].values() if v[3]>1e-4)      # amplitudes switched off (prior width x 1e-9) are not counted
rms=lambda q:float(np.sqrt(np.mean([v*v for _,v in q['res']])))
# ---------------------------------------------------------------- raw values at T_c, largest sizes; no extrapolation
def raw(xi):
    ld(); r,_=ref(xi); T=r['Tc']; o=dict(xi=xi)
    for g,X,O in (('diag',D,DIA),('row',R,ROW)):
        n=max(sizes(X,xi)); q={k:float(val(X[(xi,n)],O[k],T)[0]) for k in ('s','p','t','pl')}
        if g=='diag': q['s2']=float(val(X[(xi,n)],lambda d:d['sg'][1],T)[0])
        else: q['split']=2*float(val(X[(xi,n)],O['sp'],T)[0])
        q.update(n=n,rt=q['t']/4/q['p'],rp=4*q['p']*q['pl']); o[g]=q
    for g,X,K in (('diag',D,12),('row',R,6)): ns=sizes(X,xi)[-2:]; f=[fval(D,xi,X[(xi,n)],g,T)[0] for n in ns]; o[g]['c']=float((f[0]-f[1])*K/np.pi/(1/ns[0]**2-1/ns[1]**2))
    o['text']=f"xi={xi:<4} "+' | '.join(f"{g} {q['n']}: x_s={q['s']:.5f} x_p={q['p']:.5f} x_t={q['t']:.5f} x_pl={q['pl']:.5f} x_t/4x_p={q['rt']:.4f} 4x_p*x_pl={q['rp']:.4f} c={q['c']:.4f}" for g,q in ((g,o[g]) for g in ('diag','row'))); return o
# ---------------------------------------------------------------- exponents-only fit: no structure constants, no flow, no relation between levels, geometries or amplitudes
def light1(xi,lmin,amp,l0,lev=('s','p','t','pl','c','s2'),sd=3e-7):
    """every level in every geometry: x + sum_w A_w l^-w with independent amplitudes (prior: amp*l0^w for w>=1, amp for w<1; sigma: 0.3 of it, c: 12 times);  x common to both geometries;  T_c free"""
    ld(); r,_=ref(xi); T=r['Tc']; xp=r['xp'][0]; W=[2*xp,4*xp,6*xp,2.,2+2*xp,4.,6.]+[w for w in (16*xp-2,1/xp-2,xp+1/xp-2+xp,2*(1/xp-2),2*(16*xp-2)) if .05<w<5.5]; W=sorted(set(round(w,4) for w in W)); rows=[];y=[]; pr={'T':1e-2,'f':1.,**{'x_'+k:3. for k in lev}}; f0=None
    for g,X,O in (('diag',D,DIA),('row',R,ROW)):
        for n in sizes(X,xi):
            l=n*R2 if g=='diag' else float(n)
            if l<lmin: continue
            for k in lev:
                if k=='s2' and g=='row': continue
                a={}
                if k=='c':
                    v=fval(D,xi,X[(xi,n)],g,T)[0]; K=(12 if g=='diag' else 6)*n*n/np.pi
                    if f0 is None: f0=v
                    v=(v-f0)*K; dv=0.; a['f']=K
                else: v,dv=val(X[(xi,n)],(lambda d:d['sg'][1]) if k=='s2' else O[k],T)
                a['x_'+k]=1.; a['T']=dv
                for w in W: q=f'{g}{k}{w}'; a[q]=l**-w; pr[q]=amp*(12 if k=='c' else 1)*(l0**w if w>=1 else 1.)*(.3 if k=='s' else 1.)
                rows.append(a); y.append(v)
    names=sorted(pr); ix={n:i for i,n in enumerate(names)}; A=np.zeros((len(y),len(names)))
    for i,a in enumerate(rows):
        for n,v in a.items(): A[i,ix[n]]=v
    sg=np.array([pr[n] for n in names]); Q=np.vstack([A*sg/sd,np.eye(len(names))]); q=np.r_[np.array(y)/sd,np.zeros(len(names))]; U,sv,Vt=np.linalg.svd(Q,full_matrices=False); z=Vt.T@((U.T@q)/sv); C=((Vt.T/sv**2)@Vt)*np.outer(sg,sg); p=sg*z
    chi=float(((Q@z-q)**2).sum()); ev=float(-.5*chi-np.log(sv).sum()); e=lambda n:float(C[ix[n],ix[n]]**.5); o={k:(float(p[ix['x_'+k]]),e('x_'+k)) for k in lev}; o['Tc']=(float(T-p[ix['T']]),e('T')); i,j=ix['x_t'],ix['x_p']; rt=o['t'][0]/4/o['p'][0]; o['rt']=(rt,rt*float(np.sqrt(C[i,i]/o['t'][0]**2+C[j,j]/o['p'][0]**2-2*C[i,j]/o['t'][0]/o['p'][0])))
    return ev,chi,len(y),len(names),o
def light(xi):
    """prior scale from the evidence; error = posterior and largest shift among all prior choices whose log-evidence is within 10 of the best one, for lmin=14 and 11"""
    T=[(light1(xi,lm,a,l0),lm,a,l0) for lm in (11.,14.) for a in (.01,.03,.1,.3,1.) for l0 in (3.,4.,5.)]; b=max((t for t in T if t[1]==14.),key=lambda t:t[0][0]); o=b[0][4]; oth=[t[0][4] for lm in (11.,14.) for t in T if t[1]==lm and t[0][0]>max(s[0][0] for s in T if s[1]==lm)-10]
    r=dict(xi=xi,amp=b[2],l0=b[3],chi=b[0][1],n=b[0][2],npar=b[0][3],**{k:(o[k][0],float(np.hypot(o[k][1],max(abs(q[k][0]-o[k][0]) for q in oth)))) for k in o}); g=lambda k,n=4:f"{r[k][0]:.{n}f}({r[k][1]*10**n:.0f})"
    r['text']=f"xi={xi:<4} amp={b[2]} l0={b[3]}: x_s={g('s')} x_p={g('p')} x_t={g('t')} x_pl={g('pl')} x_s'={g('s2')} c={g('c')} x_t/4x_p={g('rt')} chi2={r['chi']:.0f}/{r['n']} ({r['npar']} parameters)"; return r
# ---------------------------------------------------------------- fits without any free higher-order amplitude: what the computed terms alone achieve;  all AT relations imposed
def minimal(xi):
    ld(); r,S=ref(xi); o=dict(xi=xi); t=f'xi={xi:<4}'
    for ex in ('','+'):      # '+': with the lowest omitted terms (LOW), priors five times wider than usual
        kw=dict(keep=KEEP+LOW[r['kind']],kG=5.,k3=5.) if ex else dict(keep=KEEP)
        for lm in (14.,17.):
            try: q=fit(D,R,xi,start=S,lmin=lm,mini=True,fix=('s','t','pl','c'),full=True,nit=60,**kw); e={}
            except Exception: o[f'{lm:.0f}{ex}']=None; t+=f' | lmin={lm:.0f}{ex}: failed'; continue
            for (g,n,k),v in q['res']: e.setdefault(k,[]).append(v)
            o[f'{lm:.0f}{ex}']=dict(P=q['P'],kind=q['kind'],rms=rms(q),max=max(abs(v) for _,v in q['res']),n=q['n'],npar=npar(q),xp=q['xp'][0],Tc=q['Tc'],conv=q['conv'],lev={k:float(np.sqrt(np.mean(np.square(v)))) for k,v in e.items()},b=q['b'],low={n:q['p'][n][:2] for n in ('E_g3','A_s_g3','A_s_g4')}); m=o[f'{lm:.0f}{ex}']
            t+=f" | lmin={lm:.0f}{ex}: rms {m['rms']:.1e} max {m['max']:.0e}, {m['n']} data, {m['npar']} parameters, x_p={m['xp']:.5f} Tc={m['Tc']:.6f}{'' if m['conv'] else ' NOCONV'}"
    o['text']=t; return o
def minfree(xi):
    """the same fits with the four deviations from the AT relations free: plain least squares (the assumed error 3e-7 of the data is far below the residuals, so that no prior has any influence); errors from the scatter: posterior error x rms residual x sqrt(n/(n-p)) / 3e-7.
    '+': additionally the lowest terms that are not computed"""
    ld(); r,S0=ref(xi); o=dict(xi=xi); t=f'xi={xi:<4}'
    for ex in ('','+'):
        kw=dict(keep=KEEP+LOW[r['kind']],kG=5.,k3=5.) if ex else dict(keep=KEEP)
        for lm in (11.,14.,17.):
            try: q=fit(D,R,xi,start=S0,lmin=lm,mini=True,full=True,nit=60,**kw)
            except Exception as e: o[f'{lm:.0f}{ex}']=None; t+=f' | lmin={lm:.0f}{ex}: failed'; continue
            p=npar(q); f=rms(q)*math.sqrt(q['n']/max(q['n']-p,1))/3e-7; h=lambda v,c=0.:(v[0]+c,v[1]*f)
            o[f'{lm:.0f}{ex}']=m=dict(rms=rms(q),scale=f,n=q['n'],npar=p,conv=q['conv'],xs=h(q['d']['s'],.125),rt=h(q['rt']),rp=h(q['rp']),c=h(q['d']['c'],1.),xp=h(q['xp']),Tc=(q['Tc'],q['dTc']*f),P=q['P'],b={k:h(v) for k,v in q['b'].items()}); g=lambda v,n:f'{v[0]:.{n}f}({v[1]*10**n:.0f})'
            t+=f" | lmin={lm:.0f}{ex}: {m['n']} data {p} parameters rms {m['rms']:.1e} x_s={g(m['xs'],5)} rt={g(m['rt'],5)} rp={g(m['rp'],5)} c={g(m['c'],5)}{'' if m['conv'] else ' NOCONV'}"
    o['text']=t; return o
# ---------------------------------------------------------------- wrong theories with the same freedom
def patch(n):
    s=th.Sj; d=th.Dv; b=at4.beta; e3=th.E3
    if n=='S=0': th.Sj=lambda g,k,x:0.
    if n=='S->-S': th.Sj=lambda g,k,x:-s(g,k,x)
    if n=='S->2S': th.Sj=lambda g,k,x:2*s(g,k,x)
    if n=='S row<->diag': th.Sj=lambda g,k,x:s('row' if g=='diag' else 'diag',k,x)
    if n=='D=0': th.Dv=lambda k,w:0.
    if n=='kappa=-1': at4.beta=lambda kind,v,k5=0.:tuple(x+(.5*v[1]**3 if i==1 else 0.) for i,x in enumerate(b(kind,v,k5)))
    if n=='no E3': th.E3=lambda g,k,x:0.
    def undo(): th.Sj=s; th.Dv=d; at4.beta=b; th.E3=e3
    kw={}
    if n=='no V,O x T^2': kw=dict(opt=dict(bx=False))
    if n=='no (1,2)': kw=dict(opt=dict(x12=False),fixg=('g12',))
    if n=='no dim 6': kw=dict(w6s=0.)
    return undo,kw
WR=('S=0','S->-S','S->2S','S row<->diag','D=0','kappa=-1','no E3','no V,O x T^2','no (1,2)','no dim 6')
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
    ld(); r,S=ref(xi); K=dict(start=S,lmin=14.,mini=True,keep=KEEP+LOW[r['kind']],kG=5.,k3=5.,fix=('s','t','pl','c'),full=True,nit=40); q=fit(D,R,xi,**K); o=dict(xi=xi,ref=rms(q),npar=npar(q),n=q['n']); t=f"xi={xi:<4} rms {rms(q):.1e}"
    for n in WR:
        u,kw=patch(n)
        try: o[n]=rms(fit(D,R,xi,**K,**kw))
        except Exception: o[n]=float('nan')
        finally: u()
        t+=f" | {n}: {o[n]:.1e}"
    for n,f in (('x_t=1.01*4x_p',dict(t=lambda l,x=4*r['xp'][0]:-.01*x)),('x_s=.126',dict(s=lambda l:-.001)),('c=1.01',dict(c=lambda l:-.01))): o[n]=rms(fit(D,R,xi,inject=f,**K)); t+=f" | {n}: {o[n]:.1e}"      # the data are shifted by the opposite amount
    o['text']=t; return o
# ---------------------------------------------------------------- injected violations: constant and slowly decaying
def inject(xi):
    ld(); r,S=ref(xi); o=dict(xi=xi,ref=(r['chi'],r['n'])); t=f'xi={xi:<4}'
    for k,e in (('s',.001),('t',.01),('c',.01)):
        for pw in (0.,.3): q=fit(D,R,xi,start=S,inject={k:(lambda l,e=e,pw=pw:e*(l/LREF)**-pw)},nit=40); o[f'{k}{pw}']=(q['d'][k][0]-r['d'][k][0],q['d'][k][1],q['chi'],q['conv'],e); t+=f" | {k}+{e}*(l/20)^-{pw}: delta={q['d'][k][0]-r['d'][k][0]:+.5f}({q['d'][k][1]*1e5:.0f}), chi2 {r['chi']:.0f}->{q['chi']:.0f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
# ---------------------------------------------------------------- which prior widths do the data prefer?
EV=((.3,4.,2.),(.1,4.,2.),(1.,4.,2.),(.3,3.,2.),(.3,5.,2.),(.3,6.,2.),(.3,4.,1.),(.3,4.,4.),(.1,5.,2.),(.1,6.,2.),(.1,5.,1.),(.1,6.,1.),(.3,5.,1.),(.1,4.,1.),(.03,5.,2.))
def evidence(xi):
    """log-evidence of the reference fit (deviations free) for several prior widths (s,l0,kG)"""
    ld(); r,S=ref(xi); o=dict(xi=xi,ev=[])
    for s_,l0,kG in EV: q=fit(D,R,xi,start=S,s=s_,l0=l0,kG=kG,nit=40); o['ev'].append((s_,l0,kG,q['ev'],q['chi'],q['conv'],q['rt'][0],q['rt'][1]))
    o['text']=f'xi={xi:<4} '+' | '.join(f"({a[0]},{a[1]:.0f},{a[2]:.0f}): {a[3]:.1f}{'' if a[5] else '*'}" for a in o['ev']); return o
# ---------------------------------------------------------------- thermal exponent from exact temperature derivatives
def slopes(xi):
    ld(); r,_=ref(xi); T=r['Tc']; xp=r['xp'][0]; xt=4*xp+r['d']['t'][0]; res=[]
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
    """low-parameter fit (all relations imposed) with E3 multiplied by f: rms residual and the free gam^6 amplitude of the energy level in the diagonal geometry"""
    ld(); r,S=ref(xi); o=dict(xi=xi,natural=max(.01,abs(th.E4('diag','t',r['xp'][0]))),runs=[]); t=f"xi={xi:<4} E3(diag,t)={th.E3('diag','t',r['xp'][0]):.3f}, natural gam^6 {o['natural']:.3f}"; e3=th.E3
    if r['kind']!='e': o['text']=t+' (KT side: not used)'; return o
    for lm in (14.,17.):
        for f in (0.,.5,1.,1.5):
            th.E3=lambda g,k,x,f=f:f*e3(g,k,x)
            try: q=fit(D,R,xi,start=S,lmin=lm,mini=True,keep=KEEP+LOW['e'],kG=5.,k3=5.,fix=('s','t','pl','c'),full=True,nit=40)
            finally: th.E3=e3
            o['runs'].append((lm,f,rms(q),q['p']['A_diag_t_G3'][0],q['conv'])); t+=f" | l>={lm:.0f} f={f}: rms {rms(q):.1e} gam^6 {q['p']['A_diag_t_G3'][0]:+.3f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
# ---------------------------------------------------------------- are the central values of the low-parameter fits compatible with omitted terms of natural size?
def cross(xi):
    """reference fit with the four deviations fixed to the central values of the low-parameter fits (versions '14+','17+','17'): chi2 and the largest pulls of the omitted amplitudes against their priors"""
    ld(); r,S=ref(xi); M={m['xi']:m for m in json.load(open(os.path.join(DATA,'record4/check_minfree.json')))}[xi]; o=dict(xi=xi,ref=(r['chi'],r['ev'],r['n']),runs=[]); t=f"xi={xi:<4} reference {r['chi']:.0f}/{r['n']}"
    q=fit(D,R,xi,start=S,nit=40,fix=('s','t','pl','c')); o['AT']=(q['chi'],q['ev'],q['conv']); t+=f" | AT values: {q['chi']:.0f}"
    for k in ('14+','17+','17'):
        m=M[k]
        if m is None: o['runs'].append((k,float('nan'),0.,False,{})); continue
        xp=r['xp'][0]; v=dict(s=m['xs'][0]-.125,t=4*xp*(m['rt'][0]-1),pl=(m['rp'][0]-1)/(4*xp),c=m['c'][0]-1)
        q=fit(D,R,xi,start=S,nit=40,fix=('s','t','pl','c'),inject={a:(lambda l,b=b:-b) for a,b in v.items()}); o['runs'].append((k,q['chi'],q['ev'],q['conv'],v)); t+=f" | values of {k}: {q['chi']:.0f}{'' if q['conv'] else '*'}"
    o['text']=t; return o
# ---------------------------------------------------------------- size of the omitted terms in the reference fit
def natural(xi):
    """omitted terms in the reference fit: largest |amplitude-mean|/prior width, and largest contribution to a level at the largest diagonal and row sizes"""
    ld(); r,S=ref(xi); q=fit(D,R,xi,start=S,full=True); xr=S[xi][1]; P=q['P']; kind=q['kind']; om=dict(kG=2.,s=.3,k3=1.,l0=4.,mini=False,keep=(),s4=.3,extra=()); pu=[];co=[]
    for n,(v,e,m,w) in q['p'].items():
        if n[:2] in ('A_','E_') and w>1e-9: pu.append((abs(v-m)/w,n))
    for g,l,n0 in (('diag',max(sizes(D,xi))*R2,max(sizes(D,xi))),('row',float(max(sizes(R,xi))),max(sizes(R,xi)))):
        v=flow(kind,[P[0],P[1],0.,P[3],P[4]/LREF**2,P[5]/LREF**2,P[6]],[math.log(l/LREF)],gam=P[2])[0]; G=P[2]*math.exp(v[2])
        for k in LV+('c',):
            for nm,vl,mean,w in nuis(kind,g,k,l,v,G,xr,om): a=q['p'][f'A_{"" if nm in SHARED else g+"_"}{k}_{nm}'][0]; co.append((abs(a*vl)/(12 if k=='c' else 1),g,n0,k,nm))
    pu.sort(reverse=True); co.sort(reverse=True); o=dict(xi=xi,chi=q['chi'],pull=pu[:5],contr=co[:5],npull=len(pu),above2=sum(a>2 for a,_ in pu)); o['text']=f"xi={xi:<4} {len(pu)} amplitudes, largest |a-mean|/width: "+' '.join(f'{b}:{a:.1f}' for a,b in pu[:3])+' | largest contributions at the largest sizes: '+' '.join(f'{g}{n}{k}_{m}:{a:.1e}' for a,g,n,k,m in co[:4]); return o
if __name__=='__main__':
    f=globals()[sys.argv[1]]; XI=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='all' else XALL; O=[]
    with Pool(int(sys.argv[3]) if len(sys.argv)>3 else 4) as P:
        for s in P.imap(f,XI): print(s['text'],flush=True); O.append(s)
    if len(XI)==len(XALL): json.dump(O,open(os.path.join(DATA,f'record4/check_{sys.argv[1]}.json'),'w'))
