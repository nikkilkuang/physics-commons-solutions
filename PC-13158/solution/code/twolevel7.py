"""Avoided crossing of the energy level and the marginal-operator level next to it (close-packed end of the line).
Both levels belong to the same symmetry sector (diagonal: A1[0], A1[1]; row: p0[1], p0[2]).  At the KT point they are members of one SU(2) multiplet, so their distance vanishes there up to lattice corrections;
for xi=.001 and .005 it is so small at the available sizes that the lower level is not the energy level but a mixture of both.
Two-level model at every size:   E1,E2 = (E_t+E_m)/2 -+ sqrt(delta^2+4M^2)/2,   delta=E_m-E_t,   M: matrix element of the operators that couple the two states.
  delta_g(l,xi) = [D1(l) c + D2(l) c^2 + D3(l) c^3](1+r_g 100/l^2) + u_g .01 (20/l) + v_g .01 (20/l)^2,   c=(1/x_p-2)^2: distance from the KT separatrix (common to both geometries), u,v: lattice corrections of each geometry g
  M_g(l,xi)     = (A_g + B_g ln(l/20)) l^-2 (1+mu (1/x_p-2))
fitted to the measured distances E2-E1 of all sizes l>=11 at xi=.001,.005,.02,.05 (tolerance 1 %).  Result: the mixing angle at every size, hence the energy level E_t=E1+S, S=(E2-E1)(1-cos psi)/2.  No relation of the Ashkin-Teller line is used for x_t; x_p (from the fits without the energy level) only labels the curves.
Stored: S=E_t-E1, distance of the energy level from the lowest level of the sector.  Error quoted: posterior error and largest difference to the variations of the model (V), in quadrature.  xi=.1: M extrapolated.
For the fits (at7.py) the error is stored as 'modes': functions of the size, common to both geometries, whose sum of squares is the covariance of S (posterior covariance of the model parameters + the differences of all variations, added in quadrature), reduced to the leading singular vectors.
Independent check: temperature derivatives.  By the theorem of Hellmann and Feynman (dE1/dT-dE2/dT)/(dx_p/dT) = a cos(psi) - c sin(psi) with cos(psi)=delta/(E2-E1), sin(psi)=2M/(E2-E1) and a, c slowly varying; psi is taken from the distances, a (4 parameters) and c (3) are fitted.
-> data/twolevel.json, data/record7/twolevel.txt"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,numpy as np
from atdata import DATA
from scipy.optimize import least_squares
R2=2**.5; XP={.001:.4847,.005:.4661,.02:.43336,.05:.39776,.1:.36188}; TC={.001:.659641,.005:.658611,.02:.654776,.05:.647243,.1:.635078}; TWO=(.001,.005)
def load(XI,lmin):
    """(xi, geometry, size, l, E2-E1, (dE1-dE2)/dx_p, E1) at T_c"""
    o=[]
    for x in XI:
        for g in 'dr':
            for n in range(8,26,2):
                f=os.path.join(DATA,f'tc/d{n}_{x:g}.jsonl' if g=='d' else f'tc_lev/r{n}_{x:g}.jsonl')
                if not os.path.exists(f) or os.path.getsize(f)==0: continue
                d=json.loads(open(f).readline()); E,dE=(d['A1'],d['dA1']) if g=='d' else (d['p0'][1:3],d['dp0'][1:3]); dp=(d['dB1'] if g=='d' else d['dp0'])[0]; l=n*R2 if g=='d' else float(n); dT=TC[x]-d['T']
                if l>=lmin: o.append((x,g,n,l,E[1]-E[0]+(dE[1]-dE[0])*dT,(dE[0]-dE[1])/dp,E[0]+dE[0]*dT))
    return o
def run(XI=(.001,.005,.02,.05),lmin=11.,tol=.01,deriv=False,cub=True,m2=False,sepD=False,nu=False,half=False,mu=True,dtol=.03,xp={}):
    """one version of the model; deriv: temperature derivatives fitted as well"""
    data=load(XI,lmin); P={}; X=XP|xp
    def add(n,s,w): P[n]=(s,w)      # starting value, width of the prior (mean 0)
    for n,s,w in (('D10',1.,10.),('D11',.7,3.),('D12',0.,3.),('D20',-2.,10.),('D21',0.,5.)): add(n,s,w)
    if cub: add('D30',0.,10.); add('D31',0.,5.)
    if max(XI)>.05: add('D40',0.,10.); add('D41',0.,5.)
    if half: add('Dh0',0.,3.); add('Dh1',0.,3.)
    for g in 'dr':
        add('r'+g,0.,.5); add('u'+g,0.,1.); add('v'+g,0.,1.); add('A'+g,2.5 if g=='d' else .15,10.); add('B'+g,-.7,10.)
        if m2: add('C'+g,0.,3.)
        if sepD: add('D11'+g,0.,.3)
    if mu: add('mu',0.,1.)
    if nu: add('nu',0.,1.)
    if deriv:
        for n,s in (('a0',1.3),('a1',0.),('a2',0.),('a3',0.),('c0',2.3),('c1',0.),('c2',0.)): add(n,s,3.)
    N=list(P); p0=np.array([P[n][0] for n in N]); ww=np.array([P[n][1] for n in N])
    def model(p,x,g,l):
        q=dict(zip(N,p)); L=math.log(l/20); w=1/X[x]-2; c=w*w*(1+q.get('nu',0.)*w); D1=q['D10']+q['D11']*L+q['D12']*L*L+q.get('D11'+g,0.)*L; D2=q['D20']+q['D21']*L; D3=q.get('D30',0.)+q.get('D31',0.)*L
        de=(D1*c+(q.get('Dh0',0.)+q.get('Dh1',0.)*L)*w**3+D2*c*c+D3*c**3+(q.get('D40',0.)+q.get('D41',0.)*L)*c**4)*(1+q['r'+g]*100/l**2)+q['u'+g]*(20/l)*1e-2+q['v'+g]*(20/l)**2*1e-2; M=(q['A'+g]+q['B'+g]*L+q.get('C'+g,0.)*L*L)/l**2*(1+q.get('mu',0.)*w); return de,M,q,L,w
    def res(p):
        r=[]
        for x,g,n,l,G,dd,_ in data:
            de,M,q,L,w=model(p,x,g,l); H=math.sqrt(de*de+4*M*M); r.append((H-G)/(tol*G+1e-5))
            if deriv: r.append(((q['a0']+q['a1']*L+q['a2']*w+q['a3']*w*w)*de/H-(q['c0']+q['c1']*L+q['c2']*w)*2*M/H-dd)/dtol)
        return np.r_[r,p/ww]
    best=None; iA,iu=N.index('Ar'),N.index('ud')
    for Ar in (.15,-.3,1.):
        for u in (0.,.4):
            p=p0.copy(); p[iA]=Ar; p[iu]=u; s=least_squares(res,p,max_nfev=300)
            if best is None or s.cost<best.cost: best=s
    p=best.x; cov=np.linalg.pinv(best.jac.T@best.jac); r=res(p)[:-len(N)]; out={}
    for x,g,n,l,G,dd,E1 in data:
        de,M,_,L,w=model(p,x,g,l); SH=lambda v:G*(1-v[0]/math.hypot(v[0],2*v[1]))/2; j=np.array([(SH(model(p+h,x,g,l))-SH(model(p-h,x,g,l)))/2e-5 for h in np.eye(len(N))*1e-5]); out[x,g,n]=dict(de=de,M=M,S=SH((de,M)),e=float(np.sqrt(j@cov@j)),gap=G,E1=E1,dd=dd,L=L,w=w,j=j)
    return dict(chi=float(r@r),n=len(r),npar=len(N),p=dict(zip(N,p)),e=dict(zip(N,np.sqrt(np.diag(cov)))),out=out,cov=cov)
V={'temperature derivatives fitted too':dict(deriv=True),'xi<=.02 only':dict(XI=(.001,.005,.02),cub=False),'xi<=.02 only, derivatives':dict(XI=(.001,.005,.02),cub=False,deriv=True),'M quadratic in ln l':dict(m2=True),'M quadratic, derivatives':dict(m2=True,deriv=True),'D1 per geometry':dict(sepD=True),'c(1+nu w)':dict(nu=True),
   'c^1.5 term':dict(half=True),'c^1.5 term, derivatives':dict(half=True,deriv=True),'M independent of xi':dict(mu=False),'x_p(.001)+.0004':dict(xp={.001:.4851}),'x_p(.001)-.0004':dict(xp={.001:.4843}),'x_p(.005)+.0002':dict(xp={.005:.4663}),'x_p(.005)-.0002':dict(xp={.005:.4659})}
def check(b):
    """temperature derivatives against psi of the fit to the distances"""
    K=list(b['out']); A=[];y=[]
    for k in K: q=b['out'][k]; H=math.sqrt(q['de']**2+4*q['M']**2); c,s=q['de']/H,2*q['M']/H; A.append([c,c*q['L'],c*q['w'],c*q['w']**2,-s,-s*q['L'],-s*q['w']]); y.append(q['dd'])
    A=np.array(A); y=np.array(y); z=np.linalg.lstsq(A,y,rcond=None)[0]; r=y-A@z; return dict(rms=float(np.sqrt(np.mean(r*r))),max=float(max(abs(r))),n=len(y),coef=[float(v) for v in z],lo=float(y.min()),hi=float(y.max()),model={k:float(v) for k,v in zip(K,A@z)})
if __name__=='__main__':
    b=run(); R={k:run(**a) for k,a in V.items()}; ch=check(b); T={}; o=open(os.path.join(DATA,'record7/twolevel.txt'),'w'); pr=lambda *s:(print(*s),print(*s,file=o))
    dev=[abs(math.hypot(q['de'],2*q['M'])/q['gap']-1) for q in b['out'].values()]
    pr(f"{b['n']} distances (.{min(q['gap'] for q in b['out'].values())*1e4:04.0f}...{max(q['gap'] for q in b['out'].values()):.4f}), {b['npar']} parameters: rms relative difference {np.sqrt(np.mean(np.square(dev))):.4f}, largest {max(dev):.4f}"); pr('parameters: '+' '.join(f"{n}={v:.2f}({b['e'][n]:.2f})" for n,v in b['p'].items()))
    pr(f"check with the temperature derivatives (not fitted): {ch['n']} values between {ch['lo']:.2f} and {ch['hi']:.2f}, 7 parameters: rms difference {ch['rms']:.3f}, largest {ch['max']:.3f}")
    for k,q in b['out'].items():
        v={n:r['out'][k]['S'] for n,r in R.items() if k in r['out']}; far=max(v,key=lambda n:abs(v[n]-q['S'])); e=math.hypot(q['e'],abs(v[far]-q['S'])); T[f'{k[0]:g} {k[1]} {k[2]}']=dict(S=q['S'],err=e,post=q['e'],cos=q['de']/math.hypot(q['de'],2*q['M']),delta=q['de'],M=q['M'],gap=q['gap'],E1=q['E1'],alt=v,dd=q['dd'],ddmodel=ch['model'][k])
        pr(f"xi={k[0]:<5} {'diag' if k[1]=='d' else 'row '} {k[2]:2d}: E2-E1={q['gap']:.5f} cos={q['de']/math.hypot(q['de'],2*q['M']):+.3f} M={q['M']:+.5f} S=E_t-E1={q['S']*1e5:.1f}({q['e']*1e5:.1f};{e*1e5:.1f})e-5 | derivative {q['dd']:+.3f}, from psi {ch['model'][k]:+.3f} | largest variation: {far}")
    for x,g,n,l,G,dd,E1 in load((.1,),11.):      # xi=.1: delta is large; M is taken from the fit (its dependence on xi is linear in 1/x_p-2), 30 % of the shift are added to the error
        w=1/XP[x]-2; f=lambda p:(p['A'+g]+p['B'+g]*math.log(l/20)+p.get('C'+g,0.)*math.log(l/20)**2)/l**2*(1+p.get('mu',0.)*w); SM=lambda M:G*(1-math.sqrt(1-(2*M/G)**2))/2; v={k:SM(f(r['p'])) for k,r in R.items()}; S=SM(f(b['p'])); e=math.hypot(.3*S,max(abs(a-S) for a in v.values())); T[f'{x:g} {g} {n}']=dict(S=S,err=e,cos=math.sqrt(1-(2*f(b['p'])/G)**2),M=f(b['p']),gap=G,E1=E1,alt=v)
        pr(f"xi={x:<5} {'diag' if g=='d' else 'row '} {n:2d}: E2-E1={G:.5f} M={f(b['p']):+.5f} S=E_t-E1={S*1e5:.1f}({e*1e5:.1f})e-5  (M extrapolated)")
    MX={}
    for x in TWO+(.02,.05,.1):      # error modes, one set per fugacity
        K=[k for k in T if float(k.split()[0])==x and int(k.split()[2])*(R2 if k.split()[1]=='d' else 1)>=13.9]; key=lambda k:(float(k.split()[0]),k.split()[1],int(k.split()[2])); cols=[[T[k]['alt'][n]-T[k]['S'] if n in T[k]['alt'] else 0. for k in K] for n in R]
        if x in (.1,): cols.append([.3*T[k]['S'] for k in K])
        else: q=np.linalg.cholesky(b['cov']+1e-14*np.diag(np.diag(b['cov']))); cols+=(np.array([b['out'][key(k)]['j'] for k in K])@q).T.tolist()
        F=np.array(cols).T; U,sv,_=np.linalg.svd(F,full_matrices=False); m=[i for i in range(len(sv)) if np.abs(U[:,i]).max()*sv[i]>1e-7][:12]; MX[f'{x:g}']=len(m)
        for a,k in enumerate(K): T[k]['modes']=[float(U[a,i]*sv[i]) for i in m]
        pr(f"xi={x}: {len(m)} error modes; total error of S (1e-5): "+' '.join(f"{k.split()[1]}{k.split()[2]}:{1e5*math.hypot(*T[k]['modes']):.2g}" for k in K))
    for n,r in R.items(): pr(f"variation {n}: {r['chi']:.1f}/{r['n']}")
    json.dump(dict(levels=T,rms=float(np.sqrt(np.mean(np.square(dev)))),max=max(dev),n=b['n'],npar=b['npar'],check={k:v for k,v in ch.items() if k!='model'},p=b['p'],e={k:float(v) for k,v in b['e'].items()},var={n:(r['chi'],r['n']) for n,r in R.items()}),open(os.path.join(DATA,'twolevel.json'),'w'),indent=0)
