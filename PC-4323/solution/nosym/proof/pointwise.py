"""Pointwise inequality (Garding estimate of L): for all x in S^3 and all (y,u) in R^{3x11} x R^11
  S = t[1/2 |Dw|_M^2 + <w,M(Zw+C21 b)>] + r[ |Db|^2 + s^2 Ric(b_a,b_a) - (1+eta)|C11 b+C12 w+C12D_i D_i w|^2 ] - |y|^2 + lam2 |u|^2 >= 0 ,  M=diag(1,..,1,mphi), D_i u = P_ia y_a + sN_il J_l u + kap_i u.
The square of the third bracket is written with 4 additional variables (Schur complement): 48x48 matrix whose entries are quadratic in the basic fields, hence for every fixed vector a polynomial of degree <= 2 DF on S^3.
usage: pointwise.py fields40.pkl verify r lam2 par.npz out.json   (par.npz: t, r, mphi and the diagonal upper bound G1; these parameters were found by an optimisation, `pointwise.py fields40.pkl optimize r`)"""
import sys,time,pickle,json; from fballs import *; import numba as nb; from wigner import JT,sigm,BT as BT_
SPHI,T0,ETA=4.,8.,.02
def loadF(f):
    d=pickle.load(open(f,'rb')); o={}
    for k,v in d.items():
        if k=='bounds': o[k]=v; continue
        s,sup=v; n=len([1 for q in s if q[0]=='v' and q[1:].isdigit()]); F=FB(s['kind'],s['p'],s['c'],s['n'],[s['v%d'%i] for i in range(n)],s['eps']); F.sup=sup; o[k]=F
    return o
ORDER=['P','N','kap','p','b','v1','dv','v2','s2z','H','ci','del','gam','G','si']; assert np.allclose(BT_,B9[:6])
ZT=np.zeros((6,6,6)); LV=np.zeros((6,3,3))       # Z_hh from S ; map (h,v) -> h v - 1/2 tr h v
for c in range(6):
    S_=B9[c]; Ph=S_-.25*np.trace(S_)*I3
    for k in range(6):
        h=B9[k]; pot=-I3*(Ph*h).sum()-np.trace(h)*Ph+Ph@h+.5*S_@h+h@Ph+.5*h@S_; ZT[:,k,c]=np.einsum('mij,ij->m',B9[:6],pot)
