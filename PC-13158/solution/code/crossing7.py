"""Test without a fit.  (1) Critical temperature: T where the polarization level x_p (even N, interpolated to odd N) equals its partner level (odd N); the two move in opposite directions with T, and on the Ashkin-Teller line they are equal at T_c up to corrections to scaling.
(2) At this temperature the pair means: R_t=(x_t+x_t~)/(4(x_p+x_p~)) and R_pl=(x_p+x_p~)(x_plaq+x_plaq~), both 1 on the Ashkin-Teller line.  In the pair means the corrections of first order in the marginal coupling cancel.
(3) Extrapolation N->infinity with a power N^-2 (two largest N), and with a free power (three largest N).
(4) T_c without a fit: limit of T_x(N) with a free power.  At this T_c: x_sigma and c averaged over the two lattice orientations at equal circumference l (the corrections of spin 2 and 4 have opposite signs there), extrapolated with l^-2 from the two largest rows.
Interpolation to odd N: polynomials in 1/N^2 through the 4 nearest even N (check: 5).  Odd-N levels at T: cubic polynomial through values and derivatives at two temperatures (data/odd, data/odd_tx); N=21: one temperature, curvature extrapolated from N=17, 19.  No coupling, no computed coefficient, no prior is used; the energies x-c/12 of the partner levels need the free energy per site of the same finite size only.
(5) theory(): explanation of the size dependence of R_t by the calculated corrections (not used in the test).
usage: crossing7.py  -> DATA/record7/check_crossing.json, readable table on stdout"""
import sys,os,json,math,glob
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np
from scipy.optimize import brentq
from atdata import DATA,XIALL,load_diag,load_row,val,DIA,ROW,sizes,fval
from at7 import ODDDATA,shift,model,Soff,th
from table7 import load
def interp(vals,n,k):
    ns=sorted(sorted(vals,key=lambda m:(abs(m-n),-m))[:k]); x=[1/m**2 for m in ns]; return sum(vals[m]*np.prod([(1/n**2-x[j])/(x[i]-x[j]) for j in range(len(ns)) if j!=i]) for i,m in enumerate(ns))
def extra(r,k):
    """limits of the sequence r[k](N): power N^-2 from the two largest N; free power from the three largest (nan if they are not monotonic and convergent)"""
    a,b,c=[(q['N'],q[k]) for q in r[-3:]]; two=c[1]-(b[1]-c[1])*b[0]**2/(c[0]**2-b[0]**2); d1,d2=a[1]-b[1],b[1]-c[1]; f=lambda p:(a[0]**-p-b[0]**-p)/(b[0]**-p-c[0]**-p)
    try: p=brentq(lambda p:f(p)-d1/d2,.02,12.); three=c[1]-d2*c[0]**-p/(b[0]**-p-c[0]**-p)
    except (ValueError,ZeroDivisionError): p=three=float('nan')
    return dict(two=float(two),three=float(three),p=float(p))
OTX={}      # spectra with odd N at a second temperature, close to T_x(N) (temperatures: odd_tx.py)
for _f in sorted(glob.glob(os.path.join(DATA,'odd_tx/o*.jsonl'))):
    for _l in open(_f): _d=json.loads(_l); OTX[_d['xi'],_d['N']]=_d
def curv(xi,n,q):
    """second derivative of ln q at the temperature of the first spectrum, from values and derivatives at two temperatures"""
    a,b=ODDDATA[xi,n],OTX[xi,n]; h=b['T']-a['T']; return (6*(b[q]-a[q])/h-4*a['d'+q]-2*b['d'+q])/h
def oddlev(xi,n,q,T):
    """ln q of an odd-N level at temperature T: cubic polynomial through values and derivatives at two temperatures; if there is only one temperature: quadratic, curvature extrapolated in N from the two next smaller sizes (power law for N*curvature)"""
    a=ODDDATA[xi,n]; t=T-a['T']; b=OTX.get((xi,n))
    if b is not None and abs(b['T']-a['T'])>2e-6:
        h=b['T']-a['T']; r=t/h; return a[q]*(1+2*r)*(1-r)**2+a['d'+q]*h*r*(1-r)**2+b[q]*r*r*(3-2*r)+b['d'+q]*h*r*r*(r-1)
    c=0.
    if all((xi,m) in OTX and abs(OTX[xi,m]['T']-ODDDATA[xi,m]['T'])>2e-5 for m in (n-2,n-4)):
        u,v=(n-4)*curv(xi,n-4,q),(n-2)*curv(xi,n-2,q); c=(v*(v/u)**(math.log(n/(n-2))/math.log((n-2)/(n-4))) if u*v>0 else 2*v-u)/n
    return a[q]+a['d'+q]*t+c*t*t/2
