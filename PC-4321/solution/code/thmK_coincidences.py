#!/usr/bin/env python3
"""Corollary K6 (BTZxS2 throats, units B=1): values h at which one of (P1),(P2),(P3) holds with an ODD l and also (CS) (any l') or (CS0).
usage: thmK_coincidences.py LAM2 N LMAX NP      LAM2=lambda^2 as a fraction; (P1)-(P3): n<=N, odd l<=LMAX; (CS): n'<=NP, every l' (for given h and n' (CS) is a quadratic equation for L'=l'(l'+1)); (CS0): all n'
Double-precision filter, then a test with 60 digits; hits of (P1),(P2) (H rational) are confirmed in exact arithmetic."""
import sys, math, numpy as np, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps=60; lam2=Fr(sys.argv[1]); N,LM,NP=map(int,sys.argv[2:5]); mu=2*math.sqrt(lam2/3); mum=2*mp.sqrt(mp.mpf(lam2.numerator)/lam2.denominator/3); tomp=lambda f: mp.mpf(f.numerator)/f.denominator
def Pvalues(n,l):
    La=l*(l+1); nn=n*(n+1)
    if n>=2: yield 'P1',Fr(4*La,2*n*(n-1)+La),None
    yield 'P2',Fr(4*La,2*(n+1)*(n+2)+La),None
    a=Fr(2*nn+La,2)**2-nn-Fr(La,2); b=-4*La*Fr(2*nn+La,2)-Fr(4*nn,3)+4*La; c=Fr(4*La*La-8*La); disc=b*b-4*a*c      # (P3) as a quadratic equation a H^2+b H+c=0
    if disc>=0:
        for s in (1,-1): yield 'P3',(-tomp(b)+s*mp.sqrt(tomp(disc)))/(2*tomp(a)),(a,b,c)
def sqrt_fr(f):
    p,q=math.isqrt(f.numerator),math.isqrt(f.denominator); return Fr(p,q) if p*p==f.numerator and q*q==f.denominator else None
def exact(H,sh,nu,Lp):
    """q(nu h)=0 for rational H: q=R+S*mu*h with rational R,S and (mu h)^2=4 lam2 H/3"""
    K=(2-H/2)*Lp; y2=nu*nu*H; R=K*K-2*K*(y2+2-H/2)+(y2-H)*y2; S=nu*(-2*K+2*(y2-H)); r=sqrt_fr(4*lam2*H/3); return (R+S*sh*r==0) if r is not None else (R==0 and S==0)
nps=np.arange(1,NP+1); hits={}; cnt=0; seen=set()
for n in range(1,N+1):
    for l in range(1,LM+1,2):
        for kind,H_,_ in Pvalues(n,l):
            Hm=tomp(H_) if isinstance(H_,Fr) else H_
            if not (mp.mpf(4)/3+mp.mpf(10)**-40<Hm<4-mp.mpf(10)**-40): continue
            cnt+=1; H=float(Hm); hits_=[]
            for sh in (1,-1):
                h=sh*math.sqrt(H); hm=sh*mp.sqrt(Hm)
                for typ,nu in (('CS+',nps),('CS-',-(nps+1))):
                    y=nu*h; A=y*y+mu*y+2-H/2; D=A*A-(y*y-H)*(y*y+2*mu*y)
                    for s in (1,-1):
                        L=(A+s*np.sqrt(np.maximum(D,0)))/(2-H/2); lp=(-1+np.sqrt(np.maximum(1+4*L,0)))/2
                        for i in np.where((D>=-1e-9*A*A)&(lp>0.5)&(abs(lp-np.round(lp))<1e-7*np.maximum(1,lp)))[0]:
                            j=int(round(lp[i])); nui=int(nu[i]); ym=nui*hm; K=(2-Hm/2)*j*(j+1); v=K**2-2*K*(ym**2+mum*ym+2-Hm/2)+(ym**2-Hm)*(ym**2+2*mum*ym)
                            if abs(v)<mp.mpf(10)**-45*K**2:
                                if isinstance(H_,Fr): assert exact(H_,sh,nui,j*(j+1))
                                hits_.append(('h>0 ' if sh>0 else 'h<0 ')+"%s n'=%d l'=%d"%(typ,int(nps[i]),j))
                if lam2!=0:                                                     # (CS0): h n'=-2mu or h(n'+1)=2mu
                    x=-2*mum/hm; 
                    for t,typ in ((x,0),(-x,1)):
                        if t>typ+mp.mpf(1)/2 and abs(t-mp.nint(t))<mp.mpf(10)**-45: hits_.append(('h>0 ' if sh>0 else 'h<0 ')+"CS0 n'=%d"%(int(mp.nint(t))-typ))
            if hits_:
                key=str(H_) if isinstance(H_,Fr) else mp.nstr(Hm,20); e=hits.setdefault(key,[Hm,[],set()]); e[1].append('%s n=%d l=%d'%(kind,n,l)); e[2]|=set(hits_)
print("lambda^2=%s: %d values of H=h^2 in (4/3,4) from (P1)-(P3) with n<=%d and odd l<=%d; (CS) with n'<=%d: %d values of H with a coincidence"%(lam2,cnt,N,LM,NP,len(hits)))
for k,(Hm,p,c) in sorted(hits.items(),key=lambda t:t[1][0]): print('  H=%s = %s : %s | %s'%(k,mp.nstr(Hm,8),', '.join(p[:4])+(' ... (%d)'%len(p) if len(p)>4 else ''),', '.join(sorted(c)[:6])+(' ... (%d)'%len(c) if len(c)>6 else '')))
