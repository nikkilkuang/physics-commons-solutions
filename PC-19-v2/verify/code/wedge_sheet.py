"""R16: the two-parameter sheet of circle-symmetric wedge solutions with (at most) two tips per wedge; coupling M AND wedge order K both unknown.
A solution on S^3 of the physical equation needs M = 4 and K integer at the same point of the sheet.  For fixed depth T1 of one tip the solutions form curves; each curve is followed in K or in T2 (value of phi at the other corner), and the crossings of M = 4 and of integer K are listed.
usage: wedge_sheet.py line SHEET(1|2|3) T1 DIR(1|-1: T2 first up or down) TMAX OUT.json [LEV [T2 of the first point]]      wedge_sheet.py ode      wedge_sheet.py table FILES... [OUT=table.json]     (the K = 1 points are compared with the ODE for rotationally symmetric solutions)
Block solver of wedge_fast.py.  Sheet 1, 2, 3 = the sheet that contains the first, second, third unequal branch of R3; start: the stored equal-tip state near the branch point plus its odd mode."""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, json, glob, pickle, numpy as np
_a=sys.argv; sys.argv=['x']
from wedge_fast import Fast
sys.argv=_a
RMAX=2e-3; STRICT=bool(int(os.environ.get('STRICT','0')))
def go(T1,pr,p,ev,lev):
    F=Fast(pr['K'],T1,pr['T2'],M=pr['M'],lev=lev); c=F.refit(ev); cons=[(F.tip(1),T1)]+([] if p=='K' else [(F.tip(2),pr['T2'])])
    c,H,ok=F.newton(c,cons,free=('M',) if p=='K' else ('K','M'),maxit=14); q=F.info(c); q.update(res=float(H[-1]),it=len(H)-1,par=p); return F,c,q,(bool(ok) and H[-1]<RMAX) or (H[-1]<3e-4 and not STRICT)       # near K = 1 a conformal gauge direction makes the last steps large although the residual is small; STRICT=1 (sheet 3, where K-1 is about 1e-3) accepts converged states only