for k in range(6): LV[k]=B9[k]-.5*np.trace(B9[k])*I3
@nb.njit(cache=True,fastmath=False)
def mat48(f,t,r,mphi,lam2,rk,ZT,LV,JT,sg,B,S,X,PX,wrk):
    """lower triangle of the 48x48 matrix; f: field components at the point in the order ORDER"""
    P=wrk[0];N=wrk[1];H=wrk[2];Gm=wrk[3];S3=wrk[4]; S[:]=0.
    for i in range(3):
        for j in range(3):
            a=0.;b=0.;c=0.;d=0.
            for k in range(6): a+=B[k,i,j]*f[k]; c+=B[k,i,j]*f[28+k]; d+=B[k,i,j]*f[43+k]
            for k in range(9): b+=B[k,i,j]*f[6+k]
            P[i,j]=a;N[i,j]=b;H[i,j]=c;Gm[i,j]=d
    kap=f[15:18];p=f[18:21];bb=f[21:24];v1=f[24];dv=f[25];v2=f[26];s2z=f[27];ci=f[34:37];de=f[37:40];ga=f[40:43];si=f[49:52]
    for i in range(3):
        for j in range(3): S3[i,j]=1.5*p[i]*p[j]-6*bb[i]*bb[j]+(v1 if i==j else 0.)
    for i in range(3):          # X_i = N_il J_l + kap_i
        for k in range(11):
            for m in range(11): X[i,k,m]=N[i,0]*JT[0,k,m]+N[i,1]*JT[1,k,m]+N[i,2]*JT[2,k,m]
            X[i,k,k]+=kap[i]
    for a in range(3):          # y-y, y-u
        for b in range(a+1):
            q=0.
            for i in range(3): q+=P[i,a]*P[i,b]
            for k in range(11): S[11*a+k,11*b+k]=q*(.5*t if k<6 else (.5*t*mphi if k==6 else r))-(1. if a==b else 0.)
        for k in range(11):
            c=.5*t if k<6 else (.5*t*mphi if k==6 else r)
            for m in range(11): PX[a,k,m]=P[0,a]*X[0,k,m]+P[1,a]*X[1,k,m]+P[2,a]*X[2,k,m]
            for m in range(11): S[33+m,11*a+k]+=c*PX[a,k,m]
    for i in range(3):          # u-u from |D|^2
        for k in range(11):
            c=.5*t if k<6 else (.5*t*mphi if k==6 else r)
            for m in range(11):
                q=c*X[i,k,m]
                if q!=0.:
                    for n in range(m+1): S[33+m,33+n]+=q*X[i,k,n]
    for m in range(11): S[33+m,33+m]+=lam2
    # t w.M(Z w + C21 b)
    for m in range(6):
        sc=0.; hd=0.
        for i in range(3):
            for j in range(3): hd+=B[m,i,j]*(3*H[i,j]-12*bb[i]*bb[j]-(dv if i==j else 0.))
        z1=hd/4.0; z2=0.
        for i in range(3):
            for j in range(3): z2+=B[m,i,j]*(.5*H[i,j]-2*bb[i]*bb[j])
        z2*=4.0; S[39,33+m]+=.5*t*(z1+mphi*z2)
        for k in range(m+1):
            q=0.
            for i in range(3):
                for j in range(3):
                    x=S3[i,j]; u=0.
                    for c in range(6): u+=B[c,i,j]*(ZT[m,k,c]+ZT[k,m,c])
                    q+=u*x
            S[33+m,33+k]+=t*(.5*q-(v1 if m==k else 0.))
        for i in range(3):
            q=0.
            for j in range(3): q+=B[m,i,j]*ci[j]
            S[40+i,33+m]+=.5*t*6*8.0*2*q
    S[39,39]+=t*mphi*(1.5*(p[0]*p[0]+p[1]*p[1]+p[2]*p[2])+v2-4*(bb[0]*bb[0]+bb[1]*bb[1]+bb[2]*bb[2]))
    for i in range(3): S[40+i,39]+=.5*t*mphi*4*4.0*8.0*ci[i]
    for i in range(3):
        for j in range(i+1): S[40+i,40+j]+=r*S3[i,j]
    # K rows
    for i in range(3):
        for m in range(6):
            q=0.
            for j in range(3): q+=LV[m,i,j]*ga[j]
            S[44+i,33+m]=rk*2*q/8.0
        S[44+i,39]=rk*4*ga[i]/32.0
    for m in range(7):
        for i in range(3):
            if m<6:
                q=0.
                for j in range(3): q+=LV[m,i,j]*de[j]
                q/=8.0
            else: q=2*de[i]/32.0
            for a in range(3): S[47,11*a+m]+=rk*q*P[i,a]
            for n in range(7): S[47,33+n]+=rk*q*X[i,m,n]
    for m in range(6):
        q=0.
        for i in range(3):
            for j in range(3): q+=B[m,i,j]*Gm[i,j]
        S[47,33+m]+=rk*q/8.0
    for a in range(4):
        for b in range(4):
            q=0.
            for i in range(3): q+=sg[i,a,b]*(3*p[i]-2*si[i])
            if a==b and a<3: q-=2*s2z
            if a==3 and b<3: q+=2*p[b]
            S[44+a,40+b]+=rk*q
        S[44+a,44+a]=1.
@nb.njit(cache=True,fastmath=False)
def chol(A,n,v):
    """smallest pivot of the Cholesky factorisation (lower triangle, right-looking); stops at a pivot <= 0"""
    pm=1e300
    for j in range(n):
        d=A[j,j]
        if not d>0: return -1.
        if d<pm: pm=d
        d=np.sqrt(d); A[j,j]=d
        for i in range(j+1,n): v[i]=A[i,j]/d; A[i,j]=v[i]
        for i in range(j+1,n):
            q=v[i]
            if q!=0.:
                for k in range(j+1,i+1): A[i,k]-=q*v[k]
    return pm
