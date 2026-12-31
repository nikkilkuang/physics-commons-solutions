# Follow the separatrices of I and I' at the computed point (Prop. 5) and check (S2),(S3)
import sys,time
from hpsolve import *
def show(F,l,tag):
    line={'S2J':1,'JI':2,'IS1':3,'S1M':1,'MI':2,'IS2':3,'S1J':1,'JN':2,'NS2':3}
    return
def analyse(l,eta,scale=(1,1,1,1),tol=mpf(10)**(-19),nc=26):
    l=tuple(mpf(t) for t in l); eta=mpf(eta)
    x1,x2,y1,z1=[mp.exp(-eta*e/li)*s for e,li,s in zip((1,1,mpf(1)/2,mpf(1)/2),(l[0],l[1],l[1],l[0]),scale)]
    P,Q,Ji,J=setup(l)
    mu,F,msg=hidden(P,Q,Ji,x1,x2,y1,z1,[mpf(0)]*9,tol=tol)
    print('l',[float(t) for t in l],'eta',float(eta),'x1,x2,y1,z1',[mp.nstr(v,3) for v in (x1,x2,y1,z1)],msg)
    if mu is None: return
    ex={n:F.expo(n) for n in Z0}
    print(' exponents',{n:mp.nstr(v,5) for n,v in ex.items()},' lam(gamma)=',mp.nstr(ex['S2']*ex['S1']*ex['M'],5),' lam(gamma\')=',mp.nstr(ex['S2']*ex['S1']*ex['N'],5))
    E=sepy(F,'S2J',0)      # E on S2J
    Eb=None
    for t in F.orbit('S2','u',-1,3): 
        if t[0]=='JI': Eb=t[1]
        if t[0]=='IS1': Ec=t[1]
    print(' gap of E at IS1:',mp.nstr(Ec-sepy(F,'IS1',1),3))
    lev=lambda li,t: float(li*mp.log(1/abs(t))) if t!=0 else float('inf')
    # w : I u left
    for nm,(n,wh,side),refs in (('w',('I','u',-1),None),('w2',('I','u',1),None),("w'",('J','s',1),None),("w'2",('J','s',-1),None)):
        r=F.orbit(n,wh,side,nc); s=[]
        for a,yv,t in r:
            if a=='S2J': s.append('S2J:%s%.1f'%('int' if yv<E else 'INT\'',lev(l[0],yv-E)))
            elif a=='JI': s.append('JI:%s%.1f'%('int' if yv<Eb else 'INT\'',lev(l[1],yv-Eb)))
            elif a=='IS1': s.append('IS1:%s%.1f'%('int' if yv<Ec else 'INT\'',lev(l[2],yv-Ec)))
            else: s.append(a)
        print(' ',nm,'end',F.end,' '.join(s))
if __name__=='__main__':
    l=sys.argv[1].split(','); eta=sys.argv[2]
    t0=time.time(); analyse(l,eta); print('time',time.time()-t0)
