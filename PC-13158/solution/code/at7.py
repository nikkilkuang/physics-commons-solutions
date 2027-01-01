"""Version 5 of the finite-size theory (at4.py plus: complete order gam^2 g^2 for V=(4,0), hpt/taboovv.py; running of the coupling gam of O with its anomalous dimension and normalisation; mixing of O and the (1,2)
 operator near the KT point in both directions; g on the Potts side is defined as g exp(HS gam^2), HS=2.5402, the combination that drives the flow of x_p).
 Finite-size theory of the Ashkin-Teller (orbifold) line and joint fit of both geometries.  Extension of theory.py: all first-, second- and third-order terms that involve the
 couplings  g (V: (4,0) kind 'e', (0,2) kind 'm'), gam (O: spin-2 descendant of the polarization), g12 (the (1,2) operator, spin 2), u (T Tbar), bT,bW (spin-4 currents T^2, W4), w33,w51a,w51b (dimension 6)
 and are not small by power counting are computed (hpt/crossb.py, hpt/cross12.py, hpt/kjs.py); what is not computed gets a free amplitude with a prior (function nuis).
 Couplings are given at l=20 (bT,bW in units of the lattice constant: b(l)=b l^-2; g12 = dimensionless value at l=20)."""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,numpy as np, theory as th
from theory import CubicSpline
from scipy.optimize import brentq
from atdata import *
R2=2**.5; LV=th.LV; ALL=('0',)+LV; LREF=20.; NL=('y','g','gam','u','bT','bW','g12'); EPS=(1e-5,1e-5,1e-4,1e-4,1e-2,1e-2,1e-4)
# eigenvalues of the spin-4 zero modes (both chiralities) for a spinless level of chiral weight h
BT=lambda h:2*(h*h-h/4+27/2880); BW=lambda h:2*(4*h*h-h); BWS=3/64
H_={'0':lambda x:0.,'s':lambda x:.0625,'p':lambda x:x/2,'t':lambda x:2*x,'pl':lambda x:1/(8*x)}
def Bj(j,x): h=H_[j](x); return BT(h),(BWS if j=='s' else BW(h))
# ---- V V B (coefficient of g^2 b), poles at w=0 (running of x_p and of bW) and w=1 (T Tbar) removed;  tables in the V=(4,0) naming
_cb=json.load(open(os.path.join(DATA,'hpt/crossb.json'))); _w=np.array([r['w'] for r in _cb['V']]); _yv=(2+_w)/16; _QV={}; QVR1={}
_hv={'0':lambda y:0*y,'p':lambda y:y/2,'t':lambda y:2*y,'pl':lambda y:1/(8*y),'h':lambda y:1/(32*y),'s':lambda y:0*y+1/16}; _dh={'0':lambda y:0*y,'p':lambda y:0*y+.5,'t':lambda y:0*y+2,'pl':lambda y:-1/(8*y*y),'h':lambda y:-1/(32*y*y),'s':lambda y:0*y}
for _j in _hv:
    _h=_hv[_j](_yv); _E0=2*_h-1/12
    for _b,(_B,_dB,_wr) in enumerate(((BT(_h),2*(2*_h-.25),0.),(BW(_h) if _j!='s' else 0*_h+BWS,2*(8*_h-1),.75))):
        _v=np.array([r[_j][1+_b] for r in _cb['V']])-(_dB*_dh[_j](_yv)/16+_wr*_B)/_w-2.25*_E0*_B/(_w-1)
        # what remains of the pole at w=1 is proportional to p pbar (h-3/8)(h-1/24): resonance with the dimension-6 operator of spin 4, (5,1)+(1,5); it belongs to the free l^-4 amplitudes
        _i=np.argsort(abs(_w-1))[:6]; _r1=float(np.polyfit(_w[_i]-1,_v[_i]*(_w[_i]-1),5)[-1]); _QV[_j,_b]=CubicSpline(_w,_v-_r1/(_w-1)); QVR1[_j,_b]=_r1
def QV(kind,j,w): m=th.MAP[kind].get(j,j); w=min(max(w,_w[0]),_w[-1]); return float(_QV[m,0](w)),float(_QV[m,1](w))
# ---- O O B (coefficient of gam^2 b)
_xo=np.array([r['x'] for r in _cb['O']]); _QO={(g,j,b):CubicSpline(_xo,[(1 if g=='row' else -1)*r[j][1+b][0]+r[j][1+b][1] for r in _cb['O']]) for g in ('row','diag') for j in ALL for b in (0,1)}
def QO(g,j,x): x=min(max(x,_xo[0]),_xo[-1]); return float(_QO[g,j,0](x)),float(_QO[g,j,1](x))
# ---- (1,2) operator: second order (poles at dimension 3 -> source of bT,bW; at dimension 4 and at the eps descendant -> free amplitudes), cross terms with O and V
_c12=json.load(open(os.path.join(DATA,'hpt/cross12.json'))); _c1=[r for r in _c12 if r['x']>.24]; _x1=np.array([r['x'] for r in _c1]); _f=(lambda x:x+1/x-3,lambda x:x+1/x-4,lambda x:2/x-2*x-6); _x0=[brentq(_f[0],.3,.45),brentq(_f[1],.25,.3),brentq(_f[2],.28,.33)]
RHOT,RHOW=-5/4,-5/24; _S12={}
for _j in ALL:
    for _c in (0,1):
        _S=np.array([r['S_'+_j][_c] for r in _c1]); _F=CubicSpline(_x1,_S*_f[0](_x1)*_f[1](_x1)*_f[2](_x1)); _r=_S.copy()
        for _i in range(3): _r=_r-float(_F(_x0[_i]))/np.prod([_f[k](_x0[_i]) for k in range(3) if k!=_i])/_f[_i](_x1)
        _S12[_j,_c]=CubicSpline(_x1,_r)
X12LO=.235               # lower end of the range of x_p in which the second-order term of the (1,2) operator is used (KT side: xi<=.6; until version 11 it ended at .262 and the term was missing at xi=.6, reviews/review_M3g.md)
def S12(g,j,x): return 0. if x<X12LO else (1 if g=='row' else -1)*float(_S12[j,0](x))+float(_S12[j,1](x))
_R12={(j,c):[float(CubicSpline(_x1,np.array([r['S_'+j][c] for r in _c1])*_f[0](_x1)*_f[1](_x1)*_f[2](_x1))(_x0[i]))/np.prod([_f[k](_x0[i]) for k in range(3) if k!=i]) for i in range(3)] for j in ALL for c in (0,1)}; _AB=[None]; _K12={}      # residues at the three poles
def _rho(j,x): a=Bj(j,x); return -.5*RHOT*a[0]-.5*RHOW*a[1]      # what the flow of bT, bW returns is +g12^2 rho_j(x)/(x+1/x-3);  rho_j=-residue at the pole only
def _r4(j,x):
    """residue at x+1/x=4, continued in x with the zero modes of the two spin-4 operators of dimension 6 (fitted to x_p and x_t, holds for x_plaq to 1 per cent)"""
    if _AB[0] is None: a,b=W6('p',_x0[1]),W6('t',_x0[1]); _AB[0]=np.linalg.solve([[a[1],a[2]],[b[1],b[2]]],[_R12['p',0][1],_R12['t',0][1]])
    w=W6(j,x); return _AB[0][0]*w[1]+_AB[0][1]*w[2]
def DS12(j,x,sg,par,g2,I4,I5):
    """part of g12^2 S12_j that S12 and the flow do not contain (option p12; added in version 11).  S12 is the table minus constant residues at its three poles:
    (1) x+1/x=3: the flow of bT, bW returns rho_j(x), not rho_j(x0): remainder [rho_j(x)-rho_j(x0)]/(x+1/x-3);
    (2) x+1/x=4, spin-4 operators of dimension 6, and (3) 2/x-2x=6, scalar descendant of the energy operator: only the powers l^-4 and l^-(2+4x) belong to free couplings.  These couplings have the source g12^2, so that
        r4 g12^2/(x+1/x-4) -> r4 I4,  I4=-2 int_20^l (l'/l)^4 g12(l')^2 dln l',     r5 g12^2/(2/x-2x-6) -> r5 I5,  I5=-int_20^l (l'/l)^(2+4x) g12(l')^2 dln l'
    along the actual flow, finite at the poles;  for g12^2 = power of l:  [g12^2-g12(20)^2 (l/20)^-4]/(x+1/x-4) and the corresponding expression for (3).   (That form was used first; near the pole it is wrong, because g12^2 does not fall with the power 2(x+1/x-2) exactly:  reviews/review_M3g.md)"""
    if j not in _K12: _K12[j]=(_rho(j,_x0[0]),_r4(j,_x0[1]) if j in ('p','t','pl') else 0.)
    f3,f4=x+1/x-3,x+1/x-4; r0,q0=_K12[j]; o=sg*g2*(_rho(j,x)-r0)/(f3 if abs(f3)>1e-7 else 1e-7)
    if j in ('p','t','pl'): r=_r4(j,x); o+=sg*(g2*(q0-r)/(f4 if abs(f4)>1e-7 else 1e-7)+r*I4)
    if j in ('p','s'): o+=(par if j=='p' else 1)*_R12[j,1][2]*I5
    return o
_DL=[0.]      # ln(l_e/l) of the T Tbar dressing at which E0 is evaluated (set by dress)
def source12(kind,v0,lams,k5):
    """I4, I5 of DS12 as functions of ln(l/20), for the couplings v0 at l=20"""
    t=np.linspace(min(0.,min(lams))-.2,max(0.,max(lams))+.2,int((max(0.,max(lams))-min(0.,min(lams))+.4)/.02)+2); V=flow(kind,v0,t,k5); h=np.array([v[6]**2 for v in V]); P=CubicSpline(t,np.array([2+4*th.xp_of(kind,v[0]) for v in V])).cs.antiderivative()(t); P=P-float(CubicSpline(t,P)(0.))
    a,b=[CubicSpline(t,np.exp(q)*h).cs.antiderivative() for q in (4*t,P)]; a0,b0=float(a(0.)),float(b(0.)); c,d=CubicSpline(t,-2*np.exp(-4*t)*(a(t)-a0)),CubicSpline(t,-np.exp(-P)*(b(t)-b0)); return lambda L:(float(c(L)),float(d(L)))
