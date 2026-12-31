from d1_ode import *

import pickle, sys, time
def itinerary(F,z,unst,dx,nmax=40,TL=40):
    """follow a separatrix through all nine sections, list (section, y)"""
    x,y,e=manifold(F,z,unst,dx,S0); sg=1 if unst else -1
    out=[]; t0=time.time()
    for nm,yy in flow(F,x,y,sg,SECS,maxstep=6000):
        out.append((nm,yy))
        if len(out)>=nmax or time.time()-t0>TL: break
    return out
if __name__=='__main__':
    fn=sys.argv[1]; mu=pickle.load(open(fn,'rb'))
    pert=mpfr(sys.argv[2]) if len(sys.argv)>2 else mpfr(0)
    F=field(mu)
    I=saddle(F,*Z0['I']); JJ=saddle(F,*Z0['J'])
    E=itinerary(F,saddle(F,*Z0['S2']),True,-1,nmax=3)
    print("E  (W^u(S2)):",[(n,"%.12f"%float(v)) for n,v in E])
    ysE={}
    for n,v in E: ysE.setdefault(n,v)
    Eb=itinerary(F,saddle(F,*Z0['S1']),False,1,nmax=3)
    print("E  (W^s(S1)):",[(n,"%.12f"%float(v)) for n,v in Eb])
    print("mismatch of E:",[(n,"%.2e"%float(v-dict(E)[n])) for n,v in Eb if n in dict(E)])
    E2=itinerary(F,saddle(F,*Z0['M']),True,1,nmax=2); E3=itinerary(F,saddle(F,*Z0['S1']),True,1,nmax=2)
    ref={**{('g',n):v for n,v in E},**{('g',n):v for n,v in E2}}
    refp={**{('g',n):v for n,v in E},**{('g',n):v for n,v in E3}}
    def show(name,it,rf):
        print(name)
        for n,v in it:
            d=v-rf[('g',n)] if ('g',n) in rf else None
            print("    %-4s"%n, "dist to polycycle: %+.3e"%float(d) if d is not None else "")
    w=itinerary(F,I,True,-1,nmax=16,TL=12); show("w  = W^u(I) towards S1",w,{**ref,('g','S1M'):arc((F,'S1M','u'))[0]})
    w2=itinerary(F,I,True,1,nmax=12,TL=12); show("w2 = W^u(I) towards S2",w2,ref)
    wp=itinerary(F,JJ,False,1,nmax=16,TL=12); show("w' = W^s(I') from S2 (backwards)",wp,{**refp,('g','NS2'):arc((F,'NS2','u'))[0]})
    wp2=itinerary(F,JJ,False,-1,nmax=12,TL=12); show("w2' = W^s(I') from S1 (backwards)",wp2,refp)
