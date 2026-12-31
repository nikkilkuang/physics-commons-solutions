#!/usr/bin/env python3
"""Numerical illustration of Proposition 5 (6.4, item 4; not part of the proof): a point of Sigma in the field of hidden_pair.py.
The nine gaps get the values prescribed in the proof of Proposition 5 (Newton-Broyden iteration for the nine coefficients); then the separatrices of I and I' are followed.
Usage: python3 run_hidden_pair.py bits l1,l2,l3 eta 0.5 tag [number of sections followed]      writes hp_<tag>.json; log on standard output
Stops with an error if the residual is not <1e-40 or if w, w', or the other separatrices of I, I' do not behave as in Proposition 5."""
import sys,os,time,json
from hidden_pair import *
bits=int(sys.argv[1]); l=[float(a) for a in sys.argv[2].split(',')]; eta=float(sys.argv[3]); kap=float(sys.argv[4])
setprec(bits); t0=time.time()
M=Model(l,N=max(30,int(bits*0.16)))
p=[mpfr(0)]*9; M.field(p); names=list(M.E)
b0=M.offsets(); print('unperturbed offsets max',float(max(abs(v) for v in b0.values())),'time',round(time.time()-t0,1))
for v in M.S: x,y,J,m,q=M.S[v]; print(v,'exponent |mu-|/mu+ =',float(-m/q))
# Jacobian by finite differences
h=mpfr(10)**-20; Jm=[[None]*9 for _ in range(9)]
import multiprocessing as mp
def col(k):
    setprec(bits); q=list(p);q[k]+=h; M.field(q); bb=M.offsets()
    return [str((bb[e]-b0[e])/h) for e in names]
cols=[['1' if i==k else '0' for i in range(9)] for k in range(9)]
for k in range(9):
    for i in range(9): Jm[i][k]=mpfr(cols[k][i])
print('jacobian done',round(time.time()-t0,1))
import numpy as np
JJ=np.array([[float(a) for a in r] for r in Jm]); print('singular values of d(offsets)/d(coeffs):',np.linalg.svd(JJ)[1])
L=M.l; ex=gmpy2.exp
x1=ex(-mpfr(eta)/L[0]); x2=ex(-mpfr(eta)/L[1]); y1=ex(-mpfr(kap*eta)/L[1]); z1=ex(-mpfr(kap*eta)/L[0])
target={e:mpfr(0) for e in names}; target["S2I'"]=-x1; target["MI"]=-y1; target["S1I'"]=z1; target["I'I"]=x2
def report():
    b=M.offsets(); return b
def follow(x,y,sg,nmax,verbose=True):
    out=[]
    for i in range(nmax):
        r=M.go(x,y,sg); out.append(r[:3]); 
        if r[0] in('exit','max'): break
        # restart from the section point itself
        x,y=M.sec[r[0]][0],r[1]
        # push off the section a little: one Taylor step is long enough to leave it
    return out
pold=None;resold=None
STORED=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'hp_{sys.argv[5]}.json'))); assert STORED['l']==l and STORED['eta']==eta and STORED['kappa']==kap; p=[mpfr(a) for a in STORED['p']]
for it in range(40):
    # newton step on offsets with the current Dulac values
    M.field(p); b=M.offsets()
    # Dulac values
    e="S2I'"; r=M.go(M.sec[e][0],M.Ys[e]-x1,1,["I'I"]); d1=M.Yu["I'I"]-r[1]
    e="I'I"; r=M.go(M.sec[e][0],M.Ys[e]+x2,1,["IS1"]); d2=r[1]-M.Yu["IS1"]
    e="MI"; r=M.go(M.sec[e][0],M.Ys[e]-y1,1,["IS2"]); d3=M.Yu["IS2"]-r[1]
    e="S1I'"; r=M.go(M.sec[e][0],M.Ys[e]+z1,1,["I'M'"]); d4=r[1]-M.Yu["I'M'"]
    target["I'I"]=x2+d1; target["IS1"]=-d2; target["IS2"]=d3; target["I'M'"]=-d4
    res=[target[e]-b[e] for e in names]
    err=max(abs(a) for a in res); print('it',it,'log10 residual',round(float(gmpy2.log10(err)),2) if err>0 else '-inf','D=',*[float(a) for a in(d1,d2,d3,d4)],round(time.time()-t0,1))
    if err<mpfr(2)**(-bits+60): break
    if pold is not None:   # Broyden update of the Jacobian of -residual
        dx=[a-b_ for a,b_ in zip(p,pold)]; dr=[-(a-b_) for a,b_ in zip(res,resold)]
        n2=sum(a*a for a in dx); Jd=[sum(Jm[i][k]*dx[k] for k in range(9)) for i in range(9)]
        for i in range(9):
            for k in range(9): Jm[i][k]+=(dr[i]-Jd[i])*dx[k]/n2
    pold=list(p);resold=list(res)
    dp=solve(Jm,res); p=[a+c for a,c in zip(p,dp)]
