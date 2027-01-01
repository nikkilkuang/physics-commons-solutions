"""Exhaustive evaluation of published one-copy inequalities.
(1) The Zhang-Yeung inequality and the inequality of Makarychev, Makarychev, Romashchenko and Vereshchagin (MMRV) on all orbits:
   ZY:  [a,b,c,d] + q(a,b,c) >= 0      M1:  [a,b,c,d] + q(a,b,z) >= 0      M2:  [a,c,b,d] + q(a,b,z) >= 0
with q(a,b,z) = I(a;b|z)+I(a;z|b)+I(b;z|a) and the Ingleton expression [a,b,c,d] = -I(a;b)+I(a;b|c)+I(a;b|d)+I(c;d); M1, M2 are the forms used in arXiv:2509.12439
and arXiv:2512.23316.  a,b,c,d,z run over all nonempty subsets of {1..5}, overlaps allowed.  For fixed (a,b) the minima over z and over (c,d) are independent,
so the search is exhaustive and fast.  It does not use the C program simplest.c and is a cross-check of its result for ZY.
(2) The four five-variable inequalities of arXiv:2509.12439, claim with label claim:i-iv, item (iii) (partition <x,y|abc>), on the orbits that ZY does not exclude:
   I(a;x|c)+I(a;b|x)+I(a;b|y)+I(c;y) + {I(b;x|ac) or I(b;y|ac)} + {I(c;x|ab) or I(c;y|ab)} >= I(a;b)
Not used in the proofs.
usage: python3 mmrv.py [processes]"""
import json,os,sys,time
import numpy as np
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','enum'))
from shannon import CARDLEX
def job(e):
    f=np.zeros(32,dtype=np.int64); f[CARDLEX]=e['h']; s=np.arange(1,32); xy=s[:,None]|s[None,:]; xyz=xy[:,:,None]|s
    F=f[xy]; I=f[s][:,None]+f[s][None,:]-F; J=F[:,None,:]+F[None,:,:]-f[xyz]-f[s]               # I[x,y]=I(x;y),  J[x,y,z]=I(x;y|z)
    q=J+np.einsum('azb->abz',J)+np.einsum('bza->abz',J); Q=q.min(axis=2)                         # q[a,b,z]
    ing=-I[:,:,None,None]+J[:,:,:,None]+J[:,:,None,:]+I[None,None,:,:]                           # ing[a,b,c,d]=[a,b,c,d]
    return e['id'],[min(0,int(m)) for m in ((ing.min(axis=3)+q).min(),(ing.min(axis=(2,3))+Q).min(),(np.einsum('acbd->abcd',ing).min(axis=(2,3))+Q).min())]
def job3(e):
    f=np.zeros(32,dtype=np.int64); f[CARDLEX]=e['h']; s=np.arange(1,32); a,b,c,x=np.meshgrid(s,s,s,s,indexing='ij'); I=lambda p,q,r: f[p|r]+f[q|r]-f[p|q|r]-f[r]
    X=I(a,x,c)+I(a,b,x); Y=I(a,b,x)+I(c,x,0*x); T=(I(b,x,a|c),I(c,x,a|b)); ab=I(a,b,0*a)[:,:,:,0]; out=[]          # x and y can be minimised separately
    for v in range(4):
        A,B=X,Y
        for k in (0,1): A,B=(A+T[k],B) if v>>k&1 else (A,B+T[k])
        out.append(int((A.min(axis=3)+B.min(axis=3)-ab).min()))
    return e['id'],out
if __name__=='__main__':
    t=time.time(); cls=json.load(open(os.path.join(H,'../data/classification.json')))
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 8) as P: R=dict(P.imap_unordered(job,cls,chunksize=8)); W=dict(P.imap_unordered(job3,[e for e in cls if R[e['id']][0]==0],chunksize=2))
    ex=[{e['id'] for e in cls if R[e['id']][k]<0} for k in range(3)]; zy={e['id'] for e in cls if (e['certificate'] or {}).get('name')=='ZY'}; bbs={e['id']:e['bbs'] for e in cls}
    print('orbits excluded: ZY %d, M1 %d, M2 %d ; ZY set equals the set in classification.json: %s'%(*map(len,ex),ex[0]==zy))
    print('types excluded by M1 but not by ZY:',sorted(bbs[i] for i in ex[1]-ex[0]),'; by M2 but not by ZY:',sorted(bbs[i] for i in ex[2]-ex[0]),'; by ZY but not by M2:',sorted(bbs[i] for i in ex[0]-ex[2]))
    print('minimum on the entropic orbits:',min(min(R[e['id']]) for e in cls if e['status']=='entropic'),' time %.0f s'%(time.time()-t))
    print('four inequalities of item (iii) on the %d orbits that ZY does not exclude: smallest value %d'%(len(W),min(min(v) for v in W.values())))
    assert len(W)==165 and min(min(v) for v in W.values())==0
    assert list(map(len,ex))==[1155,1155,1156] and ex[0]==zy==ex[1] and {bbs[i] for i in ex[2]-ex[0]}=={729} and not ex[0]-ex[2] and min(min(R[e['id']]) for e in cls if e['status']=='entropic')==0; print('the numbers quoted in solution.md are confirmed')