_xc=np.array([r['x'] for r in _c12]); _X={(g,j):CubicSpline(_xc,[(1 if g=='row' else -1)*r['X_'+j][0]+r['X_'+j][1] for r in _c12]) for g in ('row','diag') for j in ('s','pl')}
def X12(g,j,x): return float(_X[g,j](min(max(x,_xc[0]),_xc[-1])))
_XV={k:CubicSpline(*zip(*[(r['x'],r[f'XV{k}_s']) for r in _c12 if f'XV{k}_s' in r and abs(r['x']-.25)>.01])) for k in 'em'}; _ZV={k:CubicSpline(*zip(*[(r['x'],r[f'Z{k}_s']) for r in _c12 if f'Z{k}_s' in r and abs(r['x']-.25)>.01])) for k in 'em'}
def XV(kind,x): return float(_XV[kind](min(x,.232) if kind=='e' else max(x,.268))),float(_ZV[kind](min(x,.232) if kind=='e' else max(x,.268)))
# ---- Z2-odd partners (levels 'pb','tb','plb': (|n>-|-n>)/sqrt2, twisted sector = diagonal geometry with an odd number of sites): every term that turns |n> into |-n> changes its sign.
#      Off-diagonal parts of the coefficients: hpt/odd2.py (second order), hpt/oddp.py (gam^4, gam^2 g^2);  terms with an odd number of V on the resonant level: g -> -g
ODD=('pb','tb','plb'); _OF={}
def _loadO():
    f=os.path.join(DATA,'hpt/odd2.json')
    if os.path.exists(f):
        T=json.load(open(f)); X=lambda k:np.array([r['x'] for r in T[k]]); sg=lambda k,g,c:[(1 if g=='row' else -1)*r['off'][0]+r['off'][1] for r in T[k]]
        for g in ('row','diag'):
            _OF['S',g]=CubicSpline(X('S'),sg('S',g,0))
            for k in 'TW': _OF[k,g]=CubicSpline(X(k),sg(k,g,0))
        x=np.array([a for a in X('12') if a>.24]); v=np.array([r['off'] for r in T['12'] if r['x']>.24]); f_=lambda a:2/a-2*a-6; F=CubicSpline(x,v*f_(x)); x0=brentq(f_,.28,.33); _OF['12']=CubicSpline(x,v-float(F(x0))/f_(x))      # pole at the descendant of the energy operator removed (free amplitude)
    f=os.path.join(DATA,'hpt/kjs/ODD.jsonl')
    if os.path.exists(f):
        T={}
        for l in open(f):
            r=json.loads(l)
            if r['part']=='off': T.setdefault((r['ops'],r['lev']),{})[r['x']]=r['E']
        for (op,lv),v in T.items():
            xs=[a for a in sorted(v) if op=='OOOO' or a<XRMAX+.02]
            if len(xs)<4: continue
            for g in ('row','diag'):
                y=np.array([v[a][g] for a in xs])
                if op=='OOOO' and lv=='t': y=y-np.array([th.RES6/(a-1/6) for a in xs])      # pole at x_p=1/6 as for the even level
                if op=='OOVV': y=y-np.array([_kn(g,a) for a in xs])
                _OF[op,lv,g]=(CubicSpline(xs,y),xs[0],xs[-1])
def _kn(g,x): S=float(_OF['S',g](x)); S1=(float(_OF['S',g](x+1e-4))-float(_OF['S',g](x-1e-4)))/2e-4; w=16*x-2; return -S/(16*w*w)-S1/(16*w)-(DOE+(4/(1-2*x)+1/(1+x))/16)*S/w+1.125*(1+x)*S*(x-1/12)/(1-w)      # as taboovv.known, off-diagonal part of S_p
def Soff(g,x): return float(_OF['S',g](min(max(x,.117),.49)))
def Qoff(g,x): x=min(max(x,_xo[0]),_xo[-1]); return float(_OF['T',g](x)),float(_OF['W',g](x))
def S12off(x): return 0. if x<X12LO else float(_OF['12'](x))
def OFF(op,lv,g,x):
    if (op,lv,g) not in _OF: return 0.
    f,a,b=_OF[op,lv,g]; return float(f(min(max(x,a),b)))
# ---- contact terms of the spin-4 currents with the first-order operators (hpt/firstb.py): relative shift 1+sgn(bT KT+bW KW)
def KV(D): a2=D; return a2*a2/12-a2/24,a2*a2/3-11*a2/12          # resonant level, operator of dimension D=a^2 (V or its dual);  sigma: -1/2 of it
def K12(x): r=[(-b*b/24+b/48,-b*b/6+11*b/24) for b in (x+1/x+2,x+1/x-2)]; return (r[0][0]+r[1][0])/2,(r[0][1]+r[1][1])/2
_fb=json.load(open(os.path.join(DATA,'hpt/firstb.json'))); _xf=np.array([r['x'] for r in _fb]); _KO=[CubicSpline(_xf,[r[k] for r in _fb]) for k in 'TW']
def KO(x): x=min(max(x,_xf[0]-.01),_xf[-1]); return float(_KO[0](x)),float(_KO[1](x))
# second-order contact term of the spin-4 currents with themselves (coefficient of the double pole in <B B>, exact):  e += (bT^2 TT+2 bT bW TW+bW^2 WW)/2
def KBB(j,h): return (129/17920,-15/256,1569/4480) if j=='s' else (((8*h-5)*h+39/40)*h-81/2240,((32*h-20)*h+3)*h,((128*h-80)*h+42/5)*h-27/70)
# ---- flow of v=(y,g,ln gam,u,bT,bW,g12); bT,bW,g12: dimensionless values at the running length
XMIX=.34
#  v[2]=gam(l), the coupling of the un-normalised O=(c11 dJ+c2 J^2-b/12)e^{iq phi} of norm N(x)=(1-2x)^2/(2(1+x));  the unit-normalised operator has gamhat=gam sqrt(N) and
#      d gamhat/dL = -x gamhat - DO g^2 gamhat [- M g g12],   d g12/dL = -(x+1/x-2) g12 [- D12 g^2 g12 - M g gamhat]     ([..]: kind 'm' only, V x O <-> (1,2), M=sqrt(1+x)/(2x))
#  DO, D12: second-order energies of the states O and (1,2) at w=0 without their poles (hpt/dO.py).  Kind 'e': HA,RU,RT,RW are the residues of the gam^2 g^2 coefficients at 2w+2x=0 (x_p) and 2w+2x=2 (T Tbar, spin-4 currents), hpt/taboovv.py
from hpt.taboovv import HA,RU,RT,RW,DOE,Rtab,_T as _Rt
DOM,D12M=-17/24+5/4,25/8-5/4; SCH=[HA]; FE5=[1.]; H4=[0.]      # H4: gam^4 correction of the g^2 term in the flow of x_p, dx_p/dt=-(g^2/8)exp(2 H4 gam^4);  not computed;  FE5: factor of the computed gam^4 g term beyond the exponentiated gam^2 g term (tests)
# constants of the flow in powers of g (V alone), all known exactly (ttbar7.py):  dx_p/dt or dy/dt=-g^2/8+g^4/8+K6 g^6,  dg/dt=-w g-(3/2)g^3+K5 g^5+K7 g^7,  du/dt=-2u-(9/2)g^2+R4 g^4+R6 g^6+R8 g^8.
#   K5=3/8 and K7=3/16+4 K6: fixed points connected by the flow at imaginary coupling, 1/|w_UV|=1/w_IR+1 (K5 also from the symmetries SU(2), S4: sym7.py);  K6: amplitude of V in the XXZ chain;  R4,R6,R8: poles of its T Tbar amplitude at w=1/2,1/3,1/4 (Lukyanov, cond-mat/9712314)
K5=.375; K6=-3*1.2020569031595942/32-33/512; K7=3/16+4*K6; R6=-17.1001904; R8=37.8040592
FLOW=(K5,K6,K7,R6,R8); FLOW5=(K5,0.,0.,R6,0.)      # FLOW5: one order lower (variation)
# the next order, K8 g^8, K9 g^9, R10 g^10 (variation), from the same source (reviews/review_M3d.md; checked in ttbar7.py)
K8=(11+88*1.2020569031595942+24*1.0369277551433699)/384; K9=(7+128*1.2020569031595942+48*1.0369277551433699)/256; R10=-85.268286; FLOW8=(*FLOW,K8,K9,R10)
def beta(kind,v,k5=FLOW):
    """k5: the five constants (k5,k6,k7,r6,r8), or eight: (...,k8,k9,r10)"""
    y,g,G,u,bT,bW,h=v; g2=g*g; h2=h*h; G2=G*G; g4=g2*g2
    if len(k5)>5: k5,k6,k7,r6,r8,k8,k9,r10=k5; k6+=k8*g2; k7+=k9*g2; r8+=r10*g2
    else: k5,k6,k7,r6,r8=k5
    if kind=='e':
        HS=SCH[0]; dy=-g2/8*(math.exp(2*H4[0]*G2*G2) if H4[0] else 1.)+g2*g2/8+k6*g2*g4+(HS-HA)/4*G2*g2; dG=-(y+DOE*g2)*G+(2/(1-2*y)+.5/(1+y))*dy*G
        return (dy,-(16*y-2)*g-1.5*g*g2+(k5+k7*g2)*g*g4+th.RHO4*G2*G2+2*HS*G*dG*g,dG,-2*u-4.5*g2+(th.R4+r6*g2+r8*g4)*g4+(RU+9*HS)*G2*g2,-2*bT+RHOT*h2+RT*G2*g2,-(2+1.5*g2)*bW+RHOW*h2+RW*G2*g2,-(y+1/y-2)*h)
    x=.0625/y; dy=-g2/8+g2*g2/8+k6*g2*g4; dx=-16*x*x*dy; z=1-2*x; M=math.sqrt(1+x)/(2*x); sN=z/math.sqrt(2*(1+x))
    return (dy,-(16*y-2)*g-1.5*g*g2+(k5+k7*g2)*g*g4,-(x+DOM*g2)*G+(2/z+.5/(1+x))*dx*G-MIX*M*g*h/sN,-2*u-4.5*g2+(th.R4+r6*g2+r8*g4)*g4,-2*bT+RHOT*h2,-(2+1.5*g2)*bW+RHOW*h2,-(x+1/x-2+MIX*D12M*g2)*h-M*sN*g*G)
