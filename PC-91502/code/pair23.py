# conditions (N1)-(N5) for the outer pair (r2,r3) of every matched triple (floating point, mpmath). usage: d part nparts [nmax]
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from firstorder import *
import mpmath as mp
mp.mp.dps=40
d,part,np_=map(int,sys.argv[1:4]); nmax=int(sys.argv[4]) if len(sys.argv)>4 else 80
from branch import zeros,sigma
rows=[l.split() for l in open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+f'/data/btriples_d{d}.txt')]
for k,w in enumerate(rows):
    if k%np_!=part: continue
    l=mp.mpf(w[4]); C=mp.mpf(w[5]); r=[mp.mpf(x) for x in w[6:9]]
    B2,B3=Ball(d,r[1],l),Ball(d,r[2],l)
    b1=(1e99,None);b2=(1e99,None);b3=(1e99,None); gmin=(1e99,None)
    for n in range(0,nmax):
        for B,s in ((B2,r[1]),(B3,r[2])):
            g=abs(B.G(n)/s**(n+d-2)); gmin=min(gmin,(float(g),n,float(s)))
            m=abs(B.mu(n))/(n+1); b1=min(b1,(float(m),n,float(s)))
    dUmin=(1e99,None)
    for n in range(1,nmax):
        if n==2: continue
        U=[cm(d,n)*B.Km(n)/B.G(n-1) for B in (B2,B3)]
        q=abs(U[0]-U[1])/(abs(U[0])+abs(U[1])); dUmin=min(dUmin,(float(q),n))
    n=nmax-1
    U=[cm(d,n)*B.Km(n)/B.G(n-1) for B in (B2,B3)]; V=[cp(d,n)*B.Kp(n)/B.G(n+1) for B in (B2,B3)]
    g2=abs((U[0]-U[1])/(V[0]-V[1]))
    D=[B.D(2) for B in (B2,B3)]; dD=abs(D[0]-D[1])/(abs(D[0])+abs(D[1]))
    print(d,*w[1:4],'lam %.4f'%float(l),'min|G|=%.3g(n=%d,s=%.2f)'%gmin,'min|mu|/(n+1)=%.3g(n=%d,s=%.2f)'%b1,'min relΔU=%.3g(n=%d)'%dUmin,'relΔD2=%.3g'%float(dD),'g/r1=%.3g'%float(mp.sqrt(g2)/r[0]),flush=True)
