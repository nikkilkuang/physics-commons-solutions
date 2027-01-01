"""coefficients R_j of gam^2 g^2 from the O,O,V,V integrals (data/hpt/kjs/OOVV.jsonl).  E_j = bare coefficient (couplings and x_p at l->infinity, analytic continuation).  Contained in the running couplings and removed:
   x_p(l), gam(l):  -S_j/(16w^2) - S_j'/(16w) - [DO-(N'/N)/16] S_j/w          (S_j: absolute gam^2 coefficient, N: norm of O; pole at w=0)
   dx_p/dL = -(g^2/8)(1+2 HA gam^2):  X_j' HA/(4(34x-4))                        (pole at 2w+2x=0)
   T Tbar: (9/8)(1+x)S_j e_j/(1-w) + RU e_j^2/(4(6-34x))                        (poles at w=1 and 2w+2x=2; e_j=X_j-1/12)
   spin-4 currents: +-(RT T_j+RW W_j)/(6-34x)                                   (sign: row/diagonal)
 HA,RU,RT,RW are four numbers for all levels and both geometries; they are fitted to the poles (usage: taboovv.py [xmin,xmax [degree [levels]]]), DO comes from dO.py.  Rtab(geometry,level,x,HS): what remains, for g -> g exp(HS gam^2)."""
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np, theory as th
from scipy.interpolate import CubicSpline
DOE=-.66634235; HA,RU,RT,RW=2.5402,-24.043,-.8164,.2874
_D=os.path.join(th.DATA,'hpt/kjs/OOVV.jsonl'); _F=json.load(open(os.path.join(th.DATA,'hpt/S_fine.json'))); _XF=[r['x'] for r in _F]; SF={(g,j):CubicSpline(_XF,[r[g][j] for r in _F]) for g in ('row','diag') for j in ('0','s','p','t','pl')}
_H={'0':lambda x:0.,'p':lambda x:x/2,'t':lambda x:2*x,'pl':lambda x:1/(8*x)}
def e_(j,x): return (0. if j=='0' else th.Xl('e',j,x))-1/12
def BT(h): return 2*(h*h-h/4+27/2880)
def BW(h): return 2*(4*h*h-h)
def bare():
    T={}
    for l in list(open(_D))+(list(open(_D[:-6]+'_b.jsonl')) if os.path.exists(_D[:-6]+'_b.jsonl') else []):      # second file: pl near the poles with the more accurate shift
        r=json.loads(l)
        for g in ('row','diag'): T.setdefault((j:=r['lev'],g),{})[r['x']]=(r['E'][g],r['dE'][g])
    return T
def known(g,j,x):      # contributions without fitted numbers
    w=16*x-2; S=float(SF[g,j](x)); S1=float(SF[g,j](x,1)); return -S/(16*w*w)-S1/(16*w)-(DOE+(4/(1-2*x)+1/(1+x))/16)*S/w+1.125*(1+x)*S*e_(j,x)/(1-w)
def poles(g,j,x):      # coefficients of HA,RU,RT,RW
    s=1 if g=='row' else -1; h=_H[j](x); d=6-34*x; return ((0. if j=='0' else th.Xl('e',j,x,1))/(4*(34*x-4)),e_(j,x)**2/(4*d),s*BT(h)/d,s*BW(h)/d)
_T={}
def _load():
    for (j,g),v in bare().items():
        xs=sorted(x for x in v if .113<x<.2)      # reduced to smooth functions, then interpolated
        if len(xs)>=5: _T[g,j]=CubicSpline(xs,[v[x][0]-known(g,j,x)-float(np.dot(poles(g,j,x),(HA,RU,RT,RW))) for x in xs])
if os.path.exists(_D): _load()
def Rtab(g,j,x,HS):
    if (g,j) not in _T: return 0.
    x=min(max(x,.115),.19); w=16*x-2; r=float(_T[g,j](x))-2*HS*th.Dv(j,w); return r if j=='0' else r-float(_T[g,'0'](x))
if __name__=='__main__':
    B=bare(); lo,hi=(float(t) for t in sys.argv[1].split(',')) if len(sys.argv)>1 else (.109,.185); deg=int(sys.argv[2]) if len(sys.argv)>2 else 5; keys=sorted(k for k in B if len(sys.argv)<4 or k[0] in sys.argv[3].split(',')); rows=[];y=[];wt=[]; nk=len(keys)
    for i,(j,g) in enumerate(keys):
        for x,(E,dE) in sorted(B[j,g].items()):
            if lo<x<hi: a=np.zeros(4+nk*(deg+1)); a[:4]=poles(g,j,x); a[4+i*(deg+1):4+(i+1)*(deg+1)]=[((x-.145)/.035)**k for k in range(deg+1)]; rows.append(a); y.append(E-known(g,j,x)); wt.append(1/(1e-4+3e-4*abs(E)+.01*abs(dE)))
    A=np.array(rows);y=np.array(y);wt=np.array(wt); c,*_=np.linalg.lstsq(A*wt[:,None],y*wt,rcond=None); r=(A@c-y); n,m=A.shape; C=np.linalg.pinv((A*wt[:,None]).T@(A*wt[:,None])); s2=float(np.sum((r*wt)**2)/max(n-m,1))
    print(f"{n} values, {m} parameters, x in ({lo},{hi}), degree {deg}; weighted rms {s2**.5:.2f}"); print('HA,RU,RT,RW =',[f'{c[i]:+.5f}({(C[i,i]*s2)**.5:.5f})' for i in range(4)])
    for i,(j,g) in enumerate(keys): print(f"  {j:2s} {g:4s} largest residual {max([abs(q) for q,a in zip(r,A) if a[4+i*(deg+1)]] or [0]):.1e}   smooth part at x=.125,.135,.145,.155,.165:",[round(float(np.dot(c[4+i*(deg+1):4+(i+1)*(deg+1)],[((x-.145)/.035)**k for k in range(deg+1)])),4) for x in (.125,.135,.145,.155,.165)])