@nb.njit(parallel=True,cache=True,fastmath=False)
def scan(V,t,r,mphi,lam2,rk,ZT,LV,JT,sg,B,G0,G1,nth,upper):
    n=V.shape[0]; lo=np.full(nth,1e300); hi=np.full(nth,1e300)
    for h in nb.prange(nth):
        S=np.empty((48,48)); A=np.empty((48,48)); X=np.empty((3,11,11)); PX=np.empty((3,11,11)); wrk=np.empty((5,3,3)); f=np.empty(52); v=np.empty(48)
        for i in range(h*n//nth,(h+1)*n//nth):
            f[:]=V[i]; mat48(f,t,r,mphi,lam2,rk,ZT,LV,JT,sg,B,S,X,PX,wrk)
            if upper:
                for k in range(48):
                    for l in range(k+1): A[k,l]=-S[k,l]
                    A[k,k]+=G1[k]
                q=chol(A,48,v); hi[h]=min(hi[h],q)
            for k in range(48): S[k,k]-=G0[k]
            q=chol(S,48,v); lo[h]=min(lo[h],q)
            if lo[h]<=0 or hi[h]<=0: break
    return lo,hi
def values(S,G,ix):
    o=[]
    for k in ORDER: V,Q=S[k].vals(G,ix); o.append(V[0]); evs.append(float(np.sqrt((Q[0].e**2).sum())))
    a=np.concatenate(o); return np.ascontiguousarray(a.reshape(len(a),-1).T)
evs=[]
def errmat(S,t,r,mphi,rk,ev=1e-10):
    """nonnegative 5x5 matrix E (blocks y_w,y_b,w,b,s): |quadratic form of the errors| <= sum E_ij |x_i||x_j|"""
    e={k:S[k].eps+ev for k in ORDER}; m={k:S[k].sup+ev for k in ORDER}; q6,q2,q3=np.sqrt(6),np.sqrt(2),np.sqrt(3); E=np.zeros((5,5)); u=lambda *v: np.array(v,float)
    Aw=u(m['P'],0,q6*m['N']+m['kap'],0,0); dAw=u(e['P'],0,q6*e['N']+e['kap'],0,0); Ab=u(0,m['P'],0,q2*m['N']+m['kap'],0); dAb=u(0,e['P'],0,q2*e['N']+e['kap'],0)
    E+=t*np.outer(Aw,dAw)+2*r*np.outer(Ab,dAb); dS=3*m['p']*e['p']+q3*e['v1']+12*m['b']*e['b']; cZ=np.linalg.norm(ZT.reshape(36,6),2)
    E[2,2]+=t*(cZ*dS+e['v1']+(3*e['H']+q3*e['dv']+24*m['b']*e['b'])/SPHI+SPHI*(.5*e['H']+4*m['b']*e['b'])+3*m['p']*e['p']+e['v2']+8*m['b']*e['b']); E[2,3]+=t*(12*T0+4*SPHI*T0)*e['ci']; E[3,3]+=r*dS
    c=1+q3/2; dK=u(0,0,(2*c+4/SPHI)*e['gam']/T0+e['G']/T0,2*e['s2z']+5*e['p']+2*e['si'],0)+(c+2/SPHI)/T0*(e['del']*Aw+m['del']*dAw); E+=rk*2*np.outer(u(0,0,0,0,1),dK); return .5*(E+E.T)
def diag5(v): return np.concatenate([np.concatenate([np.full(7,v[0]),np.full(4,v[1])])]*3+[np.full(7,v[2]),np.full(4,v[3]),np.full(4,v[4])])
def errdiag(E,d): d=np.array(d,float); return (E@d)/d
if __name__=='__main__':
    S=loadF(sys.argv[1]); DF=max(S[k].n for k in ORDER); t_=time.time(); say=lambda *a: print('[%.0f]'%(time.time()-t_),*a,flush=True); arg=(ZT,LV,JT,sigm,B9)
    def full(V,t,r,mphi,lam2):
        A=np.empty((len(V),48,48)); X=np.empty((3,11,11)); PX=np.empty((3,11,11)); wrk=np.empty((5,3,3))
        for i in range(len(V)): mat48(V[i].copy(),t,r,mphi,lam2,np.sqrt(r*(1+ETA)),*arg,A[i],X,PX,wrk)
        A=np.tril(A); return A+np.swapaxes(np.tril(A,-1),1,2)
    if sys.argv[2]=='optimize':
        from scipy.optimize import minimize
        G=CGrid(12,6,16,nmax=DF); V=values(S,G,slice(None)); say('points',V.shape); rr=float(sys.argv[3]); dl=(1/np.cos(np.pi/(2*rr))**3-1)/2
        def g0(x,l):
            t,r,mp=2+np.exp(x[0]),1+np.exp(x[1]),np.exp(x[2]); A=full(V,t,r,mp,l); E=errdiag(errmat(S,t,r,mp,np.sqrt(r*(1+ETA))),(10,10,1,1,10)); h=np.exp(x[3:8]); sc=diag5(np.array([4.5*h[0],3.5*h[1],27*h[2],24*h[3],1.6*h[4]])); top=np.linalg.eigvalsh(A/sc[:,None]/sc[None])[:,-1].max()*1.02; G1=top*sc**2; G0=(diag5(E)+dl*G1+1e-6)/(1+dl); return A,G0,G1,(t,r,mp)
        def lam(x):
            l=420.
            for it in range(3):
                A,G0,G1,_=g0(x,l); B=A-np.diag(G0); i=np.r_[0:33,44:48]; u=np.arange(33,44); d=B[:,i][:,:,i]; o=B[:,i][:,:,u]; w=np.linalg.eigvalsh(d)[:,0].min()
                if w<=1e-3: return 1e6*(1-w)
                l=l+np.linalg.eigvalsh(np.swapaxes(o,1,2)@np.linalg.solve(d,o)-B[:,u][:,:,u])[:,-1].max()
            return l
        x=np.array([1.0,-1.5,-.2,0,0,0,0,0]); best=(1e99,x); A,G0,G1,pr=g0(x,420.); say('start',lam(x),'G0',G0[[0,7,33,40,44]],'G1',G1[[0,7,33,40,44]])
        for k in range(4): s=minimize(lam,best[1],method='Nelder-Mead',options=dict(maxiter=160,xatol=1e-3,fatol=.05)); best=min(best,(s.fun,s.x),key=lambda z:z[0]); A,G0,G1,pr=g0(best[1],best[0]); say('lam2 %.2f'%best[0],'t %.4f r %.4f mphi %.4f'%pr,'G0',G0[[0,7,33,40,44]],'G1',G1[[0,7,33,40,44]])
        np.savez('lmi_par.npz',par=np.array(pr),lam2=best[0],G0=G0,G1=G1,dl=dl,r=rr)
    if sys.argv[2]=='verify':
        # 1. S <= G1 on S^3 from a coarse covering grid ; 2. S >= G0 at the nodes of the fine grid ==> S >= G0-(loss-1)/2 (G1-G0) on S^3 for the polynomial part ; G0 is chosen such that this is >= the error part
        nb.set_num_threads(NT); d=np.load(sys.argv[5] if len(sys.argv)>5 else 'lmi_par.npz'); t,r,mphi=[float('%.4f'%v) for v in d['par']]; lam2=float(sys.argv[4]); G1=np.ceil(d['G1']*115)/100; rr=float(sys.argv[3]); rk=np.sqrt(r*(1+ETA))
        E=errmat(S,t,r,mphi,rk); Ed=errdiag(E,(10,10,1,1,10)); Z0=np.zeros(48)
        def run(G,G0,Gu,upper):
            lo=hi=1e300; nx=max(1,int(8e6//(G.n1*G.N2)))
            for c,ix in enumerate(chunks(G,nx)):
                V=values(S,G,ix); a,b=scan(V,t,r,mphi,lam2,rk,*arg,G0,Gu,4*NT,upper); lo,hi=min(lo,a.min()),min(hi,b.min())
                if c%10==0 or lo<=0 or hi<=0: say('x-nodes',ix.stop,'smallest pivots %.3e %.3e'%(lo,hi))
                assert lo>0 and hi>0
            return lo,hi
        Gc=CGrid.cover(2*DF,6.0,nmax=DF); Lc=Gc.loss(2*DF); dc=(Lc-1)/2; Gu=(G1-1e-6)/(1+dc)*(1-1e-9)      # 0 <= S <= Gu at the nodes => S <= Gu+dc*Gu <= G1 on S^3
        say('coarse grid',Gc.shape,'loss %.4f'%Lc,'t %.4f r %.4f mphi %.4f lam2 %.2f'%(t,r,mphi,lam2)); run(Gc,Z0,Gu,True); say('upper bound verified: S <= G1',G1[[0,7,33,40,44]])
        G=CGrid.cover(2*DF,rr,nmax=DF); L=G.loss(2*DF); dl=(L-1)/2*(1+1e-9); G0=(diag5(Ed)+dl*G1+1e-6)/(1+dl)*(1+1e-9)+1e-9; say('fine grid',G.shape,'loss %.5f'%L); print('error part',Ed,'G0',G0[[0,7,33,40,44]]); run(G,G0,G1,False)
        say('evaluation error of the fields %.1e (allowed 1e-10)'%max(evs)); assert max(evs)<1e-10; print('VERIFIED: the inequality holds on S^3 with t=%.4f r=%.4f mphi=%.4f eta=%.2f lam2=%.2f'%(t,r,mphi,ETA,lam2))
        if len(sys.argv)>6: json.dump(dict(t=t,r=r,mphi=mphi,eta=ETA,lam2=lam2,sphi=SPHI,t0=T0,grid=list(G.shape),loss=float(L),verified=True),open(sys.argv[6],'w'),indent=1)
