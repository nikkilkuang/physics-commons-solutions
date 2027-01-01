"""nonlinear Einstein-frame system with DeTurck term, in the E-frame; fields: g_ab (jets), phi, A, q ; reference connection given"""
import numpy as np
from ops import *
from u1solver import conn,inv3
def einstein(jg,jp,jA,jq,ref):
    """jg (6,13,P) order 11,12,13,22,23,33 ; jp (13,P); jA (3,4,P) at least; jq (4,P). returns E_ab(3,3,P),E_phi,E_A(3,P),E_q  (real or complex)"""
    j=np.zeros((10,13,jg.shape[2]),np.result_type(jg,jp,jA,jq)); j[1:7]=jg; g,dg,gi,det,U,dU=conn(j); df=jp[1:4]; ddf=jp[4:].reshape(3,3,-1); A=jA[:,0]; dA=np.moveaxis(jA[:,1:4],1,0); z=np.exp(-jp[0]); z2=z*z
    Ric=es('aabcN->bcN',dU)-es('baacN->bcN',dU)+es('aadN,dbcN->bcN',U,U)-es('abdN,dacN->bcN',U,U)-es('abd,adcN->bcN',cs,U)
    B,dB=ref; X=es('abN,cabN->cN',gi,U-B); dgi=-es('acN,ecdN,dbN->eabN',gi,dg,gi); dX=es('eabN,cabN->ecN',dgi,U-B)+es('abN,ecabN->ecN',gi,dU-dB)
    nX=dX+es('cadN,dN->acN',U,X); nXl=es('acN,cbN->abN',nX,g); A2=es('abN,aN,bN->N',gi,A,A)
    S=1.5*df[:,None]*df[None]+(2*z**3-1.5*z**4)*g-6*z2*A[:,None]*A[None]; E=Ric-.5*(nXl+np.swapaxes(nXl,0,1))-S
    Eph=-.5*(es('abN,abN->N',gi,ddf-es('cabN,cN->abN',B,df))-(-2*z**3+2*z**4+4*z2*A2))
    F=dA-np.swapaxes(dA,0,1)-es('abc,cN->abN',cs,A); sq=np.sqrt(det); cur=.5*es('cab,abN->cN',eps,F)/sq; EA=OR*es('abN,bN->aN',g,cur)-2*z2*A+jq[1:4]
    dls=.5*es('abN,cabN->cN',gi,dg); w=es('abN,bN->aN',gi,A); dw=es('eabN,bN->eaN',dgi,A)+es('abN,ebN->eaN',gi,dA); Eq=-(es('aaN->N',dw)+es('aN,aN->N',dls-2*df,w))
    return E,Eph,EA,Eq
def base_jets(j):
    """jets of g=Gamma^2 gamma, phi, A from the jets of Gam,gamma,A"""
    G=j[0]; f=G[0]; d=G[1:4]; dd=G[4:].reshape(3,3,-1); F=f*f; dF=2*f*d; ddF=2*f*dd+2*d[:,None]*d[None]; jg=np.empty((6,13,j.shape[2]))
    for i in range(6):
        h=j[1+i]; jg[i,0]=F*h[0]; jg[i,1:4]=F*h[1:4]+dF*h[0]; jg[i,4:]=(F*h[4:].reshape(3,3,-1)+dF[:,None]*h[1:4][None]+h[1:4][:,None]*dF[None]+ddF*h[0]).reshape(9,-1)
    jp=np.empty((13,j.shape[2])); jp[0]=np.log(f); jp[1:4]=d/f; jp[4:]=(dd/f-d[:,None]*d[None]/f**2).reshape(9,-1); return jg,jp,j[7:10,:4]
