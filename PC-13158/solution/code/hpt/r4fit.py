"""r4 (term r4 g^4 in du/dt, T Tbar coupling) from the calculated fourth order alone.  The coefficients H_j of g^4 in data/hpt/kjs/v4.json were extracted with r4=theory.R4; if this is not the right value they have a residual pole c_j/(w-1/2), and r4=R4-4 c_j/(hh_j-hh_0), hh=h^2-h/12 (ground state: hh_0=1/576).
Fit: H (w-3/2) = polynomial + c (w-3/2)/(w-1/2), for several ranges of w and degrees.  The exact value, 8.00998, is used in theory.py (ttbar7.py).   usage: r4fit.py  -> ../data/record7/r4fit.json, r4fit.txt (standard output)"""
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import numpy as np,theory as th
v=json.load(open(os.path.join(th.DATA,'hpt/kjs/v4.json'))); w=np.array(v['w']); y=2.5/16; out=[]
for j in ('0','t','pl','h'):
    H=np.array(v['H'][j]); hh=1/576 if j=='0' else th._hh(th._HW[j](y))-1/576
    for lo,hi in ((.04,1.2),(.1,1.2),(.1,1.0),(.17,1.0),(.17,.9),(.2,.8)):
        m=(w>lo)&(w<hi); x=w[m]-.5; q=x-1.
        for dg in range(3,7):
            if m.sum()-dg-2<1: continue
            A=np.array([x**k for k in range(dg+1)]+[q/x]).T; c,*_=np.linalg.lstsq(A,H[m]*q,rcond=None); r=np.sqrt(np.sum((A@c-H[m]*q)**2)/max(1,m.sum()-dg-2)); cov=np.linalg.inv(A.T@A); e=4*r*np.sqrt(cov[-1,-1])/hh; out.append((j,lo,hi,dg,float(th.R4-4*c[-1]/hh),float(e),float(r)))
g=[o for o in out if o[5]<.003]; res={}
for j in ('0','t','pl','h'):
    q=[o for o in g if o[0]==j]
    if q: W=np.array([1/o[5]**2 for o in q]); V=np.array([o[4] for o in q]); res[j]=[float((W*V).sum()/W.sum()),float(V.min()),float(V.max()),len(q)]; print(f"{j:3s} {len(q)} fits with error below .003: weighted mean {res[j][0]:.5f}, range {V.min():.4f}...{V.max():.4f}")
W=np.array([1/o[5]**2 for o in g]); V=np.array([o[4] for o in g]); res['all']=[float((W*V).sum()/W.sum()),float(np.median(V))]; print('all: weighted mean %.5f, median %.5f (exact 8.00998)'%tuple(res['all'])); json.dump(res,open(os.path.join(th.DATA,'record7/r4fit.json'),'w'))
