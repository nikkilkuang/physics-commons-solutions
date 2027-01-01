# null test of the finite-part procedure: left factor = total derivative D_i X with the same pole order as the chi chi chi correlator,
# right factor = plain vertex operators. The connected integral must vanish.
import sys, time, pickle
from disc import *
import disc
quarter=mp.mpf(1)/4
def D(P,i,a13,a23,a12):
    """theta_i (Phi P)/Phi , theta=z d/dz=-(1-t^2)/4 d/dt ; Phi=t1^a13 t2^a23 u12^a12"""
    R=Pol()
    def put(k,v): R[k]=R.get(k,0)+v
    for (a,b,c),v in P.items():
        if i==0:
            f=-(a+a13)*quarter*v; put((a-1,b,c),f); put((a+1,b,c),-f)
            f=-(c+a12)*quarter*v; put((a,b,c-1),f); put((a,b,c+1),-f)
        else:
            f=-(b+a23)*quarter*v; put((a,b-1,c),f); put((a,b+1,c),-f)
            f=+(c+a12)*quarter*v; put((a,b,c-1),f); put((a,b,c+1),-f)
    return R
class NullChiral(Chiral):
    kind=None
    def corr(S,sites):
        if len(sites)==0: return one
        x=S.x; same=lambda i,k: 1 if S.cl[i]==S.cl[k] else 0
        a=(x*S.ch[0]*S.ch[2]*same(0,2),x*S.ch[1]*S.ch[2]*same(1,2),x*S.ch[0]*S.ch[1]*same(0,1))
        J,K,E=S.J,S.K,S.E; k=NullChiral.kind
        # exchange-symmetrised in sites 0,1 so that the labelled sum over regions is consistent
        X0=lambda i,o: {'JEE':J[i]*E[o]*E[2]*S.ch[i],'KJE':K[i]*J[o]*E[2]*S.ch[o],'CCJ':(S.C11(0,1)*S.C11(1,2)*J[i]*S.ch[i] if S.cl[0]==S.cl[1]==S.cl[2] else Pol()),'JE':J[i]*E[o]*S.ch[i]}[k]
        return D(X0(0,1),0,*a)+D(X0(1,0),1,*a)
if __name__=="__main__":
    n=int(sys.argv[2]); NullChiral.kind=sys.argv[1]; disc.Chiral=NullChiral
    ne=40; emin=mp.mpf(3)/(n-12); emax=mp.mpf('0.06'); eps=[emin*(emax/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]; l=[ld(e) for e in eps]
    ch=(1,1,1) if len(sys.argv)<4 else tuple(int(v) for v in sys.argv[3].split(','))
    t0=time.time(); o=disc.labelled('0.14',ch,[((0,1,2),())],n,n,l,l)
    pickle.dump(dict(eps=l,out=o,assign=[((0,1,2),())],charges=ch,n=n,ratio=1.0),open("disc_null%s%d.pkl"%(sys.argv[1],n),"wb"))
    print("null",sys.argv[1],n,"time",round(time.time()-t0),"raw sums",[mp.nstr(mp.mpf(float(v)),6) for v in o[0][::8]])
