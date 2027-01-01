"""Finite-size scaling theory along the Ashkin-Teller (orbifold) line: levels x_j(l) as functions of running couplings.  All coefficients come from conformal perturbation theory
 (second order: cpt_table.json, cptv_{e,m}.json; third and fourth order: hpt/kjs.py).
 kind 'e' (Potts side): V=(4,0), resonance variable y=x_p;  kind 'm' (KT side): V=(0,2), y=1/(16 x_p).  In both cases w=16y-2 and
   dy/dL=-g^2/8+g^4/8,  dg/dL=-w g-(3/2)g^3,  dln(gamma)/dL=-x_p,  du/dL=-2u-(9/2)g^2+R4 g^4   (L=ln l; u: T Tbar coupling, treated exactly; higher orders: at7.beta)
   x_j=X_j(x_p)+C_j g+D_j g^2+F_j g^3+H_j g^4 - gam^2 (S_j-S_0) + E3_j gam^2 g + E4_j gam^4 + R_j gam^2 g^2
 gam = coupling of the spin-2 descendant of the polarization (dimension 2+x_p)."""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import json,math,numpy as np
from bisect import bisect_right
from scipy.interpolate import CubicSpline as _CS
class CubicSpline:
    """scipy cubic spline with a fast scalar evaluation"""
    def __init__(self,x,y): self.cs=_CS(x,y); self.x=[float(a) for a in self.cs.x]; self.c=[tuple(float(a) for a in r) for r in self.cs.c.T]; self.n=len(self.x)-2
    def __call__(self,x):
        if not isinstance(x,float) and np.ndim(x): return self.cs(x)
        i=min(max(bisect_right(self.x,x)-1,0),self.n); d=x-self.x[i]; a,b,c,e=self.c[i]; return ((a*d+b)*d+c)*d+e
DATA=os.environ.get('ATDATA',os.path.dirname(os.path.abspath(__file__))+'/../data')
R2=2**.5; LV=('s','p','t','pl'); KAP=-1.5; C2=0.125
def J_(f): return json.load(open(os.path.join(DATA,f)))
# ---------- exponents as functions of y
def xp_of(kind,y): return y if kind=='e' else 1/(16*y)
def y_of(kind,x): return x if kind=='e' else 1/(16*x)
_X={'e':{'s':(lambda y:.125,lambda y:0.,lambda y:0.),'p':(lambda y:y,lambda y:1.,lambda y:0.),'t':(lambda y:4*y,lambda y:4.,lambda y:0.),'pl':(lambda y:1/(4*y),lambda y:-1/(4*y*y),lambda y:1/(2*y**3)),'h':(lambda y:1/(16*y),lambda y:-1/(16*y*y),lambda y:1/(8*y**3)),'0':(lambda y:0.,)*3}}
MAP={'e':{'s':'s','p':'p','t':'t','pl':'pl'},'m':{'s':'s','p':'h','t':'pl','pl':'t'}}      # level -> its name in the V=(4,0) tables
def Xl(kind,j,y,d=0): return _X['e'][MAP[kind].get(j,j)][d](y)
def weight(kind,j,y):       # chiral weight h of the level (spinless)
    return .0625 if j=='s' else Xl(kind,j,y)/2
