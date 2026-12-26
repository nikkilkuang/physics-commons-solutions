"""STEP X13, fact F19 (rigorous).  Lower bound for the radius r_MTS of a marginally trapped sphere on a ray v1<=b in units of r_b(u0), u0: the cone t=0 with the state Y(-A1,S0), all S0.
On the last cone of fate.py (t=t_e, sigma~=sigma~(0)e^{-mu t_e}) Lemma 8.2 is applied on finer label cells to a ray v1<=b (the best one):  r_MTS>=r(v1)e^{-t_z}; x_b at t=0 from the edge data of
exterior.py.   usage: mts_radius.py mA.npz resA.json correction.json fate_neg.pkl mNneg.npz mNneg_res.json out.json nproc"""
import sys,os,json,pickle; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,ends; from fate import *; from exterior import EdgeA,B0 as Bb
G5={}
def cell(a):
    v,n=a; N=G5['N']; E=G5['E']; pn=N.panel(v['boxes'][-1]); assert pn['t1']==v['t_end'] and Bb==B0; nf=8400; Ef=np.linspace(0,B0,nf+1); wf=np.diff(Ef); 
    # x_b at t=0: last phase cells of stage A with amplitudes -A1 e^{nu t}
    r=E.mm//G5['m']; nA=G5['m']*E.P; Nc=E.g; A=-E.A1*np.exp(E.nu*E.he*(np.arange(Nc+1)-Nc)); xb=[]
    for i in range(r): f=E.cells(v['k']*r+i,A); Dx=np.repeat(v['ed'][:nA,3:],r,0)[:,0]; xb.append(f['x'][1][-1]+Dx[-1]+B0*E.del_[0])
    xb=max(xb)*(1+1e-9); out=[]
    for j in range(n):
        lo,hi=v['lo']+(v['hi']-v['lo'])*j/n,v['lo']+(v['hi']-v['lo'])*(j+1)/n; en=N.enclose(pn,lo,hi,1.,1.,Ef); q,H,p,Z=[en[c] for c in F4]; q,p,Z=[Iv(z.m,z.r+finer(t,Ef)) for z,t in((q,v['W'][0]),(p,v['Dp']),(Z,v['W'][2]))]; K=Cells(q,H,p,Z,wf,wf,kern=False); b=None
        bN=None; val=lambda t:np.log(K.x.lo[t['v1']])-t['tz']
        for good in(.97,.9,.99):                                                                             # rays v1<=1 (as in modulation.py): bound for the sphere on N
            t,_=ends.search(K,wf,good=good)
            if t is not None and t['v1']<8000 and (bN is None or val(t)>val(bN)): bN=t
        b=bN; y=(K.gb*inv(K.g)).hi; pq=K.p*K.q; I=K.gb*pq; f2=1+(abs(np.cumsum(I.m*wf)/K.gb.m)+.05)**2; est=np.where(y*f2<1,-np.log(1-np.minimum(y*f2,1-1e-9))/f2,9.); sc=np.log(K.x.lo.clip(1e-9))-est; c0=int(sc.argmax())
        for c in sorted({min(max(c0+d,nf//2),nf-1) for d in range(-1600,1601,200)},key=lambda c:-sc[c])[:8]:      # rays v1<=b, best estimate of ln r-t_z first
            for t in [t for t in (.05,.065,.08,.1,.12,.15,.19,.23,.3) if t>1.02*est[c]][:4]:
                hit=False
                for fr in(.1,.2,.3,.42):
                    i0=int(np.searchsorted(K.x.hi[:c],fr*K.x.hi[c])); ok,d=ends.mts(K,wf,c,i0,t) if i0>=2 else (False,None)
                    if ok and (b is None or val(d)>val(b)): b=d
                    if ok: hit=True; break
                if hit: break
        if bN is None: return v['k'],v['i'],None,(lo,hi)
        R_=lambda t:float(np.exp(-N.mu*v['t_end']-t['tz'])*K.x.lo[t['v1']]/xb*(1-1e-9))
        out.append((R_(b),lo,hi,float(xb),float(Ef[b['v1']]),float(b['tz']),R_(bN)))
    return v['k'],v['i'],out,None
if __name__=='__main__':
    a=sys.argv; F=pickle.load(open(a[4],'rb'))['res']; assert all(v['ok'] for v in F); s=sorted((v['lo'],v['hi']) for v in F); assert s[0][0]==0 and abs(s[-1][1]-1)<1e-12 and all(abs(s[i][1]-s[i+1][0])<1e-12 for i in range(len(s)-1))      # all phases are covered
    G5.update(E=EdgeA(a[1],a[2],a[3],64),m=16,N=StageN(a[5],a[6],400)); assert (np.array([v['ed'][:256,2] for v in F])==-1).all()
    with Pool(int(a[8])) as p: o=p.map(cell,[(v,max(1,len(v['ends']))) for v in F],chunksize=2)
    bad=[(c[0],c[1],c[3]) for c in o if c[2] is None]; assert not bad,bad
    R=sorted(sum([c[2] for c in o],[]),key=lambda t:t[1]); rho=np.array([t[0] for t in R]); i=int(rho.argmin()); fl=lambda x:np.floor(x*1e5)/1e5; print('%d S0-cells: a marginally trapped sphere with r/r_b(u0)>=%.5f forms (minimum: S0/2pi in [%.4f,%.4f], label %.3f, t_z %.3f); largest lower bound %.5f;  on N (v1<=1): r/r_b(u0)>=%.5f'%(len(R),fl(rho.min()),R[i][1],R[i][2],R[i][4],R[i][5],fl(rho.max()),fl(min(t[6] for t in R)))); json.dump(dict(rho0=float(rho.min()),rhoN=min(t[6] for t in R),cells=[list(t) for t in R]),open(a[7],'w'))