MIX=1.
def step(kind,v,h,k5=FLOW):
    k1=beta(kind,v,k5); k2=beta(kind,[a+h/2*b for a,b in zip(v,k1)],k5); k3=beta(kind,[a+h/2*b for a,b in zip(v,k2)],k5); k4=beta(kind,[a+h*b for a,b in zip(v,k3)],k5); return [a+h/6*(p+2*q+2*r+s) for a,p,q,r,s in zip(v,k1,k2,k3,k4)]
CLIP=((.02,.6),(-3,3),(-9,9),(-5,5),(-9,9),(-9,9),(-9,9))
def flow(kind,v0,lams,k5=FLOW,dl=.03):
    o=[None]*len(lams)
    for sg in (1,-1):
        v=[float(a) for a in v0]; L=0.
        for i in [i for i in np.argsort(sg*np.asarray(lams)) if sg*lams[i]>=0]:
            d=sg*lams[i]-L; n=max(1,int(d/dl)+1) if d>1e-12 else 0
            for _ in range(n): v=[min(max(a,p),q) for a,(p,q) in zip(step(kind,v,sg*d/n,k5),CLIP)]
            L=sg*lams[i]; o[i]=v
    return o
XRMAX=.1705      # for larger x_p (xi<=1.8) the gam^2 g^2 and gam^4 g coefficients are not computed (gam^2 g^2: value at the end of the table; gam^4 g: exponentiated gam^2 g term; both with a free amplitude of natural size)
_e5={}
if os.path.exists(os.path.join(DATA,'hpt/kjs/OOOOV2.jsonl')):
    for _l in open(os.path.join(DATA,'hpt/kjs/OOOOV2.jsonl')): _r=json.loads(_l); _e5[_r['x']]=_r['E']
_D5={}      # E5 - E3^2/sqrt2 (what the exponentiation of the gam^2 g term does not give): one table value: constant;  two or more: pole at x_p=1/5 + constant (+ linear, ...)
def _e5fit():
    xs=np.array(sorted(_e5)); n=len(xs)
    for g in ('row','diag'):
        d=np.array([_e5[x][g]-th.E3(g,'t',float(x))**2/R2 for x in xs]); A=np.array([[1/(10*x-2)]+[(x-.14)**k for k in range(n-1)] for x in xs]) if n>1 else np.ones((1,1)); _D5[g]=np.linalg.lstsq(A,d,rcond=None)[0]
if _e5: _e5fit()
W5=.25 if len(_e5)==1 else .1      # prior width of the remainder in units of the natural width (x_p<XRMAX)
def E5(g,x):
    """gam^4 g coefficient of the energy level, x_p<XRMAX; the pole at x_p=1/5 (gam^3 g -> (3,0) descendant) belongs to the free amplitude c3"""
    c=_D5[g]; x=min(max(x,.115),XRMAX); return th.E3(g,'t',x)**2/R2+(float(c[0]) if len(c)==1 else float(c[0]/(10*x-2)+sum(a*(x-.14)**k for k,a in enumerate(c[1:]))))
# ---- sigma (twisted sector), hpt/ktw.py, hpt/ktw4.py: gam^2 g (E3S), gam^4 (E4S), gam^2 g^2 (RS), and in the splitting of the two components gam^3 (G3S), gam^3 g (G31S);  used if 'S' is in opt['use'], kind 'e'
SIG={}
def _loadS():
    f=os.path.join(DATA,'hpt/kjs/SIG.jsonl')
    if not os.path.exists(f): return
    T={}
    for l in open(f): r=json.loads(l); T.setdefault(r['ops'],{})[r['x']]=r['E']
    x3=[x for x in sorted(T.get('OOV',{})) if x<.246]; cs=lambda x:R2*4**(-16*x)
    if len(x3)>=5:
        for g in ('row','diag'): SIG['E3',g]=CubicSpline(x3,[T['OOV'][x][g]*(x-.25) for x in x3])      # pole at x_p=1/4
    xg=sorted(T.get('OOO',{}))
    if len(xg)>=5: SIG['G3']=CubicSpline(xg,[T['OOO'][x]['row'] for x in xg])
    x4=sorted(T.get('OOOO',{}))
    if len(x4)>=5:
        for g in ('row','diag'): SIG['E4',g]=CubicSpline(x4,[T['OOOO'][x][g]-cs(x)*th.RHO4/12/(x-1/6) for x in x4]); SIG['x4']=(x4[0],x4[-1])
    xr_=[x for x in sorted(T.get('OOVV',{})) if x<XRMAX+.02]
    if len(xr_)>=5:
        from hpt.taboovv import known,SF
        for g in ('row','diag'): sg=1 if g=='row' else -1; SIG['R',g]=CubicSpline(xr_,[T['OOVV'][x][g]-known(g,'s',x)-(RU/(24*24*4)+sg*(RT*BT(1/16)+RW*BWS))/(6-34*x) for x in xr_])
    xo=sorted(T.get('OOOV',{}))
    if len(xo)>=5: SIG['G31']=CubicSpline(xo,[T['OOOV'][x]['row']*(x-.2)*(x-.25) for x in xo]); SIG['x31']=(xo[0],min(xo[-1],.24)); SIG['r31']=float(SIG['G31'](.2))/(.2-.25)      # poles at x_p=1/5 (resonance gam^3 g -> (3,0) descendant; residue r31) and 1/4
def E3S(g,x): return float(SIG['E3',g](min(max(x,.112),.24)))/(min(max(x,.112),.24)-.25)
def E4S(g,x): a,b=SIG['x4']; x=min(max(x,a),b); return float(SIG['E4',g](x))      # absolute; without the pole at x_p=1/6 (contained in the flow of g)
def G31S(x):
    """gam^3 g in the half splitting of the two components of sigma, without the pole at x_p=1/5 (see POLE31)"""
    a,b=SIG['x31']; x=min(max(x,a),b); d=x-.2; x=x if abs(d)>.001 else .2+math.copysign(.001,d); return float(SIG['G31'](x))/((x-.2)*(x-.25))-SIG['r31']/(x-.2)
def POLE31(P,l,G,g):
    """resonance of gam^3 g with the (3,0) descendant: r31/(x_p-1/5) (gam^3 g - (gam^3 g)(20) (l/20)^(-9 x_p)), finite at x_p=1/5; the subtracted power belongs to the free amplitude c3"""
    d=P[0]-.2; d=d if abs(d)>1e-4 else math.copysign(1e-4,d); return SIG['r31']/d*(G**3*g-P[2]**3*P[1]*(l/LREF)**(-9*P[0])) if 'r31' in SIG else 0.
def RS(g,x,HS): x=min(max(x,.115),.19); return float(SIG['R',g](x))-2*HS*th.Dv('s',16*x-2)-float(_Rt[g,'0'](x))
def raw(kind,j,y,g,G,geo,o,par=1):
    """theory.raw with g -> g exp(HS gam^2) and the computed gam^2 g^2 coefficients (kind 'e')"""
    if kind=='m':
        e=th.raw(kind,j,y,-g if (par<0 and j=='pl') else g,G,geo,o['order'],o['use'])      # resonant level: g -> -g
        if par<0 and j in ('p','t') and G: x=th.xp_of(kind,y); e+=(2*G*G*Soff(geo,x) if j=='p' else 0.)-(2*OFF('OOOO',j,geo,x)*G**4 if 'E4' in o['use'] else 0.)
        return e
    w=16*y-2; G2=G*G; g2=g*g; HS=SCH[0]; use=o['use']; e=-1/12+th.Dv('0',w)*g2+th.Hv('0',w)*g2*g2-G2*th.Sj(geo,'0',y)+(th.E4(geo,'0',y)*G2*G2 if 'E4' in use else 0.)+(Rtab(geo,'0',y,HS)*G2*g2 if 'R' in use else 0.)
    if j=='0': return e
    C=R2*4**(-(2+w)) if j=='s' else (par/R2 if j=='t' else 0.); e+=th.Xl(kind,j,y)+C*g+th.Dv(j,w)*g2+par*th.Fv(j,w)*g2*g+th.Hv(j,w)*g2*g2-G2*(th.Sj(geo,j,y)-(2*Soff(geo,y) if (par<0 and j=='p') else 0.))
    if j=='t':      # g/sqrt2 (1+sqrt2 E3 gam^2+sqrt2 E5 gam^4) exp(-HS gam^2), exponentiated (o['lin']: as it stands)
        c=th.E3(geo,j,y) if 'E3' in use else 0.; q=R2*E5(geo,y) if 'E5' in use else (0. if o.get('lin') else c*c)
        e+=par*g/R2*(math.exp(-HS*G2)*(1+R2*c*G2+q*G2*G2)-1 if o.get('lin') else math.expm1((R2*c-HS)*G2+FE5[0]*(q-c*c)*G2*G2))
    elif 'E3' in use and j=='p': e+=par*th.E3(geo,j,y)*G2*g
    if j=='s' and 'S' in use:      # as for the resonant level: C g exp((E3S/C-HS) gam^2)
        if ('E3',geo) in SIG and 'E3' in use: e+=C*g*((E3S(geo,y)/C-HS)*G2 if o.get('lin') else math.expm1((E3S(geo,y)/C-HS)*G2))
        if ('E4',geo) in SIG and 'E4' in use: e+=(E4S(geo,y)-th.E4(geo,'0',y))*G2*G2
        if ('R',geo) in SIG and 'R' in use and y<XRMAX: e+=RS(geo,y,HS)*G2*g2
        return e
    if 'E4' in use: e+=(th.E4(geo,j,y)-(2*OFF('OOOO',j,geo,y) if (par<0 and j in ('p','t')) else 0.))*G2*G2
    if 'R' in use and j!='s': e+=(Rtab(geo,j,y,HS)-(2*OFF('OOVV',j,geo,y) if (par<0 and j=='p') else 0.))*G2*g2
    return e