def slow(rows):
    """limit of R_t when a term N^(-2x_p), the slowest correction of the single levels, is allowed in addition to N^-2: N=17,19,21 exactly, and least squares for N>=11, 13, 15; x_p: level at the largest N"""
    x=rows[-1]['lev']['p']; o=[]
    for n0 in (11,13,15,17):
        q=[r for r in rows if r['N']>=n0]; N=np.array([r['N'] for r in q],float); A=np.array([N**0,N**-2.,N**(-2*x)]).T; y=np.array([r['rm'] for r in q]); c,*_=np.linalg.lstsq(A,y,rcond=None); o.append((n0,float(c[0]),float(np.sqrt(np.mean((A@c-y)**2)))))
    return o
def one(D,xi,Tc):
    NE=[m for m in sizes(D,xi) if m>=6 and all(d['pl'] for d in D[xi,m].values())]; rows=[]
    for n in sorted(m for x,m in ODDDATA if x==xi and m>=9 and m<max(NE)):
        d=ODDDATA[xi,n]; c=n/np.pi
        def lev(T,k=4):
            f=interp({m:fval(D,xi,D[xi,m],'diag',T)[0] for m in NE},n,k); g=lambda q:interp({m:val(D[xi,m],DIA[q],T)[0]+(shift('diag',xi,m)[0] if q=='t' else 0.) for m in NE},n,k); o=lambda q:c*(n*f-oddlev(xi,n,q,T)); return {**{q:float(g(q)) for q in ('p','t','pl','s')},**{q:float(o(q)) for q in ('pb','tb','plb')}}
        F=lambda T,k=4:(lambda a:a['p']-a['pb'])(lev(T,k))
        T4=brentq(F,Tc-3e-3,Tc+3e-3,xtol=1e-12); T5=brentq(lambda T:F(T,5),Tc-3e-3,Tc+3e-3,xtol=1e-12); a=lev(T4); b=lev(Tc)
        R=lambda a:((a['t']+a['tb'])/(4*(a['p']+a['pb'])),(a['p']+a['pb'])*(a['pl']+a['plb'])); rows.append(dict(N=n,T=T4,T5=T5,lev=a,rm=R(a)[0],rpl=R(a)[1],rmTc=R(b)[0],rplTc=R(b)[1],re=a['t']/(4*a['p']),ro=a['tb']/(4*a['pb']),dp=b['pb']/b['p']-1,lin=(xi,n) not in OTX))
    return rows
def average(D,R,xi,T):
    """x_sigma and c, mean of the two orientations at the circumference of the rows (c: from two successive sizes a,b, at the size (mean of a^-2, b^-2)^(-1/2))"""
    q=2**.5; Ls=[L for L in sizes(R,xi) if L>=12]; nd=[n for n in sizes(D,xi) if n>=6]; s_={n*q:val(D[xi,n],DIA['s'],T)[0] for n in nd}; at=lambda v,l:interp(v,l,4)
    xs=[(L,float(at(s_,float(L))+val(R[xi,L],ROW['s'],T)[0])/2) for L in Ls]
    def loc(X,g,f1):
        ns=[n for n in sizes(X,xi) if n>=8]; f={n:fval(D,xi,X[xi,n],g,T)[0] for n in ns}; k=np.pi/12 if g=='diag' else np.pi/6; return {((1/a**2+1/b**2)/2)**-.5*f1:(f[a]-f[b])/(k*(1/a**2-1/b**2)) for a,b in zip(ns,ns[1:])}
    cd=loc(D,'diag',q); cr=loc(R,'row',1.); c=[(l,float(at(cd,l)+v)/2) for l,v in cr.items() if l>=12]; lim=lambda a:a[-1][1]-(a[-2][1]-a[-1][1])*a[-2][0]**2/(a[-1][0]**2-a[-2][0]**2); return dict(xs=xs,c=c,xslim=float(lim(xs)),clim=float(lim(c)))
