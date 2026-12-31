import numpy as np, sys
from skel import *; from solve import *
def analyse(S,sol,par,V,verbose=True,maxev=60):
    """follow w,w2 forward and w',w2' backward and report section crossings"""
    res={}
    ns=9
    def follow(name,kind,towards,sgn):
        z,mu=S.manifold(V[name],par,kind,np.array(towards))
        o=np.zeros((maxev,4));f=np.zeros(4)
        n=flow_events(z[0],z[1],par,sgn,S.secx,S.secy-S.win,S.secy+S.win,maxev,20000,5.0,o,f)
        return o[:n],f
    pt=lambda a: (S.secx[AI[a]],S.secy[AI[a]])
    res['w']=follow('I','u',pt(('I','S1')),1.0)
    res['w2']=follow('I','u',pt(('I','S2')),1.0)
    res["w'"]=follow("I'",'s',pt(('S2',"I'")),-1.0)
    res["w2'"]=follow("I'",'s',pt(('S1',"I'")),-1.0)
    return res
if __name__=='__main__':
    c=[-1,0,1]; l=[2,1,2.2]; eta=float(sys.argv[1]) if len(sys.argv)>1 else 12.0; X=0.05; kap=0.5
    if len(sys.argv)>4: l=[float(t) for t in sys.argv[2:5]]
    S=Skel(c,l,0.15,0.15); sol=Solver(S)
    x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
    print('x1,x2,y1,z1',x1,x2,y1,z1)
    al,par,V,D,r=solve(sol,x1,x2,y1,z1)
    print('residual',r,'|alpha|',np.abs(al).max()); print('alpha',al)
    # direct check of the five connections : follow separatrices
    pt=lambda a: (S.secx[AI[a]],S.secy[AI[a]])
    def hits(name,kind,towards,sgn,m=8):
        z,mu=S.manifold(V[name],par,kind,np.array(pt(towards)))
        o=np.zeros((m,4));f=np.zeros(4)
        n=flow_events(z[0],z[1],par,sgn,S.secx,S.secy-S.win,S.secy+S.win,m,20000,5.0,o,f)
        return [(ARROWS[int(o[i,0])],o[i,1]) for i in range(n)],f
    print('E  from S2:',hits('S2','u',('S2',"I'"),1.0,3)[0]); print('W^s(S1):',hits('S1','s',('I','S1'),-1.0,1)[0])
    print('E2 from M :',hits('M','u',('M','I'),1.0,2)[0]); print('W^s(S2) from I:',hits('S2','s',('I','S2'),-1.0,1)[0])
    print('E3 from S1:',hits('S1','u',('S1',"I'"),1.0,2)[0]); print("W^s(M'):",hits("M'",'s',("I'","M'"),-1.0,1)[0])
    R=analyse(S,sol,par,V)
    for k in R:
        o,f=R[k]
        print(k,'final',f,' route:',' '.join('%s%s'%(ARROWS[int(e[0])][0],ARROWS[int(e[0])][1]) for e in o))
    np.save('al_%g.npy'%eta,np.concatenate([par,[x1,x2,y1,z1]]))
