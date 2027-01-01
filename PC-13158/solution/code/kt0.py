"""Close packing (xi=0) computed directly: location of the KT point from a level crossing, without a fit and without any computed coefficient.
At the KT point the polarization level x_p (even N, diagonal geometry) and the two partner levels of odd N (degenerate at xi=0) form one SU(2) triplet; the marginal coupling shifts all three by the same amount, so the temperature where
x_p(N)=x_partner(N) has only power corrections.  Even-N quantities are interpolated to odd N with polynomials in 1/N^2 through the 4 (5) nearest sizes.  For comparison: the criterion (3x_p+x_plaq)/4=1/2 (free of logarithms in first order only).
Then the reference fit of at7.py at xi=0 with the levels x_sigma, x_p, x_plaq, c and the partner levels (without x_t, which is degenerate with the marginal operators at this point): T_c, deviations from (A), (C), (D), couplings at l=20 against the separatrix w=sqrt2 g-g^2/2.
Every fit is started from five values of gamma(20); the one with the highest evidence is used, other minima are listed.
usage: kt0.py [nproc]   reads DATA/prod/d*_0.0.jsonl, DATA/row/r*_0.0.jsonl, DATA/odd/o*.jsonl -> DATA/record7/kt0.json, readable table on stdout"""
import sys,os,json,glob
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np
from atdata import DATA
E={};O={}
for f in glob.glob(os.path.join(DATA,'prod/d*_0.0.jsonl')):
    for l in open(f): d=json.loads(l); E[d['N'],d['T']]=d
for f in glob.glob(os.path.join(DATA,'odd/o*.jsonl')):
    for l in open(f):
        d=json.loads(l)
        if d['xi']==0: O[d['N'],d['T']]=d
Ts=sorted({t for _,t in O} & {t for _,t in E}); NE=sorted({n for n,_ in E}); NO=sorted({n for n,_ in O})
def interp(vals,n,k):
    ns=sorted(sorted(vals,key=lambda m:(abs(m-n),-m))[:k]); x=[1/m**2 for m in ns]; return sum(vals[m]*np.prod([(1/n**2-x[j])/(x[i]-x[j]) for j in range(len(ns)) if j!=i]) for i,m in enumerate(ns))
def zero(a,b):
    """T where b(T)=0 (polynomial through all temperatures)"""
    z=np.polyfit(b,a,len(a)-1)[-1]; return float(z)
def at(a,b,T): return float(np.polyval(np.polyfit(a-T,b,len(a)-1),0.))
R=[]
for n in NO:
    if n>max(NE): continue
    row={}
    for k in (4,5):
        q=[]
        for T in Ts:
            V={m:E[m,T] for m in NE if (m,T) in E}; f=interp({m:V[m]['lnq0']/m for m in V},n,k); L=[interp({m:V[m][key][0] for m in V},n,k) for key in ('B1','pl','sg')]; q.append((T,*L,n/np.pi*(n*f-O[n,T]['pb']),n/np.pi*(n*f-O[n,T]['plb'])))
        q=np.array(q); T0=zero(q[:,0],q[:,1]-q[:,4]); row[k]=dict(T=T0,xp=at(q[:,0],q[:,1],T0),xpl=at(q[:,0],q[:,2],T0),xs=at(q[:,0],q[:,3],T0),split=float(np.abs(q[:,4]-q[:,5]).max()),Tav=zero(q[:,0],(3*q[:,1]+q[:,2])/4-.5))
    R.append(dict(N=n,**row[4],T5=row[5]['T']))
ex=[]
for a,b in zip(R,R[1:]): ex.append(dict(N=(a['N'],b['N']),**{f'p{p}':(b['T']*b['N']**p-a['T']*a['N']**p)/(b['N']**p-a['N']**p) for p in (1,2)},av2=(b['Tav']*b['N']**2-a['Tav']*a['N']**2)/(b['N']**2-a['N']**2)))
W={}      # the second criterion on ordinary strips (row geometry, even L), as in arXiv:0908.0120
for f in glob.glob(os.path.join(DATA,'row/r*_0.0.jsonl')):
    q=np.array(sorted((d['T'],(3*d['p0'][0]+d['np'][0])/4-.5) for d in map(json.loads,open(f)))); n=json.loads(open(f).readline())['L']
    if len(q)>2: W[n]=zero(q[:,0],q[:,1])
