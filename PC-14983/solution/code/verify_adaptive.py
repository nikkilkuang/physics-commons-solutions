#!/usr/bin/env python3
"""The check of verify_sparkling.py for one value of the table on Proposition 6 (6.4, item 5), in a faster form for the largest values: same field, integrator and conditions (imported from
verify_sparkling.py), but w (w') is followed with a working precision that is adapted to the distances reached (the last turns need the full precision, the first ones do not), and the two sides
eps(1-1e-6), eps(1+1e-6) are followed at the same time. For every passage from one section to the next the working precision b satisfies  b >= L/ln 2 + GUARD,  where exp(-L) is the smallest
distance of the orbit from the separatrices of the two end points on the section before and on the section after the passage (checked afterwards; the passage is repeated with more bits if necessary).
So every distance is computed with a relative error of about 2^-GUARD times a moderate constant.
Usage: python3 verify_adaptive.py <tag> w|w' <n> <bits> [processes]        e.g.  b "w'" 8 755 12      (writes nothing)"""
import sys,os,json,time,math
from multiprocessing import Pool
sys.dont_write_bytecode=True
import verify_sparkling as V
from flint import arb,arb_mat,ctx
GUARD=90; LN2=math.log(2); t0=time.time()
def logabs(a):
    """ln|a| also for numbers outside the range of double precision"""
    return float(abs(a).log()) if abs(float(a))==0.0 or abs(float(a))<1e-290 else math.log(abs(float(a)))
def follow(a):
    """follow w or w' over n turns for the parameters p; u, s: positions of the separatrices on the nine sections (full precision)"""
    tag,which,n,bits,p,pos,f=a; t1=time.time(); ctx.prec=bits; p=[V.num(c) for c in p]; U={e:V.num(pos['u',e]) for e in V.NAMES}; S={e:V.num(pos['s',e]) for e in V.NAMES}
    CYC=["IS1","S1M","MI","IS2","S2I'","I'I"] if which=='w' else ["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]; sg=1 if which=='w' else -1; flows={}
    def flow(b):
        if b not in flows: ctx.prec=b; sy=V.System(tag); flows.clear(); flows[b]=(sy,sy.at([V.mid(+c) for c in p]))
        return flows[b]
    def level(e,y):
        ctx.prec=bits; A=[y-S[e]] if which=='w' else [y-U[e]]                       # k=0: the orbit is itself the separatrix of the starting point, only the other distance counts
        return -min(logabs(a) for a in (A if k==0 else [y-U[e],y-S[e]]))
    info=[]; b=200; e=None; L=0.0; y=None; k=0
    while k<6*n+1:
        while True:
            sy,fl=flow(b); ctx.prec=b
            x1,y1=(fl.separatrix('I',True,False) if which=='w' else fl.separatrix("I'",False,True)) if k==0 else (sy.sec[e][0],y)
            e2,y2=fl.run(x1,y1,sg,V.NAMES); assert e2==CYC[k%6],(k,e2,CYC[k%6],b); L2=level(e2,y2); need=int(max(L,L2)/LN2)+GUARD
            if b>=need or b>=bits: break
            b=min(bits,need+24)
        e,y,L=e2,y2,L2; info.append((e,round(L,1),b)); k+=1; b=min(bits,max(200,int(1.3*L/LN2)+GUARD+24))
    ctx.prec=bits; d=y-(S["IS1"] if which=='w' else U["S2I'"]); return f,d.str(20,radius=False),info,time.time()-t1
if __name__=='__main__':
    tag,which,n,bits=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); NP=int(sys.argv[5]) if len(sys.argv)>5 else 8; pool=Pool(NP)
    D=json.load(open(os.path.join(V.HERE,f'sp_{tag}.json'))); a=D['minus_ln_eps' if which=='w' else 'minus_ln_eps1'][n-1]; ctx.prec=bits; p0=[V.num(c) for c in D['p']]
    # Jacobian of the nine conditions with lower precision and Newton steps with full precision, as in verify_sparkling.py
    b1=max(110,int(bits*0.4)); ctx.prec=b1; h=arb(10)**-int(b1*0.3/2.7); P=[V.strs(p0,b1)]+[V.strs([c+(h if i==k else 0) for i,c in enumerate(p0)],b1) for k in range(9)]; R=V.conditions(tag,b1,P,arb(0),pool)
    J=arb_mat(9,9,[V.mid((R[k+1][0][i]-R[0][0][i])/h) for i in range(9) for k in range(9)]); JI=J.inv(); JI=[[V.mid(JI[i,k]) for k in range(9)] for i in range(9)]; print(f"Jacobian done   {time.time()-t0:.0f} s",flush=True)
    ctx.prec=bits; base=None; jobs=[]; EPS={}
    for f in ('0.999999','1.000001'):
        eps=V.mid((-arb(a)).exp()*arb(f)); EPS[f]=eps; p=list(p0) if base is None else [x+y*eps/base[1] for x,y in zip(p0,base[0])]
        for it in range(12):
            (r,v),=V.conditions(tag,bits,[V.strs(p,bits)],eps,pool); err=max(abs(float(x)) for x in r); print(f"  gap eps*{f}: step {it}, residual 10^{math.log10(err+1e-300):.1f}   {time.time()-t0:.0f} s",flush=True)
            if err<float(eps)*math.exp(-D['eta'])*1e-12 or err<2.0**(30-bits): break
            p=[V.mid(x-sum((JI[i][k]*r[k] for k in range(9)),arb(0))) for i,x in enumerate(p)]
        base=([x-y for x,y in zip(p,p0)],eps); jobs.append((tag,which,n,bits,V.strs(p,bits),{q:c.str(int(bits*0.302)+3,radius=False) for q,c in v.items() if q[0] in 'us'},f))
    sign=[]
    for f,d,info,t in pool.imap(follow,jobs,chunksize=1):
        ctx.prec=bits; d=arb(d); sign.append(float(d)>0); print(f"  gap eps*{f}: {which} after {n} turn(s): signed distance to the separatrix {float(d):+.3e}   (relative to the gap: {float(d/EPS[f]):+.2e});  {t:.0f} s for the {len(info)} passages",flush=True)
        print("    -ln(distance) / bits at the end of the turns: "+', '.join(f"{L}/{b}" for e,L,b in info[::6]),flush=True)
    assert sign[0]!=sign[1]; print(f"PASS  {which}, n={n}: the sign changes between eps(1-1e-6) and eps(1+1e-6), -ln eps = {a:.6f}   (example {tag}, up to {bits} bits)   {time.time()-t0:.0f} s")
