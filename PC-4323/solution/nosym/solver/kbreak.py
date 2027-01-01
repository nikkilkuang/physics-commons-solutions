"""Linearisation of the full system (Einstein-DeTurck, coupling xi) at a K-invariant background, in the sector of charge j under K=p d1+q d2 (complex perturbations e^{i j psi}).
Fields of a complex perturbation: Gam,g33,gp,A3 (frame charge 0), g3W,AW (1), g3B,AB (-1), gWW (2), gBB (-2);  modes z-monomials (m,n) with p(m+c)+q(n+c)=j."""
import os,sys,time
import numpy as np
from u1solver import *
from cont import fast_jac,res,newton,start,info
CF=[('Gam',0),('g33',0),('gp',0),('A3',0),('g3W',1),('AW',1),('g3B',-1),('AB',-1),('gWW',2),('gBB',-2)]
def tables(S,j,K):
    """jet tables for the charge classes c=-2..2 in the K-charge j; the class of charge c consists of the modes (m,n) with p(m+c)+q(n+c)=j"""
    T={};M={}
    p,q=S.p,S.q
    for c in (0,1,-1,2,-2):
        L=[]
        for mm in range(-K-4,K+5):
            if (j-p*mm)%q: continue
            nn=(j-p*mm)//q; m,n=mm-c,nn-c
            for l in range(0,(K-abs(m)-abs(n))//2+1): L.append((m,n,l))
        S.modes['tmp']=L; T[c]=S.build('tmp'); M[c]=L
    del S.modes['tmp']; return T,M
def pointwise(S,jb,ref,xi,B=18):
    """dE[(i,k)] = d residual / d jet component (i,k) at the nodes, (nb,10,N)"""
    P=[(i,k) for i in range(10) for k in range(13) if not (i>=7 and k>3)]; N=S.N; h=1e-30; dE=np.empty((len(P),10,N))
    for s in range(0,len(P),B):
        ch=P[s:s+B]; jc=np.tile(jb[:,:,None,:],(1,1,len(ch),1)).astype(complex)
        for r,(i,k) in enumerate(ch): jc[i,k,r]+=1j*h
        rr=tuple(np.tile(x[...,None,:],(1,)*(x.ndim-1)+(len(ch),1)).reshape(x.shape[:-1]+(-1,)) for x in ref)
        dE[s:s+B]=np.moveaxis(residual(jc.reshape(10,13,-1),rr,xi).imag.reshape(10,len(ch),N)/h,1,0)
    return P,dE
# real frame components from the complex ones: with W=E1-iE2: g13=(g3W+g3B)/2, g23=i(g3W-g3B)/2, A1=(AW+AB)/2, A2=i(AW-AB)/2, g11-g22-2i g12=gWW, g11-g22+2i g12=gBB, gp=(g11+g22)/2
COMB={'Gam':[('Gam',1)],'g33':[('g33',1)],'A3':[('A3',1)],'g11':[('gp',1),('gWW',.25),('gBB',.25)],'g22':[('gp',1),('gWW',-.25),('gBB',-.25)],'g12':[('gWW',.25j),('gBB',-.25j)],
      'g13':[('g3W',.5),('g3B',.5)],'g23':[('g3W',.5j),('g3B',-.5j)],'A1':[('AW',.5),('AB',.5)],'A2':[('AW',.5j),('AB',-.5j)]}
REAL=['Gam','g11','g12','g13','g22','g23','g33','A1','A2','A3']
def outcx(E): return {'Gam':E[6],'g33':E[5],'gp':(E[0]+E[3])/2,'A3':E[9],'g3W':E[2]-1j*E[4],'g3B':E[2]+1j*E[4],'gWW':E[0]-E[3]-2j*E[1],'gBB':E[0]-E[3]+2j*E[1],'AW':E[7]-1j*E[8],'AB':E[7]+1j*E[8]}
def Lmat(S,PE,T):
    P,dE=PE; off={}; k=0
    for f,c in CF: off[f]=(k,k+T[c].shape[2]); k+=T[c].shape[2]
    J=np.zeros((k,k),complex)
    for f,c in CF:
        dc=np.zeros((10,S.N,T[c].shape[2]),complex)
        for r,(i,kk) in enumerate(P):
            for b,co in COMB[REAL[i]]:
                if b==f: dc+=co*dE[r][:,:,None]*T[c][kk][None]
        cx=outcx(dc)
        for g,cg in CF: J[off[g][0]:off[g][1],off[f][0]:off[f][1]]=(np.conj(T[cg][0]).T*S.w)@cx[g]
    return J,off
def sector(S,jb,ref,xi,js,K):
    PE=pointwise(S,jb,ref,xi); out={}
    for j in js:
        if j not in S.__dict__.setdefault('_kt',{}): S._kt[j]=tables(S,j,K)
        J,off=Lmat(S,PE,S._kt[j][0]); im=np.abs(J.imag).max()/np.abs(J).max(); sg,ld=np.linalg.slogdet(J.real); sv=np.linalg.svd(J.real,compute_uv=False); ev=np.linalg.eigvals(J.real); ev=ev[np.argsort(abs(ev))][:3]
        out[j]=dict(n=len(J),imag=im,sign=sg,sv=sv[-2:],ev=ev)
    return out
if __name__=='__main__':
    # test: at AdS2xS^3 / electric member the zero modes of charge j come from so(4) (gauge) and from the moduli
    q,p,K=1,3,16; S=Sector(p,q,K); u0=S.project_fields(family_vals(S,1.0,1.0)); ref=refconn(S,u0); jb=S.jet(u0)
    for xi in (0.7,0.75,0.8,1.0):
        o=sector(S,jb,ref,xi,(0,1,2,3,4),K); print('xi',xi)
        for j,r in o.items(): print('  j=%d n=%d imag %.1e sign %+d smallest sv'%(j,r['n'],r['imag'],r['sign']),np.round(r['sv'],6),' ev',np.round(r['ev'],5))
