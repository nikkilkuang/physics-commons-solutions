import sys; sys.path.insert(0,'reviews/scratch_N')
from m_ode import *
import pickle
t0=time.time(); SEED=int(sys.argv[5]) if len(sys.argv)>5 else 1
rp=float(sys.argv[1]); etas=[float(v) for v in sys.argv[2].split(',')]; l=tuple(float(v) for v in sys.argv[3].split(',')); eps_list=[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else []
F=Field((-0.6,0.3,1.3),(-1.7,0.5),(-0.7,1.7),l,rp,seed=SEED)
l1,l2,l3=l
def cond(a,eta,eps=0.0,full=False):
    F.set(a); r=F.raw(); x1,x2,y1,z1=np.exp(-eta/l1),np.exp(-eta/l2),np.exp(-eta/(2*l2)),np.exp(-eta/(2*l1))
    res=np.zeros(9)
    res[0]=r['S2Ip'][0]-(r['S2Ip'][1]-x1)                     # f23 side = below
    n,y=F.nxt('S2Ip',r['S2Ip'][1]-x1); assert n=='IpI',n
    res[1]=y-(r['IpI'][1]+x2)                                 # f12 side = above
    n,y=F.nxt('IpI',r['IpI'][1]+x2); assert n=='IS1',n
    res[2]=y-r['IS1'][1]-eps                                  # eps>0: incoming separatrix of S1 below E = f1 side = int gamma
    res[3]=r['S1M'][0]-r['S1M'][1]
    res[4]=r['MI'][0]-(r['MI'][1]-y1)                         # outer = below
    n,y=F.nxt('MI',r['MI'][1]-y1); assert n=='IS2',n
    res[5]=y-r['IS2'][1]
    res[6]=r['S1Ip'][0]-(r['S1Ip'][1]+z1)                     # outer = above
    n,y=F.nxt('S1Ip',r['S1Ip'][1]+z1); assert n=='IpMp',n
    res[7]=y-r['IpMp'][1]
    res[8]=r['MpS2'][0]-r['MpS2'][1]
    return res
def b(a):
    F.set(a); r=F.raw(); return np.array([r[n][0]-r[n][1] for n in F.names])
def newton(fun,a,J=None,it=25,tol=3e-14):
    f=fun(a)
    if J is None:
        J=np.array([(fun(a+1e-7*np.eye(9)[k])-fun(a-1e-7*np.eye(9)[k]))/2e-7 for k in range(9)]).T
    for i in range(it):
        da=-np.linalg.solve(J,f); s=1.0
        while True:
            try: fn=fun(a+s*da)
            except AssertionError: s/=2; 
            else: break
            if s<1e-3: raise RuntimeError
        a=a+s*da; df=fn-f; J+=np.outer(df-J@(s*da),s*da)/((s*da)@(s*da)); f=fn
        if np.abs(f).max()<tol: break
    return a,np.abs(f).max(),J
a=np.zeros(9)
P00,Q00=Field((-0.6,0.3,1.3),(-1.7,0.5),(-0.7,1.7),l,0.0).P0,Field((-0.6,0.3,1.3),(-1.7,0.5),(-0.7,1.7),l,0.0).Q0
P1,Q1=F.P0.copy(),F.Q0.copy()
nst=12; J=None
for k in range(1,nst+1):
    F.P0=P00+(P1-P00)*k/nst; F.Q0=Q00+(Q1-Q00)*k/nst
    if k>1: guess=a+(a-aprev)
    else: guess=a
    aprev=a.copy()
    try: a,res,J=newton(b,guess,J,tol=1e-12)
    except (AssertionError,RuntimeError): a,res,J=newton(b,aprev,None,tol=1e-12)
a,res,J=newton(b,a); print('point of T\' for the perturbed field: residual',res,'exponents',{n:round(float(F.lam(n)),4) for n in F.sad},'t',round(time.time()-t0,1))
aT=a.copy()
def track(sec,y,sg,n,ref):
    out=[]
    for _ in range(n):
        out.append((sec,y)); r=F.nxt(sec,y,sg)
        if r[0] in (-1,-2): out.append(r); break
        sec,y=r
    return out
for eta in etas:
    J=None
    a,res,J=newton(lambda v:cond(v,eta),a)
    F.set(a); r=F.raw()
    lam={n:float(F.lam(n)) for n in F.sad}
    lg=lam['S1']*lam['S2']*lam['M']; lgp=lam['S1']*lam['S2']*lam['Mp']
    print(f'eta={eta} residual {res:.1e}  |a-aT|={np.abs(a-aT).max():.2e} lambda(gamma)={lg:.4f} lambda(gamma\')={lgp:.4f} phi={np.log(lg)/abs(np.log(lgp)):.4f}  t={time.time()-t0:.1f}')
    # E positions
    E={'S2Ip':r['S2Ip'][0],'IpI':F.nxt('S2Ip',r['S2Ip'][0])[1],'IS1':r['IS1'][1],'S1M':r['S1M'][0],'MI':r['MI'][0],'IS2':r['IS2'][1],'S1Ip':r['S1Ip'][0],'IpMp':r['IpMp'][1],'MpS2':r['MpS2'][0]}
    li={'S1M':l1,'S1Ip':l1,'S2Ip':l1,'MI':l2,'IpI':l2,'IpMp':l2,'IS1':l3,'IS2':l3,'MpS2':l3}
    for nm,sec,y0,sg,n in (("w",'IS1',r['IS1'][0],1.0,13),("w2",'IS2',r['IS2'][0],1.0,10),("w'",'S2Ip',r['S2Ip'][1],-1.0,13),("w2'",'S1Ip',r['S1Ip'][1],-1.0,10)):
        o=track(sec,y0,sg,n,E)
        s=[]
        for q in o:
            if q[0] in (-1,-2): s.append(str(q[0])); continue
            d=q[1]-E[q[0]]; s.append(f"{q[0]}:{'+' if d>0 else '-'}{li[q[0]]*np.log(1/abs(d))/eta:.2f}")
        print('  ',nm,' '.join(s))
    print('   sep(I) on I\'->I minus E:',f"{r['IpI'][1]-E['IpI']:.3e}",' sep(I\') on S2->I\' minus E:',f"{r['S2Ip'][1]-E['S2Ip']:.3e}")
pickle.dump((a,eta,l,rp),open('reviews/scratch_N/m_point.pkl','wb'))
