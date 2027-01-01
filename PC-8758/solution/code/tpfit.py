#!/usr/bin/env python3
"""Step T: slow amplitude in ln P and in ln|S_q| for polymers at temperature T against T=0 (common random numbers, paired jackknife errors), and the same numbers for evaporation against the pure models.
 P: ln P(T)/P(0) = R + b k^ws + c k^2 + e k^4 (prior .3) + (f + g k^2..)K4 terms: K4 k^w, K4 k^4 (.3), optional iso k^w (prior pw).  S: ln S_q(T)/S_q(0) = r_q (2 pi/L)^ws + c_q (q/L)^w + d_q (q/L)^4 (prior 5).
 usage: tpfit.py D L-list tags ws w kmax lb [dir] [pw]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from tpratio import paired
D=int(sys.argv[1]); Ls=[int(x) for x in sys.argv[2].split(',')]; tags=sys.argv[3].split(','); WS=[float(x) for x in sys.argv[4].split(',')]; w=float(sys.argv[5]); km=float(sys.argv[6]); lb=float(sys.argv[7]); dr=sys.argv[8] if len(sys.argv)>8 else './data/tp'; pw=float(sys.argv[9]) if len(sys.argv)>9 else 0.
def solve(A,pr,y,C):
    Ci=np.linalg.inv(C); N=A.T@Ci@A+np.diag(pr); V=np.linalg.inv(N); b=V@(A.T@Ci@y); r=y-A@b; return b,V,r@Ci@r+(pr*b*b).sum(),len(y)-(pr==0).sum()
def shr(Z,e,lam): c=(Z.T@Z)/np.outer(e,e); return ((1-lam)*c+lam*np.eye(len(e)))*np.outer(e,e)
P={L:paired(D,L,tags,dr=dr) for L in Ls}
for ws in WS:
    print(f'd={D} slow k^{ws}, fast k^{w}, k <= {km}, blocks >= {lb:g}, prior of isotropic k^w {pw or "term absent"}')
    for t in tags:
        ys=[];K=[];K4=[];Cb=[]; yS=[];q_=[];L_=[];CS=[]
        for L in Ls:
            nm,o=P[L]; v,e,Z=o[t]; n2=np.array([sum(int(x)**2 for x in n[1:].split('.')) if n[0]=='P' else 0 for n in nm]); n4=np.array([sum(int(x)**4 for x in n[1:].split('.')) if n[0]=='P' else 0 for n in nm]); k=2*np.pi*np.sqrt(n2)/L
            i=[j for j in range(len(nm)) if nm[j][0]=='P' and k[j]<=km+1e-9]; ys+=list(v[i]);K+=list(k[i]);K4+=list(n4[i]/n2[i]**2-3/(D+2));Cb.append(shr(Z[:,i],e[i],.3))
            j=[a for a in range(len(nm)) if nm[a][0]=='S' and L/int(nm[a][1:])>=lb and L%int(nm[a][1:])==0]
            if j: yS+=list(v[j]);q_+=[int(nm[a][1:]) for a in j];L_+=[L]*len(j);CS.append(shr(Z[:,j],e[j],.1))
        bd=lambda B:(lambda M:M)(np.block([[B[a] if a==b else np.zeros((len(B[a]),len(B[b]))) for b in range(len(B))] for a in range(len(B))])); y=np.array(ys);k=np.array(K);K4=np.array(K4); T=[(np.ones(len(k)),0),(k**ws,0),(k**2,0),(k**4,.3),(K4*k**w,0),(K4*k**4,.3)]+([(k**w,pw)] if pw else [])
        A=np.array([a for a,_ in T]).T; pr=np.array([1/p**2 if p else 0 for _,p in T]); b,V,c2,nd=solve(A,pr,y,bd(Cb)); c0=solve(np.delete(A,1,1),np.delete(pr,1),y,bd(Cb))[2]
        q=np.array(q_);L=np.array(L_,float); qs=sorted(q_ for q_ in set(q) if (q==q_).sum()>=2); use=np.isin(q,qs); q=q[use];L=L[use];yy=np.array(yS)[use];CC=bd(CS)[np.ix_(use,use)]; cols=[];ps=[]
        for a in qs: I=(q==a)*1.; cols+=[I*(2*np.pi/L)**ws,I*(q/L)**w,I*(q/L)**4]; ps+=[0,1/2.**2,1/5.**2]
        s,Vs,cs,ns=solve(np.array(cols).T,np.array(ps),yy,CC)
        print(f'  {t}: ln P: R {b[0]:+.3f} b_P {b[1]:+.3f}({V[1,1]**.5:.3f}) chi2 {c0:.0f} -> {c2:.0f}/{nd} | r_q: '+' '.join(f'S{a} {s[3*i]:+.3f}({Vs[3*i,3*i]**.5:.3f})' for i,a in enumerate(qs))+f' chi2 {cs:.0f}/{ns} | r/b: '+' '.join(f'{s[3*i]/b[1]:+.2f}({abs(Vs[3*i,3*i]**.5/b[1]):.2f})' for i,a in enumerate(qs)))