def ZREG(x): return ZVm(x)+MIX*th.uspl(x)*(1+x)*R2/(4*x*(1-2*x)*(1/x-2))      # pole at w=0 (mixing O <-> (1,2)) removed, it is contained in the flow
def ZVm(x): return float(_ZV['m'](max(x,.268)))
def res2(kind,j,w,g,g20):
    """g^2 terms for w>=WG (xi=.6, w=2.01, only): D_j g^2 has a pole at w=2, where g^2 feeds the dimension-6 operator J^3 Jbar^3 (residue +-(4/9)Z3(kL)Z3(kR), data/tests/w6.txt);  the combination
    [D g^2 - R g(20)^2 (l/20)^-4]/(w-2) is finite, the subtracted l^-4 term belongs to the free coupling w33.  (l/20)^-4 is written as (g/g(20))^(4/w)"""
    if w<th.WG or not g or not g20: return 0.
    m=th.MAP[kind].get(j,j); f=th._D[m]; R=float(f(2.)); d=w-2; q=g20*g20*abs(g/g20)**(4/w); d=d if abs(d)>1e-3 else math.copysign(1e-3,d); r=(float(f(w))*g*g-R*q)/d
    return r
def R1(kind,j,g,o):
    """g^2 b terms, part with the pole r1/(w-1) that the tables QV do not contain (resonance with the spin-4 operators of dimension 6):  r1 [g^2 b-(g^2 b)(20)(l/20)^-4]/(w-1) = -2 r1 int_20^l (l'/l)^4 g^2 b dln l', finite at w=1;  the subtracted l^-4 term belongs to the free couplings w51, w51'.
    The integral is done for g^2 = power of l between 20 and l.  Returns the coefficients of bT, bW.  Not in the reference fits (variation 'pole at w=1 of g^2 b');  found by the reviewer of review_M3d"""
    m=th.MAP[kind].get(j,j); L=o['lam']; g0=o['g20']; z=2*math.log(abs(g/g0))+2*L; f=-2*g0*g0*math.exp(-2*L)*L*(math.expm1(z)/z if abs(z)>1e-9 else 1.); return QVR1[m,0]*f,QVR1[m,1]*f
def E0(kind,j,v,geo,o,s=0):
    """energy e_j (without T Tbar) at the couplings v;  s=+-1: the two components of sigma (row geometry)"""
    par=1
    if j in ODD: j=j[:-1]; par=-1
    y,g,G,_,bT,bW,g12=v; x=th.xp_of(kind,y); w=16*y-2; sg=1 if geo=='row' else -1; G2=G*G
    e=raw(kind,j,y,g,G,geo,o,par); T,W=Bj(j,x)
    if w>=th.WG: e+=res2(kind,j,w,g,o['g20'])+(res2(kind,'0',w,g,o['g20']) if j!='0' else 0.)
    if o['bx']:
        qv=QV(kind,j,w) if w<th.WG else (0.,0.); qo=QO(geo,j,x); qo=[a-2*b for a,b in zip(qo,Qoff(geo,x))] if (par<0 and j=='p') else qo; T+=g*g*qv[0]+G2*qo[0]; W+=g*g*qv[1]+G2*qo[1]
        if o.get('r1') and w<th.WG and g and o['g20']: a=R1(kind,j,g,o); T+=a[0]; W+=a[1]
    if o['bx']:
        m=th.MAP[kind].get(j,j); c1=par/R2 if m=='t' else (-.5*R2*4**-(2+w) if j=='s' else 0.)
        if c1: kv=KV(2+w); T+=c1*g*kv[0]; W+=c1*g*kv[1]
        kb=KBB(j,H_[j](x)); e+=.5*(bT*bT*kb[0]+2*bT*bW*kb[1]+bW*bW*kb[2])
    e+=sg*(bT*T+bW*W)
    if o['x12']:
        e-=g12*g12*(S12(geo,j,x)-(2*S12off(x) if (par<0 and j=='p') else 0.))
        if o.get('src12') and x>=X12LO: e-=DS12(j,x,sg,par,g12*g12,*o['src12'](o['lam']+_DL[0]))
        if j in ('s','pl'): e-=par*G*g12*X12(geo,j,x)*(o['sX'] if j=='pl' else 1.)
    if s: xv,zv=((XV(kind,x)[0],ZREG(x) if kind=='m' else XV(kind,x)[1]) if (w<th.WG or kind=='m') else (0.,0.)); ko=KO(x) if o['bx'] else (0.,0.); k2=K12(x) if o['bx'] else (0.,0.); e+=s*(2*(th.uspl(x)+bT*ko[0]+bW*ko[1])*G+2*R2*4**-(x+1/x)*g12*(1+bT*k2[0]+bW*k2[1])-2*g*G*xv-2*g*g12*zv)
    if s and kind=='e' and 'S' in o['use']:
        if 'G3' in SIG and 'E3' in o['use']: e+=s*float(SIG['G3'](y))*G2*G
        if 'G31' in SIG and 'E4' in o['use']: e+=s*(G31S(y)+2*SCH[0]*XV(kind,x)[0])*G2*G*g
    return e
def dress(kind,E,v0):
    """T Tbar dressing l=l_e(1+u E/4), e=E(1+u E/4) at l_e;  returns e, d=ln(l_e/l), J=response to a small addition to E"""
    def EE(d):
        v=step(kind,v0,d) if d else v0; _DL[0]=d
        try: return E(v),v[3]
        finally: _DL[0]=0.
    def ev(d): e,u=EE(d); f=min(max(1+u*e/4,.2),5.); return e*f,-math.log(f)-d
    d1=0.; r1,q1=ev(d1)
    if abs(q1)>1e-13:
        d0,q0=d1,q1; d1=q0; r1,q1=ev(d1)
        for _ in range(40):
            if abs(q1)<1e-12 or q1==q0: break
            d2=d1-q1*(d1-d0)/(q1-q0); d0,q0=d1,q1; d1=d2; r1,q1=ev(d1)
    h=1e-4; (ep,up),(em,um),(e,u)=EE(d1+h),EE(d1-h),EE(d1); E1=(ep-em)/(2*h); u1=(up-um)/(2*h); f=1+u*e/4; df=u/4/(1+(u1*e+u*E1)/(4*f)); return r1,d1,f*(1-E1*df/f)+e*df
_loadS(); _loadO()
HOOK=[None]
SHARED=('g3','g4','g5','g6','g7','g8','g9','g10','bg3')      # amplitudes common to both geometries: scalar operators only (g^n), or one spin-4 insertion (bT g^3: opposite sign in row and diagonal geometry)
OPT=dict(order=4,use=('E3','E4','R','E5','S'),bx=True,x12=True,sX=1.,lin=False,r1=False,p12=True)
def model(kind,P,geos,lams,o=OPT,k5=FLOW):
    """list over geometries of (couplings, {level: value; 'c','sp'}, {level: (d,J)})"""
    v0=[P[0],P[1],P[2],P[3],P[4]/LREF**2,P[5]/LREF**2,P[6]]; out=[]; o=dict(o,g20=P[1]); p12=o.get('p12') and kind=='m' and th.xp_of(kind,P[0])>X12LO-.01
    if p12: o['src12']=source12(kind,v0,lams,k5)
    for v,q,lam in zip(flow(kind,v0,lams,k5),geos,lams):
        g=q[0]; r={}; J={}
        if o.get('r1') or o.get('p12'): o=dict(o,lam=float(lam))
        if g=='odd':      # absolute energies e_j=x_j-c/12: there is no ground state in the twisted sector
            for j in ODD: r[j],*J[j]=dress(kind,lambda z,j=j:E0(kind,j,z,'diag',o),v)
            out.append((v,r,J)); continue
        for j in ('0','p','t','pl'): r[j],*J[j]=dress(kind,lambda z,j=j:E0(kind,j,z,g,o),v)
        if g=='row': a,b=[dress(kind,lambda z,s=s:E0(kind,'s',z,g,o,s),v) for s in (1,-1)]; r['s']=(a[0]+b[0])/2; r['sp']=(a[0]-b[0])/2; J['s']=[(a[1]+b[1])/2,(a[2]+b[2])/2]
        else: r['s'],*J['s']=dress(kind,lambda z:E0(kind,'s',z,g,o),v)
        e0=r.pop('0'); out.append((v,{**{k:(r[k]-e0 if k!='sp' else r[k]) for k in r},'c':-12*e0},J))
    return out
#   xi : kind, x_p(20), g(20), T0, gam(20), u(20), bT, bW, g12(20)
START={0.001:('m',0.41336,0.334,0.659640,-0.116,-0.387,-10.3,-0.1,-0.035),
 0.005:('m',0.41065,0.3285,0.658610,-0.115,-0.381,-10.3,-0.1,-0.035),
 0.02:('m',0.399941,0.315198,0.654998,-0.154104,-0.347877,-10.3744,-0.29514,-0.0158628),
 0.05:('m',0.380778,0.269194,0.647255,-0.0630005,-0.311486,-11.0565,-0.0644377,-0.0190928),
 0.1:('m',0.354871,0.214562,0.635078,-0.0355643,-0.251305,-10.5955,-0.142744,-0.0240851),
 0.15:('m',0.334471,0.170999,0.623383,-0.0213163,-0.204526,-10.4386,-0.171108,-0.024871),
 0.2:('m',0.317991,0.136592,0.612135,-0.00978416,-0.1674,-10.3684,-0.204801,-0.0210692),
 0.3:('m',0.293027,0.087946,0.590912,0.0221142,-0.113118,-10.1609,-0.222364,-0.0214749),
 0.4:('m',0.274821,0.0580769,0.571252,0.0537339,-0.0792118,-10.069,-0.210152,-0.0208405),
 0.6:('m',0.249387,0.0298589,0.536086,0.114878,-0.0469937,-10.2282,-0.0809015,-0.0212554),
 0.8:('e',0.231636,0.00857555,0.505673,0.18112,-0.0280684,-9.78729,-0.183481,-0.0108426),
 1.0:('e',0.217819,0.0119548,0.479209,0.241892,-0.0217935,-9.72691,-0.130178,-0.0080514),
 1.4:('e',0.196261,0.0169508,0.435621,0.354195,-0.0148718,-9.90399,0.0695376,-0.00279063),
 1.8:('e',0.17898,0.0204461,0.401393,0.452319,-0.0178363,-12.2624,0.800042,-0.000858192),
 2.2:('e',0.164128,0.0218647,0.373907,0.537955,-0.0225263,-14.0147,1.27218,-0.000475157),
 2.6:('e',0.15085,0.0213771,0.351392,0.615396,-0.019665,-15.2071,1.406,-8.20382e-05),
 3.0:('e',0.139046,0.0206911,0.332626,0.678047,-0.0177777,-16.2791,1.48309,-1.9979e-05),
 3.2:('e',0.133472,0.0240143,0.324368,0.706133,-0.0153609,-16.4335,1.4541,-1.4991e-05),
 3.4:('e',0.128656,0.0177,0.316746,0.7344,-0.0065,-17.6,1.58,0),
 3.5:('e',0.126119,0.017,0.31315,0.7485,-0.0021,-18,1.58,0)}