WX=[(a,b,(W[b]*b*b-W[a]*a*a)/(b*b-a*a)) for a,b in zip(sorted(W),sorted(W)[1:])]
GAM0=(-.3,-.118,0.,.12,.3)      # starting values of gamma(20)
def one(a):
    """reference fit at xi=0 and one variation from one starting value of gamma(20)"""
    nm,kw,g0=a; import at7,atdata; D_,R_=atdata.load_diag(),atdata.load_row(); R2=2**.5
    for n in NO: at7.ODDDATA[0.0,n]=O[n,min((t for m,t in O if m==n),key=lambda t:abs(t-.6599))]      # exact slope in T: the temperature closest to the KT point
    S=dict(at7.START); S[0.0]=('m',.4139,.336,.6599,g0,-.388,-10.3,-.1,-.035)
    try: b=at7.fit(D_,R_,0.0,start=S,nit=60,levels_=('s','p','pl'),**kw)
    except Exception as e: return nm,None
    P=b['P']; d=lambda k,x:(x+float(b['d'][k][0]),float(b['d'][k][1])); g=float(P[1]); w=16*float(P[0])-2
    return nm,dict(chi=float(b['chi']),n=int(b['n']),conv=bool(b['conv']),ev=float(b['ev']),Tc=(float(b['Tc']),float(b['dTc'])),P=[float(v) for v in P],err=[float(v) for v in b['err']],w=w,sep=R2*g-g*g/2,xp=[float(v) for v in b['xp']],xp20=1/(2+w),run=bool(b['run']),xs=d('s',.125),rp=[float(v) for v in b['rp']],c=d('c',1.))
if __name__=='__main__':
    for r in R: print(f"N={r['N']:2d}: x_p=x_partner at T={r['T']:.6f} (5 sizes {r['T5']:.6f}); there x_p={r['xp']:.5f} x_plaq={r['xpl']:.5f} x_sigma={r['xs']:.5f} (3x_p+x_plaq)/4={(3*r['xp']+r['xpl'])/4:.5f}; (3x_p+x_plaq)/4=1/2 at T={r['Tav']:.6f};  partner levels equal to {r['split']:.0e}")
    for e in ex: print(f"   from N={e['N'][0]}, {e['N'][1]}: T_KT={e['p1']:.6f} (correction 1/N), {e['p2']:.6f} (1/N^2);  from (3x_p+x_plaq)/4=1/2: {e['av2']:.6f} (1/N^2)")
    print('rows: (3x_p+x_plaq)/4=1/2 at T='+' '.join(f'{n}:{W[n]:.5f}' for n in sorted(W))+'; pairs with 1/L^2: '+' '.join(f'{a},{b}:{t:.5f}' for a,b,t in WX))
    import atdata; R_=atdata.load_row(); F={}
    from multiprocessing import Pool
    VARI=(('reference',{}),('l>=14',dict(lmin=14.)),('s=1',dict(s=1.)),('kG=4',dict(kG=4.)),('relations imposed',dict(fix=('s','pl','c'))),('no partners',dict(odd=())))
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P: res=P.map(one,[(nm,kw,g0) for nm,kw in VARI for g0 in GAM0],chunksize=1)
    for nm,kw in VARI:      # the fit with the highest evidence among the converged ones; other minima (gamma(20) different by more than .01) with ln E at most 10 lower are stored
        C=sorted((r for n,r in res if n==nm and r and r['conv']),key=lambda r:-r['ev']); q=dict(C[0]); m=[]
        for r in C:
            if C[0]['ev']-r['ev']<10. and all(abs(r['P'][2]-t['P'][2])>.01 for t in m): m.append(r)
        q['minima']=m[1:]; q['starts']=len(GAM0); F[nm]=q
        for k,q in enumerate(m): print(f"fit, {nm}{'' if k==0 else ', other minimum'}: chi2 {q['chi']:.1f}/{q['n']} lnE {q['ev']:.1f} T_c={q['Tc'][0]:.6f}({1e6*q['Tc'][1]:.0f}) x_sigma={q['xs'][0]:.5f}({1e5*q['xs'][1]:.0f}) 4x_p*x_plaq={q['rp'][0]:.5f}({1e5*q['rp'][1]:.0f}) c={q['c'][0]:.5f}({1e5*q['c'][1]:.0f}); w(20)={q['w']:.4f}({16e4*q['err'][0]:.0f}), separatrix {q['sep']:.4f}; gam(20)={q['P'][2]:+.3f}; x_p after 80 e-folds {q['xp'][0]:.4f}({1e4*q['xp'][1]:.0f})")
    os.makedirs(os.path.join(DATA,'record7'),exist_ok=True); json.dump(dict(rows=R,ext=ex,strips=W,stripext=WX,fits=F,sizes=dict(even=NE,odd=NO,row=atdata.sizes(R_,0.0))),open(os.path.join(DATA,'record7/kt0.json'),'w'))