BIG=(25,31,41,51,71,101,151,301,1001,10001,1000001)
def theory(xi):
    """explanation of the size dependence, not a part of the test: R_t at T_c from the calculated corrections alone (solution.md, Sections 4.2, 4.3) with the couplings of the fit in which all relations are imposed, no free amplitude.
    R: N=9...21 and large N (even N: the same formulas, only for a smooth line in the figure);  parts: contribution of one coupling at N=21 (all couplings minus this coupling set to zero);  S2: second-order coefficient of gamma^2 in x_t and four times that in the mean of x_p and its partner"""
    r=load(xi); r=r.get('AT imposed') or r['ref']; P0=list(r['P']); k=r['kind']
    def rt(n,drop=()):
        P=[0. if i in drop else v for i,v in enumerate(P0)]; lam=[math.log(n*2**.5/20)]; a=model(k,P,[('diag',n)],lam)[0][1]; b=model(k,P,[('odd',n)],lam)[0][1]; e0=-a['c']/12; return (a['t']+b['tb']-e0)/(4*(a['p']+b['pb']-e0))
    full=rt(21); x=th.xp_of(k,P0[0]); return dict(R={n:float(rt(n)) for n in (9,10,11,12,13,14,15,16,17,19,21)+BIG},parts={nm:float(full-rt(21,i)) for nm,i in (('g',(1,)),('gam',(2,)),('u',(3,)),('b',(4,5)),('g12',(6,)))},S2=(float(th.Sj('diag','t',x)),float(4*(th.Sj('diag','p',x)-Soff('diag',x)))),x20=float(x))
if __name__=='__main__':
    D=load_diag(); R_=load_row(); O=[]
    CHK={d['xi']:d for f in glob.glob(os.path.join(DATA,'odd_tx/check*.jsonl')) for d in map(json.loads,open(f))}      # N=21 at T_x for two fugacities: check of the extrapolated curvature
    for xi in XIALL:
        r=load(xi)['ref']; rows=one(D,xi,r['Tc']); q=dict(xi=xi,Tc=r['Tc'],dTc=r['dTc'],rows=rows,rm=extra(rows,'rm'),rpl=extra(rows,'rpl'),Tx=extra(rows,'T'),re=extra(rows,'re'),slow=slow(rows)); q['av']=average(D,R_,xi,q['Tx']['three'] if q['Tx']['three']==q['Tx']['three'] else rows[-1]['T']); q['th']=theory(xi) if xi>.1 else None; O.append(q)
        if xi in CHK: n=CHK[xi]['N']; OTX[xi,n]=CHK[xi]; q['chk']=one(D,xi,r['Tc'])[-1]['rm']-rows[-1]['rm']; del OTX[xi,n]; print(f'xi={xi}: R(N={n}) with a spectrum at T_x instead of the extrapolated curvature: change {q["chk"]:+.1e}')
        print(f"xi={xi:<5} T_c(fit)={r['Tc']:.7f}({1e7*r['dTc']:.0f}); T(crossing)-T_c [1e-6]: "+' '.join(f"{a['N']}:{1e6*(a['T']-r['Tc']):+.1f}" for a in rows)); 
        for k,n in (('rm','R_t '),('rpl','R_pl')): print(f"       {n}: "+' '.join(f"{a['N']}:{a[k]:.5f}" for a in rows)+f"  limit {q[k]['two']:.5f} (N^-2), {q[k]['three']:.5f} (N^-{q[k]['p']:.2f});  at T_c of the fit instead: N={rows[-1]['N']}: {rows[-1][k+'Tc']:.5f}")
        print(f"       T_c without a fit: {q['Tx']['three']:.7f} (power {q['Tx']['p']:.2f}), minus fit {1e6*(q['Tx']['three']-r['Tc']):+.1f}e-6;  mean of the two orientations: x_sigma "+' '.join(f'{l}:{v:.5f}' for l,v in q['av']['xs'])+f" limit {q['av']['xslim']:.5f};  c "+' '.join(f'{l:.0f}:{v:.5f}' for l,v in q['av']['c'])+f" limit {q['av']['clim']:.5f}")
        print("       limit with an additional term N^(-2x_p): "+' '.join(f"N>={n0}:{v:.5f}(rms {e:.0e})" for n0,v,e in q['slow'])+f";  x_t/4x_p of the level itself and of its partner at N={rows[-1]['N']}: {rows[-1]['re']:.4f}, {rows[-1]['ro']:.4f}, limit of the former (free power) {q['re']['three']:.4f} (N^-{q['re']['p']:.2f});  x_p~/x_p-1 at T_c of the fit: {rows[-1]['dp']:+.4f}")
        if q['th']: t=q['th']; print("       calculated corrections (no free amplitude), 1e4(R_t-1) at T_c: "+' '.join(f"{n}:{1e4*(v-1):+.1f}" for n,v in t['R'].items() if int(n)%2)+f";  measured at T_c of the fit: "+' '.join(f"{a['N']}:{1e4*(a['rmTc']-1):+.1f}" for a in rows)+";  parts at N=21: "+' '.join(f"{n} {1e4*v:+.1f}" for n,v in t['parts'].items())+f";  gamma^2 coefficients: x_t {t['S2'][0]:.6f}, 4 x mean of x_p pair {t['S2'][1]:.6f}")
    json.dump(O,open(os.path.join(DATA,'record7/check_crossing.json'),'w'))