_ot=th.J_('hpt/kjs/OT.json'); _xt=np.array([r['x'] for r in _ot]); OT={(g,k):CubicSpline(_xt,[r[k][g] for r in _ot]) for g in ('row','diag') for k in ('p','t')}; _u3=CubicSpline(_xt,[r['u3'] for r in _ot])
def nuis(kind,g,k,l,v,G,xr,o):
    """terms that are not computed, for one level (k='c': central charge): list of (name, value, prior mean, prior width).
    Pure products of couplings: coefficient of order one (kG, k3);  l^-4, l^-6: scale s*l0^4, s*l0^6.  xr: fixed reference value of x_p used in the widths only"""
    y,cg,_,u_,bT,bW,g12=v; w=(16*xr if kind=='e' else 1/xr)-2; m=th.MAP[kind].get(k,k); sc=12. if k=='c' else 1.; kG,s,k3,l0=o['kG'],o['s'],o['k3'],o['l0']; Cs=R2*4**(-(2+w)); out=[]; mini=o['mini']; res=(m=='t'); g2=cg*cg; G2=G*G
    a=lambda n,val_,w_,mean=0.: allowed(kind,k,n) and out.append((n,val_,mean*sc,max(w_*sc*(1e-9 if mini and n not in o['keep'] and f'{k}:{n}' not in o['keep'] else 1.),1e-12)))
    if k=='s':      # g^3, g^4 of sigma: computed (theory.py, v4s.json) or free
        c_=th._vs is not None and w<th.WG; a('g3',cg**3,(.001 if c_ else .03)*k3,0. if c_ else .0074); a('g4',g2*g2,(.005 if c_ else .05)*k3)
    a('g5',cg**5,k3 if k!='s' else .1*k3)
    WG6=10. if m=='pl' else 2.; a('g6',cg**6,WG6*k3 if k!='s' else .1*k3)      # level with charge 2 (KT side: x_t): 10 (2 until version 9).  The chain gives -1.3...+.2 for w<.4 (xxz7.py; the first comparison, with r6 alone, had suggested -5...-9);  for larger w the coefficient is unknown (g^4: pole at w=3/2; g^6: pole at w=4/3 by power counting).  Effect of the width: kside7.py
    for n_ in range(7,o.get('gmax',6)+1): a(f'g{n_}',cg**n_,(WG6 if k!='s' else .1)*2.**(n_-6)*k3)      # variation of record7.py: higher orders, widths continued by a factor of 2 per order
    S_=k=='s' and kind=='e' and 'S' in o['use']; s3,s4,sR=[S_ and n in o['use'] and (n,g) in SIG for n in ('E3','E4','R')]      # sigma coefficients computed (hpt/ktw4.py): remainder only
    if G:
        a('G2',G2*G2,.015*kG if (k=='s' and not s4) else .002*kG); a('G3',G2**3,max(.01,abs(th.E4(g,'0' if k=='c' else k,xr) if k!='s' else E4S(g,xr)-th.E4(g,'0',xr) if s4 else 0.))*kG)
        a('Gg',G2*cg,(.01*kG if s3 else 2*Cs*kG if k=='s' else (.01*kG if kind=='e' else (kG if res else .02*kG))),(2-SCH[0])*Cs if (k=='s' and kind=='e' and not s3) else 0.)
        if res: a('GGg',G2*G2*cg,.5*kG*(W5 if 'E5' in o['use'] else 1.))
        if s3: a('GGg',G2*G2*cg,2*Cs*kG)
        a('Ggg',G2*g2,(.05 if (kind=='e' and (k!='s' or sR) and xr<XRMAX and 'R' in o['use']) else 1.)*(3. if k=='pl' else 1.)*kG)
        if o['high'] and xr<.2:      # higher orders, natural widths (relevant for gam(20)>.5)
            h_=o['high']; a('G4',G2**4,.01*kG*h_); a('G5',G2**5,.01*kG*h_); a('GGgg',G2*G2*g2,kG*h_)
            if res: a('G3g',G2**3*cg,.5*kG*h_); a('G4g',G2**4*cg,.5*kG*h_)
    # remaining products of third and fourth order, each with its own shape and a coefficient of order one
    cf=kG*(1. if (res or k=='pl') else (.3 if k in ('s','c') else .5))
    for n_,v_ in (('12g',g12*g12*cg),('G12g',G*g12*cg),('123',g12**3),('bG12',bT*G*g12),('b12',bT*g12*g12),('bg3',(1 if g=='row' else -1)*bT*cg**3),('bGg',bT*G2*cg),('bG4',bT*G2*G2)): a(n_,v_,cf)
    if w>=th.WG and k!='s': a('bgg',(1 if g=='row' else -1)*bT*g2,5*kG)      # bT g^2: computed below w=1.8 only (pole at w=2)
    a('4',l**-4,s*l0**4*(o['s4'] if k in ('s','c') else 1.)); a('6',l**-6,s*l0**6)
    for n_ in o['pw'] if not mini else (): a(str(n_),float(l)**-n_,s*l0**n_)      # l^-8, l^-10 with the same rule for the natural size (needed by the free energy of the rows for xi>=2.6)
    for n_,ks,pw,wd in o['extra']:                         # tests: further free amplitudes (name, levels, power or function of (l,G,g), width)
        if k in ks: a(n_,(l/LREF)**-pw if not callable(pw) else pw(l,G,cg),wd)
    return out
def allowed(kind,k,nm):
    """charge conservation: can a term of this form contribute to the level k ('c': ground state)?  sigma: always"""
    if k=='s': return True
    res=th.MAP[kind].get(k,k)=='t'; n_=k in ('p','t')      # levels with an n-charge
    if nm in ('g5','g7','g9','bg3','g3'): return res
    if nm in ('Gg','bGg'): return k in ('p','t') if kind=='e' else res
    if nm=='GGg': return True
    if nm=='123': return False
    if nm=='bG12': return k=='pl'
    if nm=='12g': return n_ if kind=='e' else k=='pl'
    if nm=='G12g': return kind=='m'
    return True
EPSO=[.05]      # width of the part of the gam^4 g, gam^6 g, gam^8 g terms of the pair x_t, partner that does not change sign (four O of equal charge), in units of the natural width
def rel(kind,k,nm):
    """relation between the amplitude of an uncomputed term of the level k and of its Z2-odd partner, from charge conservation:  (sign, independent part).   n-charges: O 1, (4,0) 4;  m-charges: (0,2) 2, (1,2) 2.
    A term that maps |n> to |-n> (total charge 2n) changes its sign, one with total charge 0 does not;  independent part 1: both kinds contribute, the amplitudes are unrelated"""
    res=th.MAP[kind].get(k,k)=='t'; vodd=nm in ('g3','g5','g7','g9','Gg','GGg','G3g','G4g','bg3','bGg')
    if k=='pl':      # (0,1): O and (4,0) have no m-charge
        if nm in ('bG12','12g','123'): return -1,0.
        return (-1,0.) if (res and vodd) else (1,0.)
    if nm in ('g4','g6','g8','g10','bgg','4','6','8','10'): return 1,0.
    if k=='t' and kind=='e':
        if vodd or nm=='12g': return -1,(EPSO[0] if nm in ('GGg','G3g','G4g') else 0.)
        if nm in ('Ggg','b12'): return 1,0.
    if k=='t' and kind=='m' and nm in ('Ggg','b12','G12g'): return 1,0.
    if k=='p' and kind=='e' and nm in ('Gg','bGg','12g'): return -1,0.
    return 1,1.
def dual(kind,u,x20,x,g20,g,G20,G,l0):
    """first-order term of the dual operator V~ ((0,2) for kind 'e', (4,0) for kind 'm') on the pair of levels that it splits (x_plaq or x_t and its partner): list of (shape, prior width).
    V~ is irrelevant, but its dimension 1/x_p or 16 x_p follows the running x_p, including the shift c gam^2 (c=2 x_p HS/16) by the second order of O.  u=ln(l/20);
    shape_0=exp(-int w~), w~=dimension(x_p(l)+c gam(l)^2)-2;  the further terms multiply it by powers of gam^2-gam_20^2 (kind 'e') or g^2-g_20^2 (kind 'm'); natural size: coupling of order one at l=l0"""
    if kind=='e':
        q=2*x20*SCH[0]/16*G20*G20; I=lambda t:t/x20+math.log((x20+q*math.exp(-2*x20*t))/(x20+q))/(2*x20*x20)-2*t; z=G*G-G20*G20; c=(1.,10.,50.,170.)
    else: I=lambda t:(16*(x20+(x if t==u else x20))/2-2)*t; z=g*g-g20*g20; c=(1.,5.,12.)
    W=math.exp(I(math.log(l0/LREF))) if kind=='e' else math.exp((16*x20-2)*math.log(l0/LREF)); f=math.exp(-I(u)); return [(f*z**k,ck*W) for k,ck in enumerate(c)]+[(f*math.exp(-2*u),3*W*(l0/LREF)**2)]      # last term: relative correction l^-2 of natural size
