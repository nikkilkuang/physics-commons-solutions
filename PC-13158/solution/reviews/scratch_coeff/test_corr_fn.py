# check of the chiral correlators with chi insertions against conformal Ward identities (numerical derivatives)
from trilib import *
mp.mp.dps=90
def ward(mode,ch,m_in,x,mask,z):
    c=consts(x); q=c['q']; a=c['a']; b=c['b']; hs=mp.mpf(1)/16
    h0=[n*n*c['x']/2 for n in ch]
    hin=m_in**2*c['x']/2 if mode==0 else hs
    mout=m_in+sum(ch); hout=mout**2*c['x']/2 if mode==0 else hs
    def base(z):
        r=mp.mpf(1)
        for i in range(3):
            r*=mp.power(z[i],c['x']*ch[i]*m_in) if mode==0 else mp.power(z[i],-h0[i])
            for j in range(i+1,3):
                if mode==0: r*=mp.power(z[i]-z[j],c['x']*ch[i]*ch[j])
                else: r*=mp.power((mp.sqrt(z[i])-mp.sqrt(z[j]))/(mp.sqrt(z[i])+mp.sqrt(z[j])),c['x']*ch[i]*ch[j])
        return r
    # C(mask,z): plane correlator with chi at the sites in mask
    dl=mp.mpf(10)**(-11)
    def C(mask,z):
        if mask==0: return base(z)
        i=max(k for k in range(3) if mask>>k&1); rest=mask^(1<<i)
        def sh(k,d):
            w=list(z); w[k]+=d; return C(rest,w)
        c0=C(rest,z)
        D=[(sh(k,dl)-sh(k,-dl))/(2*dl) for k in range(3)]
        D2=(sh(i,dl)-2*c0+sh(i,-dl))/dl**2
        # <out|T(z)..|in> = sum_j [h_j/(z-z_j)^2 + d_j/(z-z_j)] + b.../(z-zj)^4 + hin/z^2 + X/z ; 1/z falloff cancels: X=-sum d_j
        r=hin/z[i]**2*c0-sum(D)/z[i]
        for j in range(3):
            if j!=i:
                hj=h0[j]+(2 if rest>>j&1 else 0)
                r+=hj/(z[i]-z[j])**2*c0+D[j]/(z[i]-z[j])
                if rest>>j&1: r+=b/(z[i]-z[j])**4*C(rest^(1<<j),z)
        return r-a*D2
    # cylinder: z^2 chi - b/12 V
    import itertools
    sites=[k for k in range(3) if mask>>k&1]; tot=mp.mpf(0)
    for sub in itertools.product((0,1),repeat=len(sites)):
        m=0; f=mp.mpf(1)
        for s,k in zip(sub,sites):
            if s: m|=1<<k; f*=z[k]**2
            else: f*=-b/12
        tot+=f*C(m,z)
    return tot/base(z)