# ---------- V=(4,0): orders g^2,g^3,g^4 with the T Tbar coupling u treated exactly.  du/dL=-2u-(9/2)g^2+R4 g^4;  the energies e_j=(h+hb-c/12)_j obey
#            e_j(l)=E_j(1+u E_j/4),  l=l_e(1+u E_j/4),  with E_j (levels of the theory without T Tbar) and u taken at the length l_e.  For constant u l^2 this is the
#            Burgers equation, exact for every T Tbar deformed theory; the form for running u is confirmed by the cancellation of the poles at w=1 (hpt/extract4u.py)
RP=-4.5; R4=8.00997998; QU=1/(2*R2)      # R4=63/2-2/g_a^4 at w=1/2, exact (ttbar7.py); the poles of the fourth order at w=1/2 in the tables give 8.0100(1) from each of five levels (hpt/r4fit.py).  Until version 9 it was rounded to 8
def _hh(h): return h*h-h/12
_te=J_('cptv_e.json'); _D={}; _vv=J_('hpt/kjs/VV.json')
_HW={'s':lambda y:.0625,'p':lambda y:y/2,'t':lambda y:2*y,'pl':lambda y:1/(8*y),'h':lambda y:1/(32*y)}
for nm in ('s','p','t','pl','h','0'):      # regular part of the g^2 coefficient (marginal pole X'/(16w) and T Tbar pole at w=1 removed), pole at w=2 factored out; nm!='0': relative to the ground state
    wd=np.array([a['D']-2 for a in _te]) if nm=='s' else np.array([a['w'] for a in _vv]); yd=(2+wd)/16; val_=np.array([-a['s'] for a in _te]) if nm=='s' else np.array([a[nm]-(a['0'] if nm!='0' else 0) for a in _vv])
    X1=np.array([_X['e'].get(nm,_X['e']['s'])[1](y) for y in yd]); hv=1/576 if nm=='0' else np.array([_hh(_HW[nm](y)) for y in yd])
    _D[nm]=CubicSpline(wd,(val_-(X1/(16*wd) if nm!='0' else 0)-hv*2.25/(wd-1))*(wd-2))
WG=1.8                     # for w>1.8 the g^2 (and higher) terms decay like l^-4 and have a pole at w=2 (descendant operators of dimension 6): they are left to the free l^-4 amplitudes
def Dv(nm,w): return float(_D[nm](max(w,-.06)))/(w-2) if w<WG else 0.
_vf=os.path.join(DATA,'hpt/kjs/v4.json'); _v=json.load(open(_vf)) if os.path.exists(_vf) else None; WMAX=1.3      # end of the table (pole of H at w=3/2: four V -> operators of dimension 8); constant beyond, no fitted xi crosses this value
if _v: _vw=np.array(_v['w']); _Hs={j:CubicSpline(_vw,_v['H'][j]) for j in _v['H']}; _Fs=CubicSpline(_vw,_v['F'])
_sf=os.path.join(DATA,'hpt/kjs/v4s.json'); _vs=json.load(open(_sf)) if os.path.exists(_sf) else None      # g^3, g^4 of sigma (twisted sector, hpt/v4s.py, extract4s.py)
if _vs: _sw=np.array(_vs['w']); _FS=CubicSpline(_sw,_vs['F']); _HS=CubicSpline(_sw[_sw>.1],np.array(_vs['H'])[_sw>.1])      # (H: at small w the differences of large terms are inaccurate; there g^4 is negligible)
def Hv(nm,w):
    if nm=='s' and _vs: return 0. if w>WG else float(_HS(min(max(w,.12),_sw[-1])))
    return 0. if w>WG else float(_Hs[nm](min(max(w,_vw[0]),WMAX))) if (_v and nm in _Hs) else 0.
def Fv(nm,w):
    if nm=='s' and _vs: return 0. if w>WG else float(_FS(min(max(w,_sw[0]),_sw[-1])))
    return 0. if w>WG else float(_Fs(min(max(w,_vw[0]),WMAX))) if (_v and nm=='t') else 0.