def YR(y,Gg):
    """O^2 changes x_p by c gam^2, hence g by the factor exp(h gam^2) (h=16c/(2x_p)+.. ~ 1-1.6, isotropic part of sqrt2 E3), hence dy/dL=-g^2 exp(2h gam^2)/8, i.e. dy=h gam^2 g^2/(4(2w+2x_p)).
    The amplitude h is a free parameter (prior 1.5+-2); the shift enters x_p, x_t, x_plaq in the ratio 1 : 4 : -1/(4x_p^2)."""
    return Gg*Gg/(4*max(2*(16*y-2)+2*y,.2))
def W6(k,x):
    """zero modes of the dimension-6 operators of the vacuum family on a primary with chiral momenta kL,kR (h=k^2/2), exact:  (3,3) = J^3 Jbar^3: J^3 -> k^3-k/4;
    (5,1)+(1,5), spin 4: two weight-5 quasi-primaries with zero modes k^5-(5/6)k^3 and k (up to mixing).  Zero for the twist fields and the ground state."""
    a={'p':x**.5,'t':2*x**.5,'pl':.5*x**-.5}.get(k)
    if a is None: return 0.,0.,0.
    q=-1. if k=='pl' else 1.; return q*(a*(a*a-.25))**2,2*q*(a**4-(5/6)*a*a)*a*a,2*q*a*a
def _gaps():
    G={}
    for f in sorted(__import__('glob').glob(os.path.join(DATA,'tc_lev/r*.jsonl'))):
        for l in open(f): d=json.loads(l); G[d['xi'],d['L']]=(d['T'],d['p0'][2]-d['p0'][1],d['dp0'][2]-d['dp0'][1])
    return G
GAPR=_gaps()
def load_odd():
    """spectra with odd N (specd_odd.py): O[xi,N]"""
    O={}
    for f in sorted(__import__('glob').glob(os.path.join(DATA,'odd/o*.jsonl'))):
        for l in open(f): d=json.loads(l); O[d['xi'],d['N']]=d
    return O
ODDDATA=load_odd()
def _two():
    f=os.path.join(DATA,'twolevel.json'); return json.load(open(f))['levels'] if os.path.exists(f) else {}
TL=_two()
def shift(g,xi,n0,var=None):
    """energy level minus lowest level of its symmetry sector, and its error, for xi<=.1, where the energy level mixes with the marginal-operator level (twolevel7.py); 0 elsewhere.  var: name of a variation of the two-level model"""
    q=TL.get(f'{xi:g} {g[0]} {n0}'); return (0.,0.) if q is None else (q['alt'].get(var,q['S']) if var else q['S'],q['err'])
def modes(g,xi,n0): return TL.get(f'{xi:g} {g[0]} {n0}',{}).get('modes',[])
def gap(g,xi,n0,dd,T):
    """distance of the energy level to the next level of the same symmetry (marginal-operator level) at temperature T"""
    if g=='row': q=GAPR[xi,n0]; return q[1]+q[2]*(T-q[0])
    return val(dd,lambda d:d['A1'][1]-d['A1'][0],T)[0]
def setup(D,R,xi,lmin,lmax,rows,diag,drop,start,ghost=None,odd=None):
    kind,x0,g0,T0,G0,u0,bT0,bW0,g120=(start or START)[xi]
    gh=lambda g,n:bool(ghost and ghost(g,n)); Ns=[N for N in sizes(D,xi) if gh('diag',N) or (lmin<=N*R2<=lmax and not (drop and drop('diag',N)))] if diag else []; Ls=[L for L in sizes(R,xi) if gh('row',L) or (lmin<=L<=lmax and not (drop and drop('row',L)))] if rows else []
    geos=[('diag',N*R2,D[(xi,N)],DIA,N) for N in Ns]+[('row',float(L),R[(xi,L)],ROW,L) for L in Ls]
    if odd: geos+=[('odd',N*R2,O_,None,N) for (x,N),O_ in sorted(ODDDATA.items()) if x==xi and (gh('odd',N) or (lmin<=N*R2<=lmax and not (drop and drop('odd',N))))]
    return kind,x0,np.array([th.y_of(kind,x0),g0,G0,u0,bT0,bW0,g120,T0]),geos,np.array([math.log(q[1]/LREF) for q in geos])
def L0(xi,start=None):
    """length scale (lattice units) of the natural size of the l^-n terms: proportional to sqrt|bT| (bT l^-2 is the leading lattice correction, spin 4), 4 for bT=-10;  bT from the table START"""
    return 4.*(abs((START.get(xi) or start[xi])[6])/10.)**.5
