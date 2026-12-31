# R13: model test of Proposition 6 (sides, sign of eps, uniqueness, densities), using t4_model
from t4_model import *
mp.dps=1200
import copy, math
def turns(m,v,w,arr,n=80,back=False):
    p=bwd(m,v,w,n) if back else fwd(m,v,w,n)
    return p
def run(l,eta,seed,delta=0.004):
    m0=Model([mpf(q) for q in l],delta=delta,seed=seed); setup(m0,eta)
    lg=m0.lam['S1']*m0.lam['S2']*m0.lam['M']; lgp=m0.lam['S1']*m0.lam['S2']*m0.lam["M'"]
    e0=exp(-mpf(eta)*2.2/min(l))   # small compared with the passing distances x1,x2
    out={}
    for sg in (1,-1):
        seqw=[];seqwp=[];c_events=0
        prev=None; prevp=None; prevs=None; prevE=None
        # logarithmic scan: ln ln(1/eps) uniformly
        N=1400
        lo,hi=math.log(float(-log(e0))),math.log(2300.0)
        pts=[lo+(hi-lo)*k/N for k in range(N+1)]
        for u in pts:
            eps=exp(-mpf(math.exp(u)))
            m=copy.copy(m0); m.b=dict(m0.b); m.b[("I'",'I')]=m0.b[("I'",'I')]+sg*eps
            # number of complete turns of w along gamma before it changes side at S1
            pw=fwd(m,'I','S1',70); 
            wl=walk(pw); 
            # count passages I->S1->M
            nt=0; i=0; seq=[q for q in wl if not isinstance(q,tuple)]
            for a,b,c in zip(seq,seq[1:],seq[2:]):
                if (a,b)==('I','S1'):
                    if c=='M': nt+=1
                    else: break
            pwp=bwd(m,'S2',"I'",70); seqb=[q[0][1] for q in pwp if isinstance(q[0],tuple)]
            ntp=0
            for a,b,c in zip(seqb,seqb[1:],seqb[2:]):
                if (a,b)==("I'",'S2'):
                    if c=="M'": ntp+=1
                    else: break
            # side of outgoing separatrix of S2 at S1, all later passages of arrow I->S1
            pe=fwd(m,'S2',"I'",70); sides=[int(mp.sign(q[1])) for q in pe if q[0]==('I','S1')]
            if prev is not None and nt!=prev: seqw.append((u,prev,nt))
            if prevp is not None and ntp!=prevp: seqwp.append((u,prevp,ntp))
            if prevE is not None and sides[:min(len(sides),len(prevE))]!=prevE[:min(len(sides),len(prevE))]: c_events+=1
            prev,prevp,prevE=nt,ntp,sides
        out[sg]=(seqw,seqwp,c_events,prev,prevp,prevE[:6])
    return lg,lgp,out
for l,eta,seed in (((3,1,4),40,1),((1.5,1,1.7),120,2)):
    lg,lgp,out=run(l,eta,seed)
    print('l',l,'eta',eta,'ln lam(gamma)=%.4f'%float(log(lg)),'|ln lam(gamma\')|=%.4f'%float(-log(lgp)),'phi=%.4f'%float(-log(lg)/log(lgp)))
    for sg in (1,-1):
        sw,swp,c,pn,pnp,sd=out[sg]
        print('  sign',sg,'changes of w: u=lnln(1/eps):',[round(q[0],3) for q in sw],'differences',[round(b[0]-a[0],3) for a,b in zip(sw,sw[1:])])
        print('          changes of w\':',[round(q[0],3) for q in swp],'differences',[round(b[0]-a[0],3) for a,b in zip(swp,swp[1:])])
        print('          changes of side of the outgoing separatrix of S2 at S1 while eps varies:',c,'; sides',sd)
