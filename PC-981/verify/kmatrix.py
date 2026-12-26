"""STEP C1 (rigorous).  Matrix of the perturbation operator (background q_a,H_a,mu_a)
     K(S)E = m5 G + m6 L + m7 e,   e=E-m2 A0[m1 E],  L=int_0^eta m3 e,  G=m2 A0[m4 L],      A0[f]=(1/eta)int_0^eta f,
     m1=q, m2=eta/x, m3=2 phi_x q, m4=g q, m5=(mu B/2)Psi_x, m6=(mu B/2)phi_x g, m7=mu B kap                      (B=2q(S,0))
in the scaled Chebyshev basis e_n=T_n(w)/cosh(n ln rho), sup_D|e_n|=1, D=ellipse(foci 0,b; semi-minor semi).  K has period 2pi in S and is
evaluated exactly (ball arithmetic) at M equispaced times; K(S)=sum_{|k|<=h}K_k e^{ikS} by discrete Fourier transform.
Output: K_k, k=0..h1 (float64, rows/columns < NR) and error bounds
   d_op     operator error in the sup norm of every star-shaped domain contained in D: multiplier errors at the nodes times the Lebesgue constant,
            plus aliasing 4 B_K e^{-s1 h}/(1-e^{-s1}), B_K>=||K(S)|| for |Im S|<=s1 (from the sup norms in background_cert.json),
   drop[n]  sum of |.| of the neglected rows >= NR of column n (all harmonics),
   round[n] the same for rounding errors and for the harmonics h1<|k|<=h.
usage: kmatrix.py bgqH.txt background_cert.json out.npz semi_num semi_den NR M(odd) h1 nproc [N prec cut [test]]        test: m5=m6=0, operator of a test field on the background (section 8.7)"""
import sys,time,os,json
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from multiprocessing import Pool; import slices as sl, fc; from slices import P1,tint,tdiv,lau; from fc import *
G={}; u=lambda x:float(arb(x).upper())*(1+1e-12)
def chain(b,e,em):
    """norms (b_i) and errors (e_i) of the multipliers -> bounds for ||K|| and for its error"""
    B=[x+y for x,y in zip(b,e)]; E1=1+B[1]*B[0]; L1=em*B[2]*E1; G1=B[1]*B[3]*L1; K=B[4]*G1+B[5]*L1+B[6]*E1; de=e[1]*B[0]+B[1]*e[0]; dL=em*(e[2]*E1+B[2]*de); dG=e[1]*B[3]*L1+B[1]*e[3]*L1+B[1]*B[3]*dL
    return K*(1+1e-9),(e[4]*G1+B[4]*dG+e[5]*L1+B[5]*dL+e[6]*E1+B[6]*de)*(1+1e-9)
def multipliers(a):
    i,M,cut,semi,test=a; f=sl.functions(2*arb.pi()*i/M); mB=(f['B']*sl.G['mu']).mid(); eB=abs(f['B']*sl.G['mu']-mB)/abs(mB); P=[f['q'].tr(),f['i0'],(f['phx']*f['q']).sc(2),f['gq'],f['psx'].sc(mB/2),(f['phx']*f['g']).sc(mB/2),f['kap'].sc(mB)]; P[4:6]=[P[4].sc(0),P[5].sc(0)] if test else P[4:6]; ch=coshn(sl.G['N']+2,fc.rho_of(fc.X.bb,semi)); out=[]; nb=[]; er=[]
    for q,p in enumerate(P):
        n=len(p.c); t=arb(0); hi=[]; 
        while n>1 and (t+abs(p.c[n-1])*ch[n-1])<arb(cut): n-=1; t+=abs(p.c[n])*ch[n]
        c=[]; r=arb(0)
        for v,h in zip(p.c[:n],ch): x=float(v.mid()); y=float((v-arb(x)).mid()); c.append((x,y)); r+=abs(v-arb(x)-arb(y))*h
        out.append(c); nb.append(u(sum((abs(v)*h for v,h in zip(p.c,ch)),arb(0))+p.e)); er.append(u((p.e+t+r)*(1+1e-9)+(eB*nb[-1] if q>=4 else 0)))
    return out,nb,er
def init(m,M,NR,h1,bb,s1,semi,prec):
    fc.setup(bb,s1,prec); pi=arb.pi(); h=(M-1)//2; S=[2*pi*i/M for i in range(M)]
    G.update(sl=[[(lau([arb(x)+arb(y) for x,y in c]),len(c)-1) for c in nd] for nd in m],M=M,NR=NR,h=h,h1=h1,ch=coshn(NR+1600,fc.rho_of(bb,semi)),C=arb_mat([[(S[(k*i)%M]).cos()/M for i in range(M)] for k in range(h+1)]),Sn=arb_mat([[-(S[(k*i)%M]).sin()/M for i in range(M)] for k in range(h+1)]))