# ---------- O (spin-2 descendant of the polarization), orders gam^2, gam^2 g, gam^4, gam^2 g^2
_c=J_('cpt_table.json')      # contains S_j-S_0 for the levels and S_0 under '0'
_cx=np.array([r['x'] for r in _c]); _S={(g,k):CubicSpline(_cx,[r[g][k] for r in _c]) for g in ('row','diag') for k in ('0','s','p','t','pl')}; _U=CubicSpline(_cx,[r['u'] for r in _c])
XLO,XHI=float(_cx[0]),float(_cx[-1])
def Sj(g,k,x): return float(_S[(g,k)](min(max(x,XLO-.004),XHI)))
def uspl(x): return float(_U(min(max(x,XLO-.004),XHI)))
_o3=J_('hpt/kjs/OOV2.json')      # (OOV.json, used before 2026-12-31 14:50, had a wrong E3 of level t in the row geometry: charge assignments not summed; hpt/kjs.py)
_x3=np.array([r['x'] for r in _o3]); _E3={(g,l):CubicSpline(_x3,[r[l][g]*(r['x']-.25) for r in _o3]) for g in ('row','diag') for l in 'pt'}
def E3(g,k,x): return float(_E3[(g,k)](min(max(x,.1125),.26)))/(x-.25) if (k in ('p','t') and x<.245) else 0.
_E4={}; RES6=-2.1050e-5; RHO4=12*R2*RES6      # pole of the gam^4 coefficient of level t at x_p=1/6 (same residue in both geometries: gam^4 -> V=(4,0)): removed from the table, source RHO4 gam^4 of dg/dL (at3.py)
def _load44():
    f=os.path.join(DATA,'hpt/kjs/OOOO2.jsonl')      # (OOOO.jsonl: grid too coarse, absolute errors .001-.002)
    if not os.path.exists(f): return
    T={}
    for l in open(f):
        r=json.loads(l)
        if max(r['poles'][g][-1] for g in ('row','diag'))<1e-4: T.setdefault(r['lev'],{})[r['x']]=r['E']      # integrals whose 1/r pole does not cancel are not used
    for k,v in T.items():
        xs=sorted(v)
        if len(xs)>=4:
            for g in ('row','diag'): _E4[(g,k)]=(CubicSpline(xs,[v[x][g]-(RES6/(x-1/6) if k=='t' else 0.) for x in xs]),xs[0],xs[-1])
_load44()
def _e4(g,k,x): s,a,b=_E4[(g,k)]; return float(s(min(max(x,a),b)))
def E4(g,k,x):
    """gam^4 coefficient relative to the ground state (k='0': ground state itself); 0 if not tabulated"""
    if (g,'0') not in _E4 or (k!='0' and (g,k) not in _E4): return 0.
    return _e4(g,k,x)-(_e4(g,'0',x) if k!='0' else 0.)
# ---------- flow
def flow(kind,y0,g0,lams,u0=0.,k5=0.,dl=0.025):
    """y, g, ln(gam/gam(lref)), u at L-L_ref=lams, starting from y0,g0,u0 at lref"""
    f=lambda v:np.array([-v[1]**2/8+C2*v[1]**4,-(16*v[0]-2)*v[1]+KAP*v[1]**3+k5*v[1]**5,-(v[0] if kind=='e' else 1/(16*v[0])),-2*v[3]+RP*v[1]**2+R4*v[1]**4]); o=np.zeros((len(lams),4)); lams=np.asarray(lams,float)
    for sg in (1,-1):
        ix=[i for i in np.argsort(sg*lams) if sg*lams[i]>=0]; v=np.array([y0,g0,0.,u0]); L=0.
        for i in ix:
            d=sg*lams[i]-L; n=max(1,int(d/dl)+1) if d>1e-12 else 0
            for _ in range(n):
                h=sg*d/n; k1=f(v);k2=f(v+h/2*k1);k3=f(v+h/2*k2);k4=f(v+h*k3); v=v+h/6*(k1+2*k2+2*k3+k4); v=np.clip(v,[.02,-3,-50,-5],[.6,3,50,5])
            L=sg*lams[i]; o[i]=v
    return o
def yinf(kind,y0,g0,big=80.,k5=0.):
    """y(l->infinity) (finite limit on the critical line)"""
    return flow(kind,y0,g0,[big],0.,k5,.05)[0][0]
EXPO=True                  # gam^2 corrections of the energy matrix element (+-g/sqrt2) are exponentiated: g/sqrt2*exp(sqrt2 E3 gam^2) = g/sqrt2+E3 gam^2 g+...
def _shift(kind,v,d,k5=0.):
    """couplings v=(y,g,ln gam,u) at length l*exp(d) (one RK4 step)"""
    b=lambda v:np.array([-v[1]**2/8+C2*v[1]**4,-(16*v[0]-2)*v[1]+KAP*v[1]**3+k5*v[1]**5,-(v[0] if kind=='e' else 1/(16*v[0])),-2*v[3]+RP*v[1]**2+R4*v[1]**4]); k1=b(v);k2=b(v+d/2*k1);k3=b(v+d/2*k2);k4=b(v+d*k3); return v+d/6*(k1+2*k2+2*k3+k4)