def mk(F,c): return lambda S,C:F.at(c,S,C)
def mix(ea,eb,s): return lambda S,C:(1+s)*eb(S,C)-s*ea(S,C)
START={1:('equal_-1.000.pkl',-1.0,0.1,-0.6),2:('equal_-2.700.pkl',-2.72,0.1,-2.35),3:('equal_-4.300_lev2.pkl',-4.33,0.15,-3.95)}   # sheet: start file, depth of the branch point, half difference of the first depths, T2 of the first point of a line
def line(sheet,T1,dr,tmax,out,lev=0,step=0.15,T2s=None):
    t0=time.time(); s=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/wedge_unequal/'+START[sheet][0]),'rb')); F0=Fast(**s['spec']); F0.setK(s['K'],True); c0,x=s['c'],s['mode']; x=x/abs(F0.tip(1)@x)*(-1 if F0.tip(1)@x>0 else 1)
    _,p0,h0,t2=START[sheet]; ev=mk(F0,c0+h0*x); a=np.array([p0-h0,p0+h0]); T2s=T2s if T2s is not None else max(t2,T1+0.2); b=np.array([T1,T2s]); F,c,q,ok=go(a[0],dict(K=s['K'],M=4.,T2=a[1]),'T2',ev,lev); print('start',ok,{k:round(q[k],5) for k in ('T1','T2','K','M','res')},'%.0fs'%(time.time()-t0),flush=True)
    if not ok: return
    P=[(a,q,mk(F,c))]; h=0.2
    while np.abs(P[-1][0]-b).max()>1e-9:                      # straight way to (T1,T2s), K and M free
        d=b-P[-1][0]; n=P[-1][0]+d*min(1.,h/np.abs(d).max()); q=P[-1][1]; e_=P[-1][2]; pr=dict(K=q['K'],M=q['M'],T2=n[1])
        if len(P)>1:
            u=P[-1][0]-P[-2][0]; r=float(np.dot(n-P[-1][0],u)/np.dot(u,u)); q0=P[-2][1]; pr.update(K=q['K']+r*(q['K']-q0['K']),M=q['M']+r*(q['M']-q0['M'])); e_=mix(P[-2][2],P[-1][2],r)
        F,c,q,ok=go(n[0],pr,'T2',e_,lev)
        if ok: P=P[-1:]+[(n,q,mk(F,c))]
        else:
            h/=2
            if h<0.02: print('no way to the start point; stopped at',P[-1][0],flush=True); return
    if sheet==3: step=0.08
    sc=dict(K=0.4,T2=0.8); L=[]; pts=[]; st=step; q=P[-1][1]; ev=P[-1][2]; why='time'
    while time.time()-t0<tmax:
        if len(pts)<2: p='T2'; pr=dict(K=q['K'],M=q['M'],T2=q['T2']+(dr*st*sc['T2'] if pts else 0.)); e_=ev
        else:
            A,B=pts[-2],pts[-1]; dv={k:(B[0][k]-A[0][k])/sc[k] for k in sc}; p=max(dv,key=lambda k:abs(dv[k])); r=st/np.sqrt(sum(y*y for y in dv.values())); pr={k:B[0][k]+r*(B[0][k]-A[0][k]) for k in ('K','M','T2')}; e_=mix(A[1],B[1],r)
        try: F,c,q1,ok=go(T1,pr,p,e_,lev)
        except Exception as ex: ok=False; q1=dict(res=9.); print('exc',repr(ex)[:80])
        if ok and pts and max(abs(q1[k]-pts[-1][0][k])/sc[k] for k in sc)>3*st+0.03: ok=False
        if ok:
            q=q1; ev=mk(F,c); pts=(pts+[(q,ev)])[-2:]; L.append(q); json.dump(dict(sheet=sheet,T1=T1,dir=dr,lev=lev,rows=L,why='running'),open(out,'w'))
            print('T1 %.3f T2 %.4f K %.5f M %.5f O %.4f Z2E %.1e res %.1e par %s it %d t %.0f'%(T1,q['T2'],q['K'],q['M'],q['O'],q['Z2E'],q['res'],p,q['it'],time.time()-t0),flush=True)
            st=min(st*1.3,0.35) if q['it']<7 else st
            if q['T2']<T1-0.15: why='passed T2 = T1'; break
            if not 0.45<q['K']<2.2: why='K limit'; break
            if not 1.5<q['M']<8.3: why='M limit'; break
        else:
            st/=2
            if st<step/40: why='step too small (res %.1e)'%q1['res']; break
    json.dump(dict(sheet=sheet,T1=T1,dir=dr,lev=lev,rows=L,why=why),open(out,'w')); print('END',why,len(L),flush=True)
if __name__=='__main__' and sys.argv[1]=='line':
    a=sys.argv; line(int(a[2]),float(a[3]),float(a[4]),float(a[5]),a[6],int(a[7]) if len(a)>7 else 0,T2s=float(a[8]) if len(a)>8 else None)
def lcf(T1,T2,M):
    """rotationally symmetric solution of (4.1) with tips of depth T1 and T2 (ODE, independent of the wedge solver): T1 given, start values T2, M; returns T2, M"""
    from lcf_unequal import Q
    from scipy.optimize import fsolve
    f,_,ok,_=fsolve(lambda v:Q(T1,v[1])-Q(v[0],v[1])*np.array([1,-1]),[T2,M],xtol=1e-10,full_output=True); return (f[0],f[1]) if ok==1 else (np.nan,np.nan)
