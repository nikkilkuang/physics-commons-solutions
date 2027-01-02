# compare probe_out (C++) with the raw vector field. args: n r seed
import random, subprocess, sys
from raw import *
def L1par(D):  # c, kappa, Gamma_L from the effective potential 1/2|q+c|^2+mu/|q|+c/|1+q| of the rotating frame, q=-(1-D): dOmega/dq=0 (linear in c)
    D=mpf(D); q=-(1-D)   # derivative wrt q: (q+c)+(1-c)/q^2-c/(1+q)^2 =0   (q<0: d/dq (1/|q|)=1/q^2 ; 1+q=D>0)
    c=(q+1/q**2)/(1/D**2+1/q**2-1); mu=1-c; Om=(q+c)**2/2+mu/abs(q)+c/D; C=2*Om; kap=cbrt(mu); return c,kap,(C-c*c-2*c)/kap**2,(1-D)/kap
def ypoint(P,R,ph,psi):
    Z=sqrt(R)*exp(1j*ph/2); kb=P.k+2*R; f=lambda y: K(P,Z,Z*(1j*kb+y*exp(1j*psi)-1j*P.k)); R=mpf(R)
    # K is quadratic in y with positive leading coefficient: exact root from three values
    a0=f(mpf(0)); a1=(f(mpf(1))-f(mpf(-1)))/2; a2=(f(mpf(1))+f(mpf(-1)))/2-a0; d=a1*a1-4*a2*a0
    if d<=0 or a0>0: return None
    y=(-a1+sqrt(d))/(2*a2); return y,Z,Z*(1j*kb+y*exp(1j*psi)-1j*P.k)
if __name__=="__main__":
    n=int(sys.argv[1]); r=float(sys.argv[2]); random.seed(int(sys.argv[3]) if len(sys.argv)>3 else 1)
    pts=[];raws=[]
    def params(D,p):
        c,kap,GL,RL=L1par(D); P=Par(kap,p); return P,GL,RL
    while len(pts)<n:
        D=random.choice([random.uniform(r+.003,.997),random.uniform(r+.003,.1)]); mode=random.choice([1,2,2]); near=random.random()<.5
        c,kap,GL,RL=L1par(D); pc=findroot(lambda p:1/(4*p*p)-4*p-GL,(mpf('.21'),mpf('.25')))
        if mode==1: p=random.uniform(.02,.2); x=random.uniform(.05,3.4); ph=random.uniform(r,3.14-r)
        else:
            p=float(pc)*(1-random.choice([random.uniform(0,.1),random.uniform(1e-5,2e-3)])); x=random.uniform(.2,1); ph=random.uniform(r,3.14-r)
            if near: e=10**random.uniform(-3,-.7); x=1-e; ph=3.14159-random.uniform(0,2*e)-r; 
        psi=random.uniform(0,6.28); q=(D,p,x,ph,psi,r,mode); pts.append(q)
    out=subprocess.run(['./probe_out'],input='\n'.join(' '.join(repr(t) for t in q) for q in pts)+'\n',capture_output=True,text=True).stdout.strip().split('\n')
    W={};viol=0;used=0;kinds=0;neck=0;wid={}
    def upd(k,v): W[k]=max(W.get(k,0),float(v))
    for q,l in zip(pts,out):
        D,p,x,ph,psi,_,mode=q
        cand=[(D,p,x,ph,psi)]
        if r>1e-6: cand=[tuple(t+random.uniform(-r,r) for t in q[:5]) for _ in range(3)]+[tuple(t+random.choice([-r,r]) for t in q[:5])]
        for (d,pp,xx,f,s) in cand:
            if d<=0 or d>=1 or pp<=0.001: continue
            P,GL,RL=params(d,pp); R=mpf(xx)**2*mpf(pp)**2 if mode==1 else mpf(xx)**2*RL
            adm=P.G>GL and R<RL; yp=ypoint(P,R,mpf(f),mpf(s)) if adm else None
            if l.startswith('kind 1'):
                kinds+=1
                if yp: viol+=1; print('VIOLATION: discarded box contains a point',q)
                continue
            if l.startswith('kind') or not yp: continue
            v=[float(t) for t in l.split()]; y,Z,w=yp; u=w/Z+1j*P.k; fw,gw,rx,L,XS,XA=outerF(P,Z,w); used+=1
            if r<1e-6:
                uu=abs(u)**2
                upd('F_W/(8p^2)',abs(fw-v[0])); upd('4G_W/k',abs(gw-v[2])); upd('c',abs(P.c-v[-3])); upd('kappa',abs(P.kap-v[-2])); upd('Gamma_L',abs(GL-v[-1]))
                if v[4]==v[4]:
                    neck+=1; A,B,A2,B2,qq,che,yy,u2=v[4:20:2]; v1=yy*cos(s);v2=yy*sin(s); be=2*mpf(pp)**2
                    b=lambda RR: 1/RR+RR*RR/2-P.c*h(P,sqrt(RR)*exp(1j*mpf(f)/2)); hh=mpf(10)**-13; qraw=-R*(b(R*(1+hh))-b(R*(1-hh)))/(2*hh*R)
                    upd('q',abs(qraw-qq)); upd('|u|^2',abs(uu-u2)); upd('|u|^2F (6.1)',abs(uu*fw*8*mpf(pp)**2-(qq*A+2*che*v1-v2*B+R*(yy*yy+v2*v2)+be*R*yy*yy*u2/2))); upd('|u|^2G (6.2)',abs(uu*gw*P.k/4-(qq*A2-2*che*v1+v2*B2-R*(yy*yy+v2*v2)-be*R*yy*yy*u2/2)))
                    # Lemma 5: q>theta y at the point
                    th=v[20]; 
                    if not qraw>=th*y*(1-1e-9): viol+=1; print('VIOLATION q<theta y',q,qraw,th,y)
            else:
                for i,nm in ((0,fw),(2,gw)):
                    if v[i]!=v[i]: continue
                    if abs(nm-v[i])>v[i+1]: viol+=1; print('VIOLATION',i,q,nm,v[i],v[i+1])
                    upd('max |raw-centre| %d'%i,abs(nm-v[i])); wid[i]=max(wid.get(i,0),v[i+1])
                if v[4]==v[4]:
                    neck+=1
                    b=lambda RR: 1/RR+RR*RR/2-P.c*h(P,sqrt(RR)*exp(1j*mpf(f)/2)); hh=mpf(10)**-13; qraw=-R*(b(R*(1+hh))-b(R*(1-hh)))/(2*hh*R)
                    if not qraw>=v[20]*y*(1-1e-9): viol+=1; print('VIOLATION q<theta y',q,qraw,v[20],y)
    print('boxes',n,'admissible test points',used,'discarded-box tests',kinds,'neck tests',neck,'violations',viol); print({k:'%.2g'%t for k,t in W.items()}, 'max radius',wid)

