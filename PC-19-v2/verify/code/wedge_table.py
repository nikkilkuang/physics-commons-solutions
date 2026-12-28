"""R3 tables, self-contained.  Wedge order K (cone angle 2 pi/K on the dual circle), coupling M (M=4 is the physical equation).
A. K=2: family born at M=8 from the zero mode (1/cosh L)^2 cos(psi), followed in phi_T1 with M free to phi_T1=-1.4457 (Boehm 1); compared with the independent ODE code ode_family.py.
B. M=4: primary branch, K free, from K=2 in both directions.
C. M=4: branch with two unequal tips.  Its start data are two symmetric two-tip states, which are one-tip states of the primary branch pulled back by w -> w^2 (order K/2).
usage: wedge_table.py OUT.json [lev] [time limit per direction of part B, default 600 s]      (about 10 minutes at lev 0)"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, json, time, pickle
_a=sys.argv; sys.argv=['x']
from dd_K import *
from dd_K import follow as followK
from dd_branch import solve_at, layout
from dd_unequal import solve2
from dd_asym import blend
import verify_full as vf
sys.argv=_a
ODE={-0.1795:6.2514100,-0.4322:5.0922349,-0.8822:4.3147472,-1.4457:3.9999919}      # ode_family.py
mk=lambda D,c:(lambda S,C:D.at(c,S,C))
def square(ev):
    """fields of order K as fields of order K/2: w_new^2=w_old with w=tanh(zeta/2), i.e. zeta_old=F(zeta)=log cosh zeta, F'=tanh, F''=1/cosh^2; the result is even in S"""
    def f(S,C):
        S=np.asarray(S,float); C=np.asarray(C,float); sg=np.where(S<0,-1.,1.); z=np.maximum(np.abs(S),1e-12)+1j*C; q=np.exp(-2*z); zo=z+np.log((1+q)/2); F1=(1-q)/(1+q); F2=4*q/(1+q)**2
        o=ev(zo.real,np.clip(zo.imag,0,np.pi/2)); a=(o[:,1]-1j*o[:,2])/2; b=(o[:,3]-o[:,5]-2j*o[:,4])/4; c=(o[:,3]+o[:,5])/4; g1=F1*a; g2=F1**2*b+F2*a; g3=np.abs(F1)**2*c
        r=np.empty_like(o); r[:,0]=o[:,0]; r[:,1]=sg*2*g1.real; r[:,2]=-2*g1.imag; r[:,3]=2*g2.real+2*g3; r[:,5]=-2*g2.real+2*g3; r[:,4]=-sg*2*g2.imag; return r
    return f