def column(n):
    NR,h,h1,ch=G['NR'],G['h'],G['h1'],G['ch']; out=[]; z=arb(0)
    def mu_(c,q,s): p,d=s[q]; r=lau(c)*p; m=len(c)-1+d; return [r[m]]+[2*r[m+k] for k in range(1,m+1)]
    Tn=[z]*n+[arb(1)]
    for s in G['sl']:
        v=mu_(tdiv(tint(mu_(Tn,0,s))),1,s); e=[-x for x in v]; e+=[z]*(n+1-len(e)); e[n]+=1; L=tint(mu_(e,2,s)); g=mu_(tdiv(tint(mu_(L,3,s))),1,s); A,B,C=mu_(g,4,s),mu_(L,5,s),mu_(e,6,s); k=max(len(A),len(B),len(C)); r=A+[z]*(k-len(A))
        for i,x in enumerate(B): r[i]+=x
        for i,x in enumerate(C): r[i]+=x
        out.append(r)
    nc=max(map(len,out)); X_=arb_mat([r+[z]*(nc-len(r)) for r in out]); R,I=G['C']*X_,G['Sn']*X_; cn=ch[n]; mid=np.zeros((2,h1+1,NR)); rd=arb(0); dr=arb(0); Kn=arb(0)
    for k in range(h+1):
        w=2 if k else 1
        for zi,Y in enumerate((R,I)):
            for j in range(nc):
                v=Y[k,j]*ch[j]/cn
                if j>=NR: dr+=abs(v)*w
                elif k<=h1: f=float(v.mid()); mid[zi,k,j]=f; rd+=abs(v-arb(f))*w; Kn+=abs(v)*w
                else: rd+=abs(v)*w
    return mid,u(rd),u(dr),u(Kn)
if __name__=='__main__':
    a=sys.argv; t0=time.time(); J=json.load(open(a[2])); semi=(int(a[4]),int(a[5])); NR,M,h1,npr=map(int,a[6:10]); N,prec=map(int,a[10:12]) if len(a)>10 else (320,170); cut=float(a[12]) if len(a)>12 else 1e-21; test=a[13:]==['test']; bb,s1=tuple(J['b']),tuple(J['semi']); st=J['strip'][0]/J['strip'][1]; h=(M-1)//2; assert M%2==1
    with Pool(npr,sl.init,(a[1],s1,N,prec)) as p: r=p.map(multipliers,[(i,M,cut,semi,test) for i in range(M)],chunksize=2)
    fc.setup(bb,s1,120); em=u(fc.X.etamax); mm=[x[0] for x in r]; ce=[chain(x[1],x[2],em) for x in r]; Lam=sl.lebesgue(M); dm=Lam*max(c[1] for c in ce); nm=[0. if test and k in('m5','m6') else J['norm_D1'][k] for k in ('q','i0','m3','gq','m5','m6','m7')]; BK=chain(nm,[0]*7,em)[0]; al=4*BK*np.exp(-st*h)/(1-np.exp(-st)); d_op=(dm+al)*(1+1e-9); rho=fc.rho_of(bb,semi)
    print('multipliers at %d nodes: max degrees %s, max coefficient norms %s, max errors %s  %.0fs'%(M,[max(len(x[0][q]) for x in r)-1 for q in range(7)],['%.3g'%max(x[1][q] for x in r) for q in range(7)],['%.0e'%max(x[2][q] for x in r) for q in range(7)],time.time()-t0)); print('operator error: multipliers %.2e (Lebesgue %.2f), aliasing %.2e (B_K=%.2e on |Im S|<=%.2f)'%(dm,Lam,al,BK,st),flush=True)
    Kh=np.zeros((2,h1+1,NR,NR)); rd=np.zeros(NR); dr=np.zeros(NR); Kn=np.zeros(NR)
    with Pool(npr,init,(mm,M,NR,h1,bb,s1,semi,130+int(NR*float(rho.log().mid())/np.log(2)))) as pool:
        for n,(m,r1,r2,r3) in enumerate(pool.imap(column,range(NR),chunksize=4)): Kh[:,:,:,n]=m; rd[n],dr[n],Kn[n]=r1,r2,r3
    mu=sl.cb.approx(a[1],s1,150)[1]; np.savez(a[3],Kre=Kh[0],Kim=Kh[1],d_op=d_op,drop=dr,round=rd,rho=float(rho.mid()),semi=semi,b=bb,mu=float(mu),mu_lo=float((mu-arb(float(mu))).mid())); q=[0,NR//4,NR//2,3*NR//4,NR-1]
    print('NR=%d M=%d h1=%d: d_op %.2e; round max %.2e; drop at n=%s: %s;  max_n sum_k|K_k e_n| %.3g   %.0fs'%(NR,M,h1,d_op,rd.max(),q,['%.0e'%dr[i] for i in q],Kn.max(),time.time()-t0))
