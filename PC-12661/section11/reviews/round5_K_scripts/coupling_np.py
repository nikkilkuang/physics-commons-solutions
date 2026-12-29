# own test of the division in B1a "Used in" (which of (N1)-(N5) need Y <= 2 Y_max), in log scale; own choice of varpi and c_M
import numpy as np
rng=np.random.default_rng(20261229)
def varpi(t): # convex, 0 for t<=0, t-1/2 for t>=1: varpi = t^2/2 on [0,1]
    return np.where(t<=0,0,np.where(t>=1,t-.5,t*t/2)), np.clip(t,0,1)
tq=np.linspace(1,2,8001); cq=1+(tq-1)-(tq-1)**2/2         # c_M(M t)/M on [1,2], =1.5 afterwards, = t before
def logG_and_g(lY,lM,ga):
    """log G_gamma(Y) - gamma log M  and g(Y), Y = exp(lY)"""
    ly=lY-lM                                                  # log(Y/M)
    if ly<=0: return ga*ly, 1.
    f=np.log(ga)+(ga-1)*np.log(cq); h=tq[1]-tq[0]
    y=np.exp(min(ly,700.))
    if y<2:
        t=np.linspace(1,y,4001); c=1+(t-1)-(t-1)**2/2; ff=np.log(ga)+(ga-1)*np.log(c); w=np.full(len(t),t[1]-t[0]); w[0]=w[-1]=w[0]/2; m=ff.max(); I=m+np.log((np.exp(ff-m)*w).sum()); cY=c[-1]
    else:
        w=np.full(len(tq),h); w[0]=w[-1]=h/2; m=f.max(); I=m+np.log((np.exp(f-m)*w).sum()); cY=1.5
        rest=np.log(ga)+(ga-1)*np.log(1.5)+(ly+np.log1p(-2*np.exp(-ly)) if ly>np.log(2)+1e-12 else -np.inf); I=np.logaddexp(I,rest)
    lG=np.logaddexp(0.,I); return lG, np.exp(ly+(ga-1)*np.log(cY)-lG)      # G'(Y) = gamma c^(gamma-1), g = Y G'/(gamma G)
def coupling(lY,ld,lM,ga,lam):
    lG,g=logG_and_g(lY,lM,ga); lcalG=ga*(lM-ld)-ga*lam+lG
    if lcalG<np.log(2): Gc=np.exp(lcalG); v,dv=varpi(Gc-1); lN=ld+np.log1p(v)/ga; w=float(dv*Gc/(1+v))
    else: lN=ld+(lcalG+np.log1p(-.5*np.exp(-lcalG)))/ga; w=1/(1-.5*np.exp(-lcalG))
    return lN,w,g,lcalG
bad=dict(low=0,up_in=0,n2_in=0,w=0,g=0,k=0,y=0,n5=0); viol_up=viol_n2=0; n=0; ndeg=0; first_up=[]; first_n2=[]
for _ in range(400):
    M=np.exp(rng.uniform(.05,7)); d=min(M/2,1)*np.exp(-rng.uniform(.01,7)); ja=rng.uniform(1,60); R=np.exp(rng.uniform(1,60)); lYm=np.log(8*R)+2*ja; lM,ld=np.log(M),np.log(d); lam1=np.log(2*M/d)+1
    ga=10.
    while (np.log(4*ga)+lYm-lM)/ga>np.log(1.25): ga*=1.02     # gamma_0 of 4.2
    for lY in np.concatenate([rng.uniform(ld-5,lYm+np.log(2),12),rng.uniform(ld,lM+1,6),rng.uniform(lYm,lYm+20*ga,8)]):
        inside=lY<=lYm+np.log(2)
        for lam in (0.,rng.uniform(0,lam1),lam1,rng.uniform(lam1,3*lam1)):
            lN,w,g,lc=coupling(lY,ld,lM,ga,lam); n+=1; e=1e-9
            bad['low']+=lN<ld-e; bad['w']+=not(-e<=w<=2+e); bad['g']+=not(0<g<=1+1e-6); bad['k']+=abs(1-w*g)>1+1e-6; bad['y']+=(w>0 and lY<=ld)
            if lam==0 and ld+np.log(2)<=lY<=lM: ndeg+=1; bad['n5']+=not(lc>=ga*np.log(2)-1e-9 and abs(g-1)<1e-12 and -1e-12<=w-1<=2**-ga+1e-12)
            up=lN>np.log(3*M)+e; n2=lam>=lam1 and (lN>ld+e or w>0)
            if inside: bad['up_in']+=up; bad['n2_in']+=n2
            else:
                viol_up+=up; viol_n2+=n2
print('evaluations',n,' (N5) cases',ndeg); print('violations of the properties that are said to hold for every Y > 0: ',{k:int(bad[k]) for k in('low','w','g','k','y','n5')})
print('violations of N<=3M and of N=delta,w=0 for lambda>=lambda_1 with Y<=2Y_max:',int(bad['up_in']),int(bad['n2_in'])); print('same with Y>2Y_max (so these two do need a bound):',int(viol_up),int(viol_n2))