if __name__=='__main__':
    out=sys.argv[1]; lev=int(sys.argv[2]) if len(sys.argv)>2 else 0; TB=float(sys.argv[3]) if len(sys.argv)>3 else 600.; t0=time.time(); res=json.load(open(out)) if os.path.exists(out) else dict(lev=lev,B_up=[],B_down=[]); res.update(A=[],C=[],C_sym=[]);       # part B is skipped if OUT.json already has it
    save=lambda: json.dump(res,open(out,'w'),indent=0)
    # --- A
    D=DD(2.,**layout(-0.1,8.,lev,2.)); G,(L,psi,g,dg,r)=D.geom(D.S,D.C); mode=np.cos(psi)/np.cosh(L)**2; w=D.w[:,None]; c=np.zeros((3,D.nb))
    for i,(a,b) in enumerate(D.idx): u,v=D.off[i],D.off[i+1]; c[1,u:v]=qrp(D.M[0][a:b,u:v]*w[a:b],-0.03*mode[a:b]*D.w[a:b],1e-10)
    D1,c1,M,h,ok=newtonD(D,c.ravel(),8.0,[D.row(np.inf,0,1)],[-0.03],maxit=12); print('A first point',ok,'M %.7f res %.1e'%(M,h[-1]),flush=True); ph,ev,prev=-0.03,mk(D1,c1),None
    tg=sorted(ODE,reverse=True); ph_list=[]; p=-0.03
    for q in tg:
        n=int(np.ceil((p-q)/0.1)); ph_list+=[p+(q-p)*(j+1)/n for j in range(n)]; p=q
    for p in ph_list:
        s=(p-ph)/(ph-prev[0]) if prev else 0.; D1,c1,M1,h,ok=solve_at(2.,p,M+s*(M-prev[1]) if prev else M,ev,lev,prev[2] if prev else None,s); assert ok and h[-1]<1e-3,(p,h); prev,ph,M,ev=(ph,M,ev),p,M1,mk(D1,c1)
        k=[q for q in ODE if abs(q-p)<1e-9]
        if k: res['A'].append(dict(phi=p,M=float(M),res=float(h[-1]),ode=ODE[k[0]])); print('A phi_T1 %.4f M %.7f res %.1e | ODE %.7f diff %.1e'%(p,M,h[-1],ODE[k[0]],M-ODE[k[0]]),flush=True); save()
    # --- B
    o=describe(D1,c1,4.); start=dict(T1=o['T1'],T2=o['T2'],O=o['O']); st={}
    for name,d,stop in (('B_up',-1,lambda r:r['T1']<-2.75),('B_down',1,lambda r:r['T1']>-0.15)):
        if res[name]: continue
        ck='../data/wedge_%s_lev%d.pkl'%(name,lev); hist=followK(2.0,ev,start,'T1',d,0.08,TB,ck,lev,True,stop,resmax=3e-3); res[name]=[{k:float(v) for k,v in r.items()} for r in hist]; save()
    b=max(res['B_up'],key=lambda r:r['K']); i=res['B_up'].index(b); X=np.array([(r['T1'],r['K']) for r in res['B_up'][max(0,i-2):i+3]]); pf=np.polyfit(X[:,0]-X[0,0],X[:,1],min(4,len(X)-1)); xs=np.linspace(X[:,0].min(),X[:,0].max(),4001); v=np.polyval(pf,xs-X[0,0]); j=int(np.argmax(v)); res['Kmax']=dict(K=float(v[j]),T1=float(xs[j])); print('B K_max %.6f at phi_T1 %.4f'%(v[j],xs[j]),flush=True); save()
    # --- C: two symmetric two-tip states at K about 0.90-0.91
    B=[]; pr=[r for r in res['B_down']]; ev_=ev; q=dict(start); K=2.0; ph=-1.4457
    for target in (-1.40,-1.30,-1.20,-1.12,-1.06,-1.00,-0.95,-0.90):
        sp=0.1
        while ph<target-1e-12:                       # adaptive steps: near K=2 the finer grids need short ones
            p=min(ph+sp,target)
            try: D2,c2,h,ok=solve(K,ev_,'T1',p,p,-0.3,lev)
            except Exception: ok=False
            if ok and h[-1]<1e-3: ph,K,ev_=p,D2.K,mk(D2,c2); sp*=1.5
            else: sp/=2; assert sp>1e-3,(p,h)
        if target in (-1.06,-0.95):
            es=square(ev_); D3,c3,_,h,ok=solve2(K/2,es,lambda D,a,b:[a,b],[target,target],target,target,lev,maxit=14); s=describe(D3,c3,4.); print('C symmetric state: primary K/2 %.6f, solved K %.6f T1 %.4f T2 %.4f res %.1e %s'%(K/2,D3.K,s['T1'],s['T2'],h[-1],ok),flush=True); res['C_sym'].append(dict(K_half=float(K/2),K=float(D3.K),phi=target,res=float(h[-1]))); B.append((target,D3.K,mk(D3,c3)))
    (pa,Ka,ea),(pb,Kb,eb)=B; d=0.06; s=d/(pb-pa); mid=lambda S,C:0.5*(ea(S,C)+eb(S,C)); e1=lambda S,C:mid(S,C)+0.5*s*(ea(S,C)-eb(S,C)); e2=lambda S,C:mid(S,C)-0.5*s*(ea(S,C)-eb(S,C)); pm=(pa+pb)/2; pts=[]
    for f in (1.0,1.6):
        e_=blend(e1,e2) if not pts else (lambda b:(lambda S,C:b(S,C)+0.6*(b(S,C)-mid(S,C))))(pts[-1][1])
        D4,c4,_,h,ok=solve2((Ka+Kb)/2 if not pts else pts[-1][0]['K'],e_,lambda D,p,q:[p-q],[-d*f],pm,pm,lev,maxit=14); q=describe(D4,c4,4.); q['K']=D4.K; q['res']=h[-1]; print('C start difference %.3f: %s K %.6f T1 %.4f T2 %.4f res %.1e'%(d*f,ok,D4.K,q['T1'],q['T2'],h[-1]),flush=True); pts.append((q,mk(D4,c4)))
    hist=followK(pts[-1][0]['K'],pts[-1][1],pts[-1][0],'T1',-1,0.06,600,'../data/wedge_C_lev%d.pkl'%lev,lev,True,lambda r:r['T1']<-2.0,pts=pts,resmax=5e-3); res['C']=[{k:float(v) for k,v in p[0].items()} for p in pts]+[{k:float(v) for k,v in r.items()} for r in hist]; res['time']=time.time()-t0; save(); print('done %.0f s'%(time.time()-t0))