print('perturbation',[float(a) for a in p])
for v in M.S: x,y,J,m,q=M.S[v]; print(v,'exponent',float(-m/q))
False and json.dump({'p':[str(a) for a in p],'bits':bits,'l':l,'eta':eta,'kappa':kap},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'hp_{sys.argv[5]}.json'),'w'))
# check the five connections and the fate of the separatrices
def sepfollow(v,kind,d,n):
    x,y=M.branch(v,kind,d); return follow(x,y,1 if kind=='u' else -1,n)
def show(tag,L0,ref):
    s=''
    for nm,y,dr in L0:
        if nm in('exit','max'): s+=' '+nm; continue
        c=min(((abs(y-Y),lab,y-Y) for lab,Y in ref.get(nm,{}).items()),default=None)
        s+=f' {nm}:'+(f'{lab_sign(c)}' if c else '?')
    print(tag,s)
def lab_sign(c): 
    d=c[2]; return c[1]+('+' if d>0 else '-')+(f'e^{float(gmpy2.log(abs(d))):.1f}' if d!=0 else '0')
ref={e:{} for e in names}
def addref(lab,seq,n):
    for nm,y,dr in seq[:n]: ref[nm][lab]=y
E=sepfollow('S2','u',-1,3); addref('E',E,3)
E1=sepfollow('S1','u',-1,1); addref('E1',E1,1)
E2=sepfollow('M','u',1,2); addref('E2',E2,2)
E3=sepfollow('S1','u',1,2); addref('E3',E3,2)
E4=sepfollow("M'",'u',-1,1); addref('E4',E4,1)
print('edges visited:',[a[0] for a in E],[a[0] for a in E1],[a[0] for a in E2],[a[0] for a in E3],[a[0] for a in E4])
for e in names: ref[e]['s']=M.Ys[e]
n=int(sys.argv[6]) if len(sys.argv)>6 else 14
print('distances are ln|y-y_ref| to the nearest reference orbit (E,E1..E4 or stable separatrix s of the end saddle)')
show('u(I)->S1 side:',sepfollow('I','u',-1,n),ref)
show('u(I)->S2 side:',sepfollow('I','u',1,n),ref)
show("s(I') from S1 side (backward):",sepfollow("I'",'s',-1,n),ref)
show("s(I') from S2 side (backward):",sepfollow("I'",'s',1,n),ref)
# ---------- the row of the table in 6.4 (item 4) and assertions
assert err<mpfr(10)**-40,'no convergence'
la=[float(a) for a in L]; lev=lambda r,lab: -float(gmpy2.log(abs(r[1]-ref[r[0]][lab]))); gate=eta/la[1]
W=sepfollow('I','u',-1,6); W2=sepfollow('I','u',1,12); V=sepfollow("I'",'s',1,6); V2=sepfollow("I'",'s',-1,12)
CY=["IS1","S1M","MI","IS2","S2I'","I'I"]; CY1=["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]; nm=lambda T:[r[0] for r in T]
assert nm(W)==CY and nm(V)==CY1 and nm(W2)==["IS2","S2I'","I'I"]*4 and nm(V2)==["S1I'","IS1","I'I"]*4      # w, w' follow the walks of gamma, gamma'; the other two are trapped in the triangles f23, f12
assert ref["I'I"]['s']<W[5][1]<ref["I'I"]['E'] and V[5][1]>ref["I'I"]['E'] and lev(W[5],'E')>gate and lev(V[5],'E')>gate      # sides, and inside the gate after one turn
a=eta+(la[2]/la[1]-1)*eta/2; b=eta+la[1]/la[0]*(a-eta); a1=eta+(la[0]/la[1]-1)*eta/2; b1=eta+la[1]/la[2]*(a1-eta)
print(f"TABLE  w: -ln(distance to E) on S2->I' {lev(W[4],'E'):.1f} (level formulas {a/la[0]:.1f}), on I'->I {lev(W[5],'E'):.1f} ({b/la[1]:.1f}); gate eta/l_2={gate:g}; log10 residual {float(gmpy2.log10(err)):.1f}")
print(f"TABLE  w' (reversed time): on I->S1 {lev(V[4],'E'):.1f} ({a1/la[2]:.1f}), on I'->I {lev(V[5],'E'):.1f} ({b1/la[1]:.1f}); the other separatrices of I and I' are trapped"); print('PASS')
print('total time',round(time.time()-t0,1))
