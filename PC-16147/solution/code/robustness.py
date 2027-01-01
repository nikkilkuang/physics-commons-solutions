"""Variations of the fit that are NOT used for the quoted central values (see the rule in log.md).
usage: robustness.py d [--irr A2,E,T1,T2,A1] [--ext]"""
import argparse, numpy as np
from scipy.optimize import least_squares
from analyze import *
import fit_all
from fit_all import gather, CHI
from fit_harm import design
from final_exponents import RULE
def fit(k,r,J,P,b,freeP=False,decay=False,freeb=False):
    if len(k)<20 or np.log(k[-1]/k[0])<1.2*P: raise ValueError("range too short")
    x=np.log(k); x0=x.mean(); y=np.log(r); n=2+2*J
    def f(p):
        q=n; PP=P
        if freeP: PP=P*np.exp(p[q]); q+=1
        g=1.0
        if decay: g=np.exp(-p[q]*(x-x0)); q+=1
        bb=p[q] if freeb else b
        return np.log(np.maximum(np.exp(p[0]+p[1]*(x-x0))*(1+g*(design(x,J,PP)@p[2:n]))+bb,1e-6))-y
    b0=[]; 
    if J:      # start from the best fit at fixed period
        s0=least_squares(lambda p:np.log(np.maximum(np.exp(p[0]+p[1]*(x-x0))*(1+design(x,J,P)@p[2:])+b,1e-6))-y,np.concatenate([[y.mean(),0.45],np.zeros(2*J)])).x
    else: s0=np.array([y.mean(),0.45])
    p0=np.concatenate([s0,[0.0]*freeP,[0.0]*decay,[b]*freeb]); s=least_squares(f,p0); dof=max(len(k)-len(p0),1); cov=np.linalg.pinv(s.jac.T@s.jac)*(s.fun@s.fun)/dof
    return s.x[1],np.sqrt(cov[1,1]),np.sqrt(s.fun@s.fun/len(k)),s.x[n:]
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('--irr',default='A2,E,T1,T2,A1'); ap.add_argument('--ext',action='store_true'); a=ap.parse_args(); d=a.d; fit_all.EXT=a.ext; P=np.log(3)/DH[d]; bn=(d-2)/(4*np.pi); C1=RULE[d][1]; C2=RULE[d][2]; Clow={6:0.5,8:0.40,10:0.335}[d]
    print(f"d/R={d}: 1+D_H={1+DH[d]:.4f}. Fits with J=2 (unless noted), K_min=300, C={C1} | C={C2}; residual errors in units of 1e-4 in brackets\n| variation | "+' | '.join(a.irr.split(','))+" |\n|---|"+'---|'*len(a.irr.split(',')))
    G={}
    def row(name,fun):
        c=[]
        for irr in a.irr.split(','):
            o=[]
            for C in ((C1,C2) if 'low' not in name else (Clow,)):
                try: s,e,rms,ex=fun(irr,C); o.append(f"{1+s:.4f}({e*1e4:.0f})"+(f" [{', '.join('%.3f'%v for v in ex)}]" if len(ex) else ''))
                except Exception as err: o.append('-')
            c.append(' / '.join(o))
        print(f"| {name} | "+' | '.join(c)+" |",flush=True)
    def g(irr,C,lo=300,hi=1.2e7,pd=24):
        key=(irr,C,lo,hi,pd); 
        if key not in G: G[key]=gather(d,irr,C,lo,hi,pd)
        return G[key]
    kmax=max(g(a.irr.split(',')[0],C1)[0])
    row('reference (J=2)',lambda i,C:fit(*g(i,C)[:2],2,P,CHI[i]*bn))
    row('J=1',lambda i,C:fit(*g(i,C)[:2],1,P,CHI[i]*bn)); row('J=4',lambda i,C:fit(*g(i,C)[:2],4,P,CHI[i]*bn)); row('no modulation (J=0)',lambda i,C:fit(*g(i,C)[:2],0,P,CHI[i]*bn))
    row('free period [ln(P/P0)]',lambda i,C:fit(*g(i,C)[:2],2,P,CHI[i]*bn,freeP=True)); row('modulation ~ K^-delta [delta]',lambda i,C:fit(*g(i,C)[:2],2,P,CHI[i]*bn,decay=True))
    row('no sector correction',lambda i,C:fit(*g(i,C)[:2],2,P,0.0)); row('free sector term [b; predicted %.3f*chi]'%bn,lambda i,C:fit(*g(i,C)[:2],2,P,CHI[i]*bn,freeb=True))
    row('without the top factor 10 in K',lambda i,C:fit(*g(i,C,300,kmax/10)[:2],2,P,CHI[i]*bn)); row('K_min=1e4',lambda i,C:fit(*g(i,C,1e4)[:2],2,P,CHI[i]*bn))
    row(f'low C={Clow}, full correction',lambda i,C:fit(*g(i,C)[:2],2,P,CHI[i]*bn)); row(f'low C={Clow}, no correction',lambda i,C:fit(*g(i,C)[:2],2,P,0.0))