def fit1(D,R,xi,fix=(),lmin=16.,lmax=99.,s=.3,l0=None,l0f=1.,k3=1.,kG=2.,sd=3e-7,nit=30,rows=True,diag=True,start=None,full=False,verb=False,drop=None,inject=None,levels_=LV,withc=True,k5=FLOW,mini=False,keep=(),opt=None,g12s=1.,s4=.3,mod=None,extra=(),dmin=.3,fixg=(),ghost=None,w6s=1000.,yRs=0.,yRm=0.,high=1.,pw=(8,10),odd=ODD,dodd=1e-12,common=('t','pl'),epso=None,dvs=1.,mix=None,mixv=None,ef=1.,gamw=1.,gmax=6):
    """Joint least-squares fit of all sizes and both geometries at one fugacity (sd: assumed error of every datum), with Gaussian priors for everything that is not computed.
    ghost(geometry,size): sizes that are predicted, not fitted (weight 1e-12); result in q['ghost'].
    Mixing of the energy level with the marginal-operator level (x_p>XMIX):  mix='two' (default where data/twolevel.json has the values, xi<=.1): the energy level is taken from the two-level analysis (twolevel7.py; mixv: variation), its error enters through amplitudes of its error modes (width ef);
    mix='free' (a variation; it was the reference in version 7): second-order shift with two free amplitudes A,B common to both geometries.  The partner of x_t is not used for x_p>XMIX.
    dodd: prior width of the deviations of the partner levels that are not shared (a number, or one per level);  inject: functions of l added to the data: keys s,t,pl,c (t,pl: also added to the partner if the deviation is shared, unless its own key tb,plb is given), pb.
    Non-linear parameters theta=(NL couplings at l=20, T_c, for mix='free' also the two level-mixing amplitudes); all others enter linearly and are eliminated exactly at every step (variable projection)."""
    l0=l0 or l0f*L0(xi,start); odd=tuple(k for k in (odd or ()) if k[:-1] in levels_)
    ow=dict(OPT,**(opt or {})); o=dict(kG=kG,s=s,k3=k3,l0=l0,mini=mini,keep=keep,s4=s4,extra=extra,high=high,use=ow['use'],pw=pw,gmax=gmax); mz=lambda n:1e-9 if mini and n not in keep else 1.; MOD=mod or model
    kind,xr,P0,geos,lam=setup(D,R,xi,lmin,lmax,rows,diag,drop,start,ghost,odd); wr=16*th.y_of(kind,xr)-2; wo=(1/xr-2) if kind=='e' else (16*xr-2); w22=4*xr+1/xr-2; d12=xr+1/xr-2; C12=R2*4**-(xr+1/xr); finf=None; mixsec=xr>XMIX; mix=mix or ('two' if f'{xi:g} d 12' in TL else 'free'); two=mixsec and mix=='two'; mixing=mixsec and not two and 't' in levels_
    if 'E5' in ow['use'] and not (kind=='e' and xr<XRMAX and _e5): ow['use']=o['use']=tuple(u for u in ow['use'] if u!='E5')      # not computed there: exponentiated form
    th0=np.r_[P0,[0.,0.]] if mixing else P0.copy(); nth=len(th0)
    pm=np.r_[P0[0],P0[1],0.,P0[3],0.,0.,0.,P0[7],[0.,0.]][:nth]; ps=np.r_[.05,.5,(.1*gamw if (kind=='m' and xr>.3) else .7)*mz('gam'),.1,30.*mz('bT'),8.*mz('bW'),g12s*(l0/LREF)**d12*mz('g12'),.01,100.,30.][:nth]; ste=np.r_[2e-6,2e-5,2e-5,2e-5,2e-3,2e-3,2e-5,2e-7,.05,.05][:nth]
    for i,n in enumerate(NL):
        if n in fixg: ps[i]=1e-9
    ref=[None]
    def build(t):
        """rows of the linear problem at the non-linear parameters t: (tags, y-base, list of {name:value}), priors of the linear parameters"""
        P=t[:7]; T0=t[7]; A_=[];rhs=[];tag=[];pri={}
        base=MOD(kind,P,geos,lam,ow,k5)
        for j in ('s','t','pl','c'): pri['d_'+j]=(0.,1e-12 if j in fix else dmin)
        for j in odd or (): pri['d_'+j]=(0.,dodd[j] if isinstance(dodd,dict) else dodd)      # deviations of the partner levels from x_p, 4x_p, 1/(4x_p):  zero (dodd=1e-12) or free
        pri['f']=(0.,1.); pri['go']=(0.,7.5*max(1,2.**wo)*mz('go')); pri['c3']=(0.,2.**(9*xr)*mz('c3'))
        for i,(g,l,dd,O,n0) in enumerate(geos):
            v,b_,Jc=base[i]; x=th.xp_of(kind,v[0]); gm=v[2]; sgn=1 if g=='row' else -1; ll=math.log(l/LREF)
            def nu(a,k):
                for nm,vl,mean,wd in nuis(kind,g,k,l,v,gm,xr,o): n=f'A_{"" if nm in SHARED else g+"_"}{k}_{nm}'; pri[n]=(mean,wd); a[n]=vl
            if g=='odd':
                K=n0**2/np.pi
                for kb in odd:
                    if 'd'+kb not in dd or (kb=='tb' and mixsec): continue
                    k=kb[:-1]; m=th.MAP[kind][k]; y_=(dd[kb]+dd['d'+kb]*(T0-dd['T']))/n0; a={('d_'+k if k in common else 'd_'+kb):1.,'d_c':-1/12,'f':-K}; dj,Jj=Jc[kb]; phi=lambda w_: Jj*(l*math.exp(dj))**-w_
                    if (k=='pl' if kind=='e' else k=='t'):
                        kv=KV(2+wo) if ow['bx'] else (0.,0.); ct=1-(v[4]*kv[0]+v[5]*kv[1])
                        for q_,(f_,w_) in enumerate(dual(kind,ll+dj,xr,x,P0[1],v[1],P0[2],gm,l0)): pri[f'dv_diag{q_}']=(0.,w_*dvs*mz('dv')); a[f'dv_diag{q_}']=-Jj*f_/R2*ct
                    if k in ('p','t') and .1<x<.45: a['c3']=-float(OT[('diag',k)](x))*gm*phi(9*xr)
                    if k=='p': pri['e2']=(0.,100*s*mz('eps')); pri['e4']=(0.,100*s*mz('eps')); a['e2']=-phi(2+4*xr); a['e4']=phi(2+4*xr)
                    if m=='t' and wr<th.WG:
                        for n,c1 in (('v0',-1.),('v4',1.)): pri[n]=(0.,s*l0**(4+wr)*mz('vd')); a[n]=c1*phi(4+wr)
                    if w6s:
                        for n,c1,z in zip(('w33','w51a','w51b'),(1.,-1.,-1.),W6(k,x)): pri[n]=(0.,w6s); a[n]=c1*z*phi(4.)
                    for nm,vl,mean,wd in nuis(kind,'diag',k,l,v,gm,xr,o):
                        r_,e_=rel(kind,k,nm); e_=max(e_,min(1.,epso)) if (epso and not nm.isdigit()) else e_; nd=f'A_{"" if nm in SHARED else "diag_"}{k}_{nm}'
                        if e_<1: pri[nd]=(mean,wd); a[nd]=r_*vl
                        if e_>0: n=f'A_odd_{k}_{nm}'; pri[n]=(mean if e_==1 else 0.,wd*e_); a[n]=vl
                    for nm,vl,mean,wd in nuis(kind,'diag','c',l,v,gm,xr,o): n=f'A_{"" if nm in SHARED else "diag_"}c_{nm}'; pri[n]=(mean,wd); a[n]=-vl/12      # e_j=x_j-c/12: uncomputed terms of the ground state
                    ij=(inject[kb](l) if kb in inject else inject[k](l) if (k in inject and k in common) else 0.)-(inject['c'](l)/12 if 'c' in inject else 0.) if inject else 0.
                    A_.append(a); rhs.append(-K*(y_-ref[0])-b_[kb]+ij); tag.append((g,n0,kb))
                continue
            if ref[0] is None: ref[0]=fval(D,xi,dd,g,T0)[0]      # constant reference value of f (a shift of the parameter 'f'; also used without the ground-state data, withc=False: the partner levels then enter through their differences and their trend with N)
            for k in levels_:
                y_=val(dd,O[k],T0)[0]+(inject[k](l) if inject and k in inject else 0.); a={}; bk=b_[k]
                if k!='p': a['d_'+k]=1.
                dj,Jj=Jc[k]; phi=lambda w_: Jj*(l*math.exp(dj))**-w_; m=th.MAP[kind][k]
                c_=R2*4**(-(2+wo)) if k=='s' else (1/R2 if (k=='pl' if kind=='e' else k=='t') else 0.)      # first order of the dual operator V~: (0,2) for kind 'e', (4,0) for kind 'm'
                if c_ and k=='s': kv=KV(2+wo) if ow['bx'] else (0.,0.); a['go']=c_*phi(wo)*(1-.5*sgn*(v[4]*kv[0]+v[5]*kv[1]))
                elif c_:
                    kv=KV(2+wo) if ow['bx'] else (0.,0.); ct=1+sgn*(v[4]*kv[0]+v[5]*kv[1])
                    for q_,(f_,w_) in enumerate(dual(kind,ll+dj,xr,x,P0[1],v[1],P0[2],gm,l0)): pri[f'dv_{g}{q_}']=(0.,w_*dvs*mz('dv')); a[f'dv_{g}{q_}']=Jj*f_/R2*ct
                if k in ('p','t') and .1<x<.45: a['c3']=float(OT[(g,k)](x))*gm*phi(9*xr)                      # O x (3,0)-descendant
                if k in ('p','s'):      # descendants of the energy operator (scalar: ratio sigma/p from the residues of S12; spin 4: independent)
                    pri['e2']=(0.,100*s*mz('eps')); a['e2']=(1. if k=='p' else .0935)*phi(2+4*xr); n='e4'+('s' if k=='s' else ''); pri[n]=(0.,100*s*(.3 if k=='s' else 1.)*mz('eps')); a[n]=sgn*phi(2+4*xr)
                if (m=='t' or k=='s') and wr<th.WG:       # descendants of V
                    cv=1. if m=='t' else R2*4**-(2+wr)
                    for n,c1 in (('v0',1.),('v4',sgn)): n=n+('s' if k=='s' else ''); pri[n]=(0.,s*l0**(4+wr)*mz('vd')); a[n]=c1*cv*phi(4+wr)
                if yRs and kind=='e' and k in ('p','t','pl'):      # gam^2 g^2 term of the flow of x_p, enhanced by 1/(2w+2x_p): coherent shift of all levels (YR)
                    pri['yR']=(yRm,yRs); a['yR']=th.Xl('e',k,v[0],1)*YR(v[0],gm*v[1])
                if w6s and k in ('p','t','pl'):      # dimension-6 operators of the vacuum family: three couplings for all levels and both geometries
                    for n,c1,z in zip(('w33','w51a','w51b'),(1.,sgn,sgn),W6(k,x)): pri[n]=(0.,w6s); a[n]=c1*z*phi(4.)
                if k=='s': pri['o22']=(0.,R2*4**-(4*xr+1/xr)*l0**w22*mz('o22')); a['o22']=sgn*phi(w22)
                if k=='t' and mixing and (g=='diag' or (xi,n0) in GAPR):      # repulsion of the energy level and the marginal-operator level by the (2,2) operator (spin 4): d(gap-d)=M^2, M^2=l^(-2 w22)(A+B ln(l/20))
                    gp=gap(g,xi,n0,dd,T0); M2=(t[8]+t[9]*ll)*l**(-2*w22)/gp; f_=.24*math.tanh(M2/gp/.24); bk-=gp*(.5-math.sqrt(.25-f_))      # tanh: keeps M^2<gap^2/4
                if k=='t' and two:      # energy level from the two-level analysis; its error: one amplitude of width ef for every error mode (common to both geometries)
                    y_+=shift(g,xi,n0,mixv)[0]
                    for j_,es in enumerate(modes(g,xi,n0)): pri[f'mix{j_}']=(0.,ef*mz('mix')); a[f'mix{j_}']=es
                nu(a,k); A_.append(a); rhs.append(y_-bk); tag.append((g,n0,k))
            if withc and not (ghost is not None and n0>60 and ghost(g,n0)):      # (c is not predicted for very large ghost sizes: the row would have weight N^2)
                y_=fval(D,xi,dd,g,T0)[0]; K=(12*n0**2/np.pi) if g=='diag' else (6*n0**2/np.pi)
                a={'d_c':1.,'f':K}; nu(a,'c'); A_.append(a); rhs.append(K*(y_-ref[0])-b_['c']+(inject['c'](l) if inject and 'c' in inject else 0.)); tag.append((g,n0,'c'))
            if g=='row' and 's' in levels_:
                y_=val(dd,O['sp'],T0)[0]+(inject['sp'](l) if inject and 'sp' in inject else 0.); a={}; cg=v[1]
                if .1<x<.45: a['c3']=2*float(_u3(x))*l**(-9*xr)
                for nm,vl,sc in (('g3',gm**3,(.001 if (kind=='e' and 'S' in ow['use'] and 'E3' in ow['use'] and 'G3' in SIG) else .025)*kG),('g5',gm**5,.025*kG),*((('g31',gm**3*cg,(.01 if ('E4' in ow['use'] and 'G31' in SIG) else .05)*kG),) if (kind=='e' and 'S' in ow['use']) else ()),('mgg',gm*cg*cg,.05*kG),('12gg',v[6]*cg*cg,C12*3),('ir',l**(-2-xr)*(1 if P[2]>=0 else -1),.075*s),('ir4',l**(-4-xr),.025*s*l0**4),('12i',l**-(d12+2),3*s*C12*l0**d12)): n='E_'+nm; pri[n]=(0.,max(sc*mz(nm),1e-12)); a[n]=vl
                nu_={}; A_.append(a); rhs.append(y_-b_['sp']-(POLE31(P,l,gm,cg) if (kind=='e' and 'S' in ow['use'] and 'E4' in ow['use']) else 0.)); tag.append((g,n0,'sp'))
        return tag,np.array(rhs),A_,pri
    names=None
    def proj(t):
        """eliminate the linear parameters: full residual vector (data, priors), best linear parameters, scaled design matrix"""
        nonlocal names
        tag,yy,A_,pri=build(t)
        if HOOK[0]: HOOK[0](pri)      # tests: changes of the priors of single amplitudes
        if names is None: names=sorted(pri)
        ix={n:i for i,n in enumerate(names)}; A=np.zeros((len(A_),len(names)))
        for i,a in enumerate(A_):
            for n,c in a.items():
                if n in ix: A[i,ix[n]]=c
        m=np.array([pri[n][0] if n in pri else 0. for n in names]); sg=np.array([pri[n][1] if n in pri else 1e-12 for n in names]); sv_=sd if ghost is None else np.array([sd*(1e6 if ghost(q_[0],q_[1]) else 1.) for q_ in tag]); Q=np.vstack([(A.T/sv_).T*sg,np.eye(len(names))]); q=np.r_[(yy-A@m)/sv_,np.zeros(len(names))]; U,sv,Vt=np.linalg.svd(Q,full_matrices=False); z=Vt.T@((U.T@q)/sv)
        return np.r_[q-Q@z,(t-pm)/ps],m+sg*z,(tag,yy,A,sg,sv,Vt,m)
    t=th0.copy(); r,c,X=proj(t); obj=float(r@r); mu=1e-3; ok=False
    for it in range(nit):
        J=[];dC=[]
        for i in range(nth): t2=t.copy(); t2[i]+=ste[i]; r2,c2,_=proj(t2); J.append((r2-r)/ste[i]); dC.append((c2-c)/ste[i])
        J=np.array(J).T; dC=np.array(dC).T; H=J.T@J; g_=J.T@r; dg=np.sqrt(np.diag(H)); Hs=H/np.outer(dg,dg)
        dec=float(g_@np.linalg.solve(H,g_)) if np.linalg.cond(Hs)<1e14 else 9.
        if verb: print(it,round(obj,3),'pred. decrease %.2e'%dec,'mu %.0e'%mu,[round(float(a),5) for a in t])
        if dec<max(2e-3,1e-6*obj): ok=True; break
        for _ in range(12):
            d=-np.linalg.solve(Hs+mu*np.eye(nth),g_/dg)/dg; d*=min(1.,min(l_/abs(a) for l_,a in zip((.01,.05,.2,.08,8.,4.,.08,2e-3,*(2*[60. if sd>1e-8 else 1000.])),d) if a)); r2,c2,X2=proj(t+d); o2=float(r2@r2)
            if o2<obj: t,r,c,X,obj=t+d,r2,c2,X2,o2; mu=max(mu/10,1e-9); break
            mu=max(mu*6,1e-6)
        else: ok=dec<max(.05,1e-4*obj); break      # no further decrease within rounding: converged if the predicted decrease is negligible (.05, or 1e-4 of chi2 for the fits with sd=1e-9, i.e. shifts below .1 scatter errors)
    tag,yy,A,sg,sv,Vt,m=X; Ct=np.linalg.inv(Hs)/np.outer(dg,dg); Cl=((Vt.T/sv**2)@Vt)*np.outer(sg,sg); C=Cl+dC@Ct@dC.T; ev=-.5*obj-float(np.log(sv).sum())-.5*float(np.linalg.slogdet(Hs)[1]+2*np.log(dg*ps).sum()); chi=obj
    ix={n:i for i,n in enumerate(names)}; e=lambda n:float(np.sqrt(max(C[ix[n],ix[n]],0.))); et=np.sqrt(np.diag(Ct)); P=[float(a) for a in t[:7]]; 
    X8=lambda P_:th.xp_of(kind,float(flow(kind,[P_[0],P_[1],P_[2],0.,0.,0.,0.],[80.],k5,.05)[0][0])); xi_=X8(P); v80=flow(kind,[P[0],P[1],P[2],0.,0.,0.,0.],[80.],k5,.05)[0]; j=np.zeros(nth)      # (gam enters through g exp(HS gam^2))
    for i_ in range(3): j[i_]=(X8([P[n_]+(1e-5 if n_==i_ else 0.) for n_ in range(3)])-xi_)/1e-5
    dv={k:(float(c[ix['d_'+k]]),0. if k in fix else e('d_'+k)) for k in ('s','t','pl','c')}
    # x_t/4x_p and 4x_p x_plaq: error including the correlation with x_p (the prediction depends on x_p only through the parameters, so the error of d_j is the relevant one)
    q=dict(xi=xi,kind=kind,Tc=float(t[7]),dTc=float(et[7]),P=P,err=[float(a) for a in et[:7]],xp=(xi_,float(np.sqrt(max(j@Ct@j,0.)))),chi=chi,n=len(yy),ev=ev,it=it,conv=ok,obj=obj,d=dv,b={n:(float(c[ix[n]]),e(n)) for n in ('go','c3','w33','w51a','w51b','yR') if n in ix},mix=[(float(t[i]),float(et[i])) for i in range(8,nth)],ns=[(q_[0],q_[4]) for q_ in geos],nlin=int((sg>1e-10).sum()))
    for k,f0,f1 in (('t',4*xi_,4.),('pl',1/(4*xi_),-1/(4*xi_*xi_))): i=ix['d_'+k]; var=C[i,i]+f1*f1*(j@Ct@j)+2*f1*(dC[i]@Ct@j); q['x_'+k]=(f0+dv[k][0],float(np.sqrt(max(var,0.))))      # asymptotic dimension itself
    q['run']=bool(not .1<xi_<.55 or (kind=='e' and 16*v80[0]-2<R2*v80[1]-v80[1]**2/2)); xq=th.xp_of(kind,P[0]) if q['run'] else xi_      # run: after 80 e-folds the flow has left the perturbative region (xi_ is then a bound of CLIP) or lies beyond the separatrix w=sqrt2 g-g^2/2: x_p(infinity) does not exist; the running x_p at l=20 is used in the ratios
    q['rt']=(1+dv['t'][0]/(4*xq),dv['t'][1]/(4*xq)); q['rp']=(1+dv['pl'][0]*4*xq,dv['pl'][1]*4*xq); q['w2']=(16*th.y_of(kind,xi_)-2); q['x20']=th.xp_of(kind,P[0])
    for k,kb,f0 in (('p','pb',xq),('t','tb',4*xq),('pl','plb',1/(4*xq))):      # deviations of the partner levels: value of the partner / AT value;  mean and half difference of the pair
        if odd and 'd_'+kb in ix and kb in odd:
            i,j=ix['d_'+kb],ix.get('d_'+k); vb=float(c[i]); q['r_'+kb]=(1+vb/f0,e('d_'+kb)/f0)
            va,cij,cii=(float(c[j]),C[i,j],C[j,j]) if j is not None else (0.,0.,0.); q['m_'+k]=(1+(va+vb)/2/f0,float(np.sqrt(max(cii+C[i,i]+2*cij,0.)))/2/f0); q['h_'+k]=((va-vb)/2/f0,float(np.sqrt(max(cii+C[i,i]-2*cij,0.)))/2/f0)
    if odd and all('d_'+k in ix and k in odd for k in ('pb','tb')) and 't' in levels_ and not mixsec:      # ratio of the pair means (x_t+x~_t)/(4(x_p+x~_p)): 1+((d_t+d_tb)/2-2 d_pb)/4x_p;  equal dimensions of a level and its partner are not needed
        it,itb=ix['d_t'],ix['d_t'] if 't' in common else ix['d_tb']; j=np.zeros(len(names)); j[it]+=.5; j[itb]+=.5; j[ix['d_pb']]-=2.; q['rm']=(1+float(j@c)/(4*xq),float(np.sqrt(max(j@C@j,0.)))/(4*xq))
    if ghost is not None:      # predicted values of the ghost rows: data minus residual (independent of the data entered for them); error from the posterior of all parameters
        rs=yy-A@c; q['ghost']=[(tag[i],float(rs[i]),float(np.sqrt(A[i]@Cl@A[i]+1e12*sd*sd*(J[i]@Ct@J[i])))) for i in range(len(yy)) if ghost(tag[i][0],tag[i][1])]; q['n']=len(yy)-len(q['ghost'])
    if full: q['p']={**{n:(float(c[ix[n]]),e(n),float(m[ix[n]]),float(sg[ix[n]])) for n in names},**{n:(float(t[i]),float(et[i]),float(pm[i]),float(ps[i])) for i,n in enumerate((*NL,'Tc','mix','mixl')[:nth])}}; q['res']=list(zip(tag,(yy-A@c).tolist())); q['Ct']=Ct; q['t']=t
    return q