def table(files,out=None):
    """all crossings along each line (cubic splines in the scaled arc length, so no monotonicity is assumed)"""
    from scipy.interpolate import CubicSpline
    from scipy.optimize import brentq
    D={}; S=[]
    for f in files: d=json.load(open(f)); D.setdefault((d['sheet'],d['T1']),{})[d['dir']]=d
    for (sh,T1) in sorted(D,key=lambda x:(x[0],-x[1])):
        e=D[sh,T1]; R=(e[-1]['rows'][::-1] if -1 in e else [])+(e[1]['rows'][1 if -1 in e else 0:] if 1 in e else [])
        if len(R)<4: continue
        K,M,T2=(np.array([r[k] for r in R]) for k in ('K','M','T2')); s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(K)/0.4,np.diff(T2)/0.8))]); f={k:CubicSpline(s,v) for k,v in (('K',K),('M',M),('T2',T2))}; g=np.linspace(0,s[-1],40*len(s))
        def roots(k,v): y=f[k](g)-v; return [brentq(lambda x:f[k](x)-v,g[i],g[i+1]) for i in np.where(y[:-1]*y[1:]<0)[0]]
        q=dict(sheet=sh,T1=T1,n=len(R),K=[K.min(),K.max()],M=[M.min(),M.max()],T2=[T2.min(),T2.max()],res=max(r['res'] for r in R),dMdK_min=float(np.min(np.diff(M)/np.diff(K))),why=[e[k]['why'] for k in sorted(e)],rows=R); q['M4']=[dict(K=float(f['K'](x)),T2=float(f['T2'](x))) for x in roots('M',4.)]
        q['K1']=[]
        for x in roots('K',1.): a=lcf(T1,float(f['T2'](x)),float(f['M'](x))); q['K1'].append(dict(M=float(f['M'](x)),T2=float(f['T2'](x)),M_ode=a[1],T2_ode=a[0]))
        q['K2']=[dict(M=float(f['M'](x)),T2=float(f['T2'](x))) for x in roots('K',2.)]; S.append(q)
        print('sheet %d T1 %.2f: %2d points, T2 in [%.2f,%.2f], K in [%.3f,%.3f], M in [%.3f,%.3f], min dM/dK %.2f, res <= %.1e (%s)'%(sh,T1,len(R),T2.min(),T2.max(),K.min(),K.max(),M.min(),M.max(),q['dMdK_min'],q['res'],' / '.join(q['why'])))
        print('     M = 4 at '+', '.join('K %.5f (T2 %.3f)'%(x['K'],x['T2']) for x in q['M4'])+' | K = 1 at '+', '.join('M %.5f (T2 %.4f; ODE for LCF: M %.5f, T2 %.4f)'%(x['M'],x['T2'],x['M_ode'],x['T2_ode']) for x in q['K1'])+' | K = 2 at '+', '.join('M %.3f'%x['M'] for x in q['K2']))
    print('%d lines, %d points'%(len(S),sum(q['n'] for q in S)))
    a=[x for q in S for x in q['M4']]; b=[x for q in S for x in q['K1']]; c=[x for q in S for x in q['K2']]
    if a: print('M = 4: smallest distance of K from an integer %.5f'%min(abs(x['K']-round(x['K'])) for x in a))
    if b: print('K = 1: smallest |M-4| %.5f, largest difference to the LCF solution of the ODE: M %.1e, T2 %.1e'%(min(abs(x['M']-4) for x in b),max(abs(x['M']-x['M_ode']) for x in b),max(abs(x['T2']-x['T2_ode']) for x in b)))
    if c: print('K = 2: smallest M %.3f'%min(x['M'] for x in c))
    if out: json.dump(S,open(out,'w'),indent=0)
def ode():
    """rotationally symmetric (LCF) solutions with unequal tips, followed in the depth T1 with the ODE only: range of M on the two curves that are the K = 1 points of sheets 1 and 2"""
    for name,T0,T2,M,lo,hi in (('sheet 1',-1.6,-0.5363,4.35226,-8.0,-1.0),('sheet 2',-3.2,-2.4340,3.98014,-8.0,-2.76)):
        R={}
        for d in (-1,1):
            t,a,b=T0,T2,M; p=None
            while lo-1e-9<=t<=hi+1e-9:
                x,y=lcf(t,*((a,b) if p is None else (2*a-p[0],2*b-p[1])))
                if not np.isfinite(x) or abs(x-a)>0.2: print(name,'stopped at',t); break
                R[round(t,3)]=(x,y); p=(a,b) if t!=T0 else None; a,b=x,y; t+=d*0.04
        k=sorted(R); m=[R[q][1] for q in k]; print('%s: T1 from %.2f to %.2f, %d points, M from %.4f to %.4f, T2 from %.3f to %.3f'%(name,k[0],k[-1],len(k),min(m),max(m),min(R[q][0] for q in k),max(R[q][0] for q in k)))
if __name__=='__main__' and sys.argv[1]=='ode': ode()
if __name__=='__main__' and sys.argv[1]=='table': table(sum((glob.glob(x) for x in sys.argv[2:] if not x.startswith('OUT=')),[]),next((x[4:] for x in sys.argv[2:] if x.startswith('OUT=')),None))