def raw(kind,j,y,g,gam,geo,order=4,use=('E3','E4')):
    """energy e_j=x_j-c/12 of level j (j='0': ground state) without T Tbar and without the other irrelevant operators"""
    w=16*y-2; x=xp_of(kind,y); G=gam*gam; m=MAP[kind].get(j,j)
    e0=-1/12+Dv('0',w)*g*g+(Hv('0',w)*g**4 if order>=4 else 0)+(-G*Sj(geo,'0',x)+(E4(geo,'0',x)*G*G if 'E4' in use else 0) if gam else 0)
    if j=='0': return e0
    C=R2*4**(-(2+w)) if j=='s' else (1/R2 if m=='t' else 0.); v=Xl(kind,j,y)+C*g+Dv(m,w)*g*g+(Fv(m,w)*g**3 if order>=3 else 0)+(Hv(m,w)*g**4 if order>=4 else 0)
    if gam:
        v-=G*Sj(geo,j,x)
        if 'E3' in use and kind=='e': e=E3(geo,j,x); v+=(g/R2*math.expm1(R2*e*G) if (EXPO and j=='t') else e*G*g)
        if 'E4' in use: v+=E4(geo,j,x)*G*G
    return e0+v
def ttbar(E,u,kind,y,g,gam,nit=40,jac=False):
    """T Tbar dressing with a running coupling u: l=l_e(1+u E/4), e(l)=E(1+u E/4), all couplings and E taken at the length l_e (secant iteration for d=ln(l_e/l)).
    jac: also return d and J, the response of e(l) to a small addition phi(l_e) to E:  de=J phi(l_e)  (used for the operators treated at first order)"""
    v0=np.array([y,g,0.,u])
    def EE(d): v=_shift(kind,v0,d) if d else v0; return E(v[0],v[1],gam*np.exp(v[2]) if gam else 0.),v[3]
    def ev(d): e,u_=EE(d); f=1+u_*e/4; f=f if isinstance(f,complex) else min(max(f,.2),5.); return e*f,-np.log(f)-d
    d1=0.; r1,q1=ev(d1)
    if abs(q1)>1e-13:
        d0,r0,q0=d1,r1,q1; d1=q0; r1,q1=ev(d1)
        for _ in range(nit):
            if abs(q1)<1e-12 or q1==q0: break
            d2=d1-q1*(d1-d0)/(q1-q0); d0,q0=d1,q1; d1=d2; r1,q1=ev(d1)
    if not jac: return r1
    h=1e-4; (ep,up),(em,um),(e,u_)=EE(d1+h),EE(d1-h),EE(d1); E1=(ep-em)/(2*h); u1=(up-um)/(2*h); f=1+u_*e/4; df=u_/4/(1+(u1*e+u_*E1)/(4*f)); return r1,d1,f*(1-E1*df/f)+e*df
def levels(kind,y,g,gam,u,geo,order=4,use=('E3','E4'),jac=False):
    """scaling dimensions of the four levels and c_eff (key 'c') for the couplings y,g,gam,u in geometry geo; jac: additionally {level: (d,J)} for the levels and the ground state '0'"""
    E=lambda j:ttbar(lambda y_,g_,G_:raw(kind,j,y_,g_,G_,geo,order,use),u,kind,y,g,gam,jac=jac)
    if not jac: e0=E('0'); r={j:E(j)-e0 for j in LV}; r['c']=-12*e0; return r
    q={j:E(j) for j in LV+('0',)}; e0=q['0'][0]; r={j:q[j][0]-e0 for j in LV}; r['c']=-12*e0; return r,{j:q[j][1:] for j in q}