def from_result(r): return (r['kind'],th.xp_of(r['kind'],r['P'][0]),r['P'][1],r['Tc'],*r['P'][2:])
def fit(D,R,xi,start=None,rep=30,**kw):
    """fit1, repeated with its own result as starting point until it reproduces itself (at most rep times): exponents and shapes of small terms (dual()), the prior widths of the omitted terms (nuis(): products of the couplings) and, for fugacities that are not in the table START, the length l0 (from b_T) are evaluated at the starting values; the result must not depend on them.
    q['settled']: changes of x_p, g, gam at l=20 below 5e-5, 3e-4, 3e-4, of b_T below 1 %, and chi2 of the last two repetitions equal within .3 or 1 % (after the first fit only the couplings can be compared);  otherwise the fit counts as not converged;  q['rep']: number of fits"""
    S=dict(start or START); c=None
    for i in range(rep):
        q=fit1(D,R,xi,start=S,**kw); s=S[xi]; n=from_result(q); q['rep']=i+1
        q['settled']=bool(q['conv'] and abs(n[4]-s[4])<3e-4 and abs(n[1]-s[1])<5e-5 and abs(n[2]-s[2])<3e-4 and abs(n[6]-s[6])<.01*abs(s[6])+.02 and (c is None or abs(q['chi']-c)<max(.3,.01*c)))
        if q['settled'] or (not q['conv'] and i>2): break
        S[xi]=n; c=q['chi']
    q['conv']=q['conv'] and q['settled']; return q
def show(r,ex=''):
    f=lambda t,n=5:f"{t[0]:+.{n}f}({t[1]*10**n:.0f})"; P=r['P']; E=r['err']
    print(f"xi={r['xi']:<4} Tc={r['Tc']:.6f}({r['dTc']*1e6:.0f}) xp={r['xp'][0]:.5f}({r['xp'][1]*1e5:.0f}) g={P[1]:+.4f}({E[1]*1e4:.0f}) gam={P[2]:+.4f}({E[2]*1e4:.0f}) | ds={f(r['d']['s'])} dt={f(r['d']['t'])} dpl={f(r['d']['pl'])} dc={f(r['d']['c'])} | rt={r['rt'][0]:.4f}({r['rt'][1]*1e4:.0f}) | u={P[3]:+.4f}({E[3]*1e4:.0f}) bT={P[4]:.2f}({E[4]*100:.0f}) bW={P[5]:.2f}({E[5]*100:.0f}) g12={P[6]:+.4f}({E[6]*1e4:.0f}) go={r['b']['go'][0]:.1f} c3={r['b']['c3'][0]:.1f}{' mix=%.0f(%.0f),%.0f(%.0f)'%(*r['mix'][0],*r['mix'][1]) if r['mix'] else ''} chi2={r['chi']:.1f}/{r['n']} lnE={r['ev']:.1f} it{r.get('rep',1)}.{r['it']}{'' if r['conv'] else ' NOCONV'} {ex}",flush=True)
if __name__=='__main__':
    D=load_diag(); R=load_row(); kw=eval(sys.argv[2]) if len(sys.argv)>2 else {}
    for x in sys.argv[1].split(','): show(fit(D,R,float(x),**kw))
