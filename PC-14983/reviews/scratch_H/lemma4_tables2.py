# independent derivation of (2.8), the position rules, the tables of Lemma 4 and the cyclic orders
# from the quadratic parts at p and q:  p: (d^2x^2 G(c), d^2x^2 S(c)), c=-y/(dx);  q: (d^2x'^2 G(c), d^2x'^2 (S+dH)(c)), c=y/(dx')
import numpy as np, itertools, random
rng=np.random.default_rng(1)
def polys(c,l):
    G=np.zeros(3); H=np.zeros(3)
    for i in range(3):
        o=[c[j] for j in range(3) if j!=i]
        q=np.poly(o)
        G+=l[i]*q; H+=2*c[i]*l[i]*q
    return G,H
def data(c,l,E,d):
    G,H=polys(c,l)
    vals=[E[i]-d*c[i]*np.polyval(G,c[i]) for i in range(3)]
    S=np.polyfit(c,vals,2)
    npoly=np.polyadd(S,d*np.append(G,0.0))
    nq=np.polysub(np.polyadd(S,d*H),d*np.append(G,0.0))
    r=np.roots(npoly); s=np.roots(nq)
    return G,S,H,npoly,nq,r,s
def field_p(G,S,d,x,y):
    c=-y/(d*x); return d*d*x*x*np.polyval(G,c), d*d*x*x*np.polyval(S,c)
def field_q(G,S,H,d,x,y):
    c=y/(d*x); return d*d*x*x*np.polyval(G,c), d*d*x*x*np.polyval(np.polyadd(S,d*H),c)
expected={1:{'R1':'a','R2':'b','R3':'b','L1':'b','L2':'a','L3':'a','L1q':'b','L2q':'b','L3q':'b','R1q':'a','R2q':'a','R3q':'a'},
          2:{'R1':'a','R2':'b','R3':'b','L1':'b','L2':'a','L3':'a','L1q':'a','L2q':'a','L3q':'b','R1q':'b','R2q':'b','R3q':'a'}}
outg={'R1','R3','L2','L2q','R1q','R3q'}
ordp=['R3','R2','R1','L3','L2','L1']; ordq=['R1q','R2q','R3q','L1q','L2q','L3q']
def rot(a,b): 
    return any(a[k:]+a[:k]==b for k in range(6))
n=0; bad=0
for trial in range(4000):
    c=np.sort(rng.normal(size=3)*1.5); 
    if min(np.diff(c))<0.15: continue
    l=np.exp(rng.normal(size=3)*0.6)
    d=0.1
    for i in (1,2):
        E=np.zeros(3); E[i-1]=d*abs(rng.normal())*0.5*min(1,min(np.diff(c)))**2
        E+=rng.normal(size=3)*1e-9
        G,S,H,P,Q,r,s=data(c,l,E,d)
        if max(abs(r.imag))>1e-9 or max(abs(s.imag))>1e-9: continue
        # keep only pairs with index -2 at p and q, i.e. interlacing with positive residues
        r=np.sort(r.real); s=np.sort(s.real); g=np.sort(np.roots(G).real)
        if not(r[0]<g[0]<r[1]<g[1]<r[2] and s[0]<g[0]<s[1]<g[1]<s[2]): continue
        n+=1
        dirs={}
        for j in range(3):
            dirs[f'R{j+1}']=(1,-d*r[j]); dirs[f'L{j+1}']=(-1,d*r[j])
            dirs[f'R{j+1}q']=(1,d*s[j]); dirs[f'L{j+1}q']=(-1,-d*s[j])
        for k,(x,y) in dirs.items():
            q=k.endswith('q'); t=1e-12*1.0
            X,Y=(field_q(G,S,H,d,x*t,y*t) if q else field_p(G,S,d,x*t,y*t))
            # invariance and direction
            if abs(X*y-Y*x)>1e-6*np.hypot(X,Y)*np.hypot(x,y)+1e-40: bad+=1; print('not invariant',k)
            out=(X*x+Y*y)>0
            if out!=(k in outg): bad+=1; print('in/out',k)
            # height above Pi_i : y - c_i z
            ci=c[i-1]
            xx=x*t; yy=y*t
            z=(xx*(xx-d)) if not q else ((d+xx)*xx)
            h=yy-ci*z
            if ('a' if h>0 else 'b')!=expected[i][k]: bad+=1; print('position',i,k)
        for names,o in ((ordp,[k for k in dirs if not k.endswith('q')]),(ordq,[k for k in dirs if k.endswith('q')])):
            sr=sorted(o,key=lambda k:np.arctan2(dirs[k][1],dirs[k][0]))
            if not rot(sr,names): bad+=1; print('order',sr)
print('cases tested',n,'contradictions',bad)
# measured angles in Figure 2 -> cyclic order
fa={'R1':48.6,'L3':134.1,'L2':173.9,'L1':228.3,'R2':354.0,'R3':313.8}; qa={'L1q':136.9,'R3q':46.1,'R2q':6.0,'R1q':316.6,'L3q':226.0,'L2q':186.0}
fb={'R1':46.3,'L3':134.2,'L2':165.8,'L1':225.7,'R2':345.7,'R3':313.7}; qb={'L1q':134.1,'R3q':46.2,'R2q':357.2,'R1q':313.8,'L3q':225.8,'L2q':177.2}
for nm,D,o in (('a,p',fa,ordp),('a,q',qa,ordq),('b,p',fb,ordp),('b,q',qb,ordq)):
    print('Figure 2',nm,sorted(D,key=D.get),'matches text order:',rot(sorted(D,key=D.get),o))
# enumeration of the case analysis of Lemma 4 for E1>0,E2>0
for i in (1,2):
    ex=expected[i]; surv=0; tot=0
    for a in range(6):
        for b in range(6):
            tp=[ordp[(a+k)%6] for k in range(3)]; tq=[ordq[(b+k)%6] for k in range(3)]
            # three disjoint arcs have opposite cyclic orders at p and q -> tp[k] joined to tq[2-k]
            ok=True
            for k in range(3):
                u,v=tp[k],tq[2-k]
                if (u in outg)==(v in outg): ok=False;break
                st,en=(u,v) if u in outg else (v,u)
                if ex[st]=='a' and ex[en]=='b': ok=False;break
            tot+=1; surv+=ok
    print('E%d>0: triples'%i,tot,'surviving',surv)
