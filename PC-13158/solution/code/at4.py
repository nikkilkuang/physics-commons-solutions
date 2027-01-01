"""Finite-size theory of the Ashkin-Teller (orbifold) line and joint fit of both geometries.  Extension of theory.py: all first-, second- and third-order terms that involve the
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
X12LO=.262               # below this x_p the second-order term of the (1,2) operator decays faster than l^-4.2 and is left to the free amplitudes
def S12(g,j,x): return 0. if x<X12LO else (1 if g=='row' else -1)*float(_S12[j,0](x))+float(_S12[j,1](x))
_xc=np.array([r['x'] for r in _c12]); _X={(g,j):CubicSpline(_xc,[(1 if g=='row' else -1)*r['X_'+j][0]+r['X_'+j][1] for r in _c12]) for g in ('row','diag') for j in ('s','pl')}
def X12(g,j,x): return float(_X[g,j](min(max(x,_xc[0]),_xc[-1])))
_XV={k:CubicSpline(*zip(*[(r['x'],r[f'XV{k}_s']) for r in _c12 if f'XV{k}_s' in r and abs(r['x']-.25)>.01])) for k in 'em'}; _ZV={k:CubicSpline(*zip(*[(r['x'],r[f'Z{k}_s']) for r in _c12 if f'Z{k}_s' in r and abs(r['x']-.25)>.01])) for k in 'em'}
def XV(kind,x): return float(_XV[kind](min(x,.232) if kind=='e' else max(x,.268))),float(_ZV[kind](min(x,.232) if kind=='e' else max(x,.268)))
# ---- contact terms of the spin-4 currents with the first-order operators (hpt/firstb.py): relative shift 1+sgn(bT KT+bW KW)
def KV(D): a2=D; return a2*a2/12-a2/24,a2*a2/3-11*a2/12          # resonant level, operator of dimension D=a^2 (V or its dual);  sigma: -1/2 of it
def K12(x): r=[(-b*b/24+b/48,-b*b/6+11*b/24) for b in (x+1/x+2,x+1/x-2)]; return (r[0][0]+r[1][0])/2,(r[0][1]+r[1][1])/2
_fb=json.load(open(os.path.join(DATA,'hpt/firstb.json'))); _xf=np.array([r['x'] for r in _fb]); _KO=[CubicSpline(_xf,[r[k] for r in _fb]) for k in 'TW']
def KO(x): x=min(max(x,_xf[0]-.01),_xf[-1]); return float(_KO[0](x)),float(_KO[1](x))
# second-order contact term of the spin-4 currents with themselves (coefficient of the double pole in <B B>, exact):  e += (bT^2 TT+2 bT bW TW+bW^2 WW)/2
def KBB(j,h): return (129/17920,-15/256,1569/4480) if j=='s' else (((8*h-5)*h+39/40)*h-81/2240,((32*h-20)*h+3)*h,((128*h-80)*h+42/5)*h-27/70)
# ---- flow of v=(y,g,ln gam,u,bT,bW,g12); bT,bW,g12: dimensionless values at the running length
XMIX=.34; GAM0=[0.]                # gam at l=20 (v[2] is ln(gam/gam(20)));  kind 'm': V x O -> (1,2) is resonant for all x: source -(1/(2x)-1)/sqrt2 g gam of g12
def beta(kind,v,k5=0.):
    y,g,lg,u,bT,bW,h=v; x=y if kind=='e' else .0625/y; g2=g*g; h2=h*h
    return (-g2/8+g2*g2/8,-(16*y-2)*g-1.5*g*g2+k5*g*g2*g2+(th.RHO4*(GAM0[0]*math.exp(lg))**4 if kind=='e' else 0.),-x,-2*u-4.5*g2+8*g2*g2,-2*bT+RHOT*h2,-(2+1.5*g2)*bW+RHOW*h2,-(x+1/x-2)*h-((1/(2*x)-1)/R2*g*GAM0[0]*math.exp(lg) if kind=='m' else 0.))
def step(kind,v,h,k5=0.):
    k1=beta(kind,v,k5); k2=beta(kind,[a+h/2*b for a,b in zip(v,k1)],k5); k3=beta(kind,[a+h/2*b for a,b in zip(v,k2)],k5); k4=beta(kind,[a+h*b for a,b in zip(v,k3)],k5); return [a+h/6*(p+2*q+2*r+s) for a,p,q,r,s in zip(v,k1,k2,k3,k4)]
CLIP=((.02,.6),(-3,3),(-50,50),(-5,5),(-9,9),(-9,9),(-9,9))
def flow(kind,v0,lams,k5=0.,dl=.03,gam=None):
    if gam is not None: GAM0[0]=gam
    o=[None]*len(lams)
    for sg in (1,-1):
        v=[float(a) for a in v0]; L=0.
        for i in [i for i in np.argsort(sg*np.asarray(lams)) if sg*lams[i]>=0]:
            d=sg*lams[i]-L; n=max(1,int(d/dl)+1) if d>1e-12 else 0
            for _ in range(n): v=[min(max(a,p),q) for a,(p,q) in zip(step(kind,v,sg*d/n,k5),CLIP)]
            L=sg*lams[i]; o[i]=v
    return o
def E0(kind,j,v,gam,geo,o,s=0):
    """energy e_j (without T Tbar) at the couplings v;  s=+-1: the two components of sigma (row geometry)"""
    y,g,lg,_,bT,bW,g12=v; x=th.xp_of(kind,y); w=16*y-2; sg=1 if geo=='row' else -1; G=gam*math.exp(lg) if gam else 0.; G2=G*G
    e=th.raw(kind,j,y,g,G,geo,o['order'],o['use']); T,W=Bj(j,x)
    if o['bx']:
        qv=QV(kind,j,w) if w<th.WG else (0.,0.); qo=QO(geo,j,x); T+=g*g*qv[0]+G2*qo[0]; W+=g*g*qv[1]+G2*qo[1]
    if o['bx']:
        m=th.MAP[kind].get(j,j); c1=1/R2 if m=='t' else (-.5*R2*4**-(2+w) if j=='s' else 0.)
        if c1: kv=KV(2+w); T+=c1*g*kv[0]; W+=c1*g*kv[1]
        kb=KBB(j,H_[j](x)); e+=.5*(bT*bT*kb[0]+2*bT*bW*kb[1]+bW*bW*kb[2])
    e+=sg*(bT*T+bW*W)
    if o['x12']:
        e-=g12*g12*S12(geo,j,x)
        if j in ('s','pl'): e-=G*g12*X12(geo,j,x)*(o['sX'] if j=='pl' else 1.)
    if s: xv,zv=XV(kind,x) if w<th.WG else (0.,0.); ko=KO(x) if o['bx'] else (0.,0.); k2=K12(x) if o['bx'] else (0.,0.); e+=s*(2*(th.uspl(x)+bT*ko[0]+bW*ko[1])*G+2*R2*4**-(x+1/x)*g12*(1+bT*k2[0]+bW*k2[1])-2*g*G*xv-2*g*g12*zv)
    return e
def dress(kind,E,v0):
    """T Tbar dressing l=l_e(1+u E/4), e=E(1+u E/4) at l_e;  returns e, d=ln(l_e/l), J=response to a small addition to E"""
    def EE(d): v=step(kind,v0,d) if d else v0; return E(v),v[3]
    def ev(d): e,u=EE(d); f=min(max(1+u*e/4,.2),5.); return e*f,-math.log(f)-d
    d1=0.; r1,q1=ev(d1)
    if abs(q1)>1e-13:
        d0,q0=d1,q1; d1=q0; r1,q1=ev(d1)
        for _ in range(40):
            if abs(q1)<1e-12 or q1==q0: break
            d2=d1-q1*(d1-d0)/(q1-q0); d0,q0=d1,q1; d1=d2; r1,q1=ev(d1)
    h=1e-4; (ep,up),(em,um),(e,u)=EE(d1+h),EE(d1-h),EE(d1); E1=(ep-em)/(2*h); u1=(up-um)/(2*h); f=1+u*e/4; df=u/4/(1+(u1*e+u*E1)/(4*f)); return r1,d1,f*(1-E1*df/f)+e*df
SHARED=('g3','g4','g5','g6','bg3')      # amplitudes common to both geometries: scalar operators only (g^n), or one spin-4 insertion (bT g^3: opposite sign in row and diagonal geometry)
OPT=dict(order=4,use=('E3','E4'),bx=True,x12=True,sX=1.)
def model(kind,P,geos,lams,o=OPT,k5=0.):
    """list over geometries of (couplings, {level: value; 'c','sp'}, {level: (d,J)})"""
    v0=[P[0],P[1],0.,P[3],P[4]/LREF**2,P[5]/LREF**2,P[6]]; out=[]; GAM0[0]=P[2]
    for v,q in zip(flow(kind,v0,lams,k5),geos):
        g=q[0]; r={}; J={}
        for j in ('0','p','t','pl'): r[j],*J[j]=dress(kind,lambda z,j=j:E0(kind,j,z,P[2],g,o),v)
        if g=='row': a,b=[dress(kind,lambda z,s=s:E0(kind,'s',z,P[2],g,o,s),v) for s in (1,-1)]; r['s']=(a[0]+b[0])/2; r['sp']=(a[0]-b[0])/2; J['s']=[(a[1]+b[1])/2,(a[2]+b[2])/2]
        else: r['s'],*J['s']=dress(kind,lambda z:E0(kind,'s',z,P[2],g,o),v)
        e0=r.pop('0'); out.append((v,{**{k:(r[k]-e0 if k!='sp' else r[k]) for k in r},'c':-12*e0},J))
    return out
#   xi : kind, x_p(20), g(20), T0, gam(20), u(20), bT, bW, g12(20)
START={0.02:('m',0.399941,0.315198,0.654998,-0.154104,-0.347877,-10.3744,-0.29514,-0.0158628),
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
    a=lambda n,val_,w_,mean=0.: out.append((n,val_,mean*sc,max(w_*sc*(1e-9 if mini and n not in o['keep'] and f'{k}:{n}' not in o['keep'] else 1.),1e-12)))
    if k=='s': a('g3',cg**3,.03*k3,.0074); a('g4',g2*g2,.05*k3)
    a('g5',cg**5,k3 if k!='s' else .1*k3); a('g6',cg**6,2*k3 if k!='s' else .1*k3)
    if G:
        a('G2',G2*G2,.015*kG if k=='s' else .002*kG); a('G3',G2**3,max(.01,abs(th.E4(g,'0' if k=='c' else k,xr)))*kG)
        a('Gg',G2*cg,(2*Cs*kG if k=='s' else (.01*kG if kind=='e' else (kG if res else .02*kG))),2*Cs if (k=='s' and kind=='e') else 0.)
        if res: a('GGg',G2*G2*cg,.5*kG)
        a('Ggg',G2*g2,(3. if k=='pl' else 1.)*kG)
    # remaining products of third and fourth order, each with its own shape and a coefficient of order one
    cf=kG*(1. if (res or k=='pl') else (.3 if k in ('s','c') else .5))
    for n_,v_ in (('12g',g12*g12*cg),('G12g',G*g12*cg),('123',g12**3),('bG12',bT*G*g12),('b12',bT*g12*g12),('bg3',(1 if g=='row' else -1)*bT*cg**3),('bGg',bT*G2*cg),('bG4',bT*G2*G2)): a(n_,v_,cf)
    a('4',l**-4,s*l0**4*(o['s4'] if k in ('s','c') else 1.)); a('6',l**-6,s*l0**6)
    for n_,ks,pw,wd in o['extra']:                         # tests: further free amplitudes (name, levels, power or function of (l,G,g), width)
        if k in ks: a(n_,(l/LREF)**-pw if not callable(pw) else pw(l,G,cg),wd)
    return out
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
def gap(g,xi,n0,dd,T):
    """distance of the energy level to the next level of the same symmetry (marginal-operator level) at temperature T"""
    if g=='row': q=GAPR[xi,n0]; return q[1]+q[2]*(T-q[0])
    return val(dd,lambda d:d['A1'][1]-d['A1'][0],T)[0]
def setup(D,R,xi,lmin,lmax,rows,diag,drop,start,ghost=None):
    kind,x0,g0,T0,G0,u0,bT0,bW0,g120=(start or START)[xi]
    gh=lambda g,n:bool(ghost and ghost(g,n)); Ns=[N for N in sizes(D,xi) if gh('diag',N) or (lmin<=N*R2<=lmax and not (drop and drop('diag',N)))] if diag else []; Ls=[L for L in sizes(R,xi) if gh('row',L) or (lmin<=L<=lmax and not (drop and drop('row',L)))] if rows else []
    geos=[('diag',N*R2,D[(xi,N)],DIA,N) for N in Ns]+[('row',float(L),R[(xi,L)],ROW,L) for L in Ls]
    return kind,x0,np.array([th.y_of(kind,x0),g0,G0,u0,bT0,bW0,g120,T0]),geos,np.array([math.log(q[1]/LREF) for q in geos])
def fit(D,R,xi,fix=(),lmin=14.,lmax=99.,s=.3,l0=4.,k3=1.,kG=2.,sd=3e-7,nit=30,rows=True,diag=True,start=None,full=False,verb=False,drop=None,inject=None,levels_=LV,withc=True,k5=0.,mini=False,keep=(),opt=None,g12s=1.,s4=.3,mod=None,extra=(),dmin=.3,fixg=(),ghost=None,w6s=1000.):
    """Joint least-squares fit of all sizes and both geometries at one fugacity (sd: assumed error of every datum), with Gaussian priors for everything that is not computed.
    ghost(geometry,size): sizes that are predicted, not fitted (weight 1e-12); result in q['ghost'].
    Non-linear parameters theta=(NL couplings at l=20, T_c, for x_p>XMIX also the two level-mixing amplitudes); all others enter linearly and are eliminated exactly at every step (variable projection)."""
    ow=dict(OPT,**(opt or {})); o=dict(kG=kG,s=s,k3=k3,l0=l0,mini=mini,keep=keep,s4=s4,extra=extra); mz=lambda n:1e-9 if mini and n not in keep else 1.; MOD=mod or model
    kind,xr,P0,geos,lam=setup(D,R,xi,lmin,lmax,rows,diag,drop,start,ghost); wr=16*th.y_of(kind,xr)-2; wo=(1/xr-2) if kind=='e' else (16*xr-2); w22=4*xr+1/xr-2; d12=xr+1/xr-2; C12=R2*4**-(xr+1/xr); finf=None; mixing=xr>XMIX and 't' in levels_
    th0=np.r_[P0,[0.,0.]] if mixing else P0.copy(); nth=len(th0)
    pm=np.r_[P0[0],P0[1],0.,P0[3],0.,0.,0.,P0[7],[0.,0.]][:nth]; ps=np.r_[.05,.5,(.1 if (kind=='m' and xr>.3) else .7)*mz('gam'),.1,30.*mz('bT'),8.*mz('bW'),g12s*(l0/LREF)**d12*mz('g12'),.01,100.,30.][:nth]; ste=np.r_[2e-6,2e-5,2e-5,2e-5,2e-3,2e-3,2e-5,2e-7,.05,.05][:nth]
    for i,n in enumerate(NL):
        if n in fixg: ps[i]=1e-9
    ref=[None]
    def build(t):
        """rows of the linear problem at the non-linear parameters t: (tags, y-base, list of {name:value}), priors of the linear parameters"""
        P=t[:7]; T0=t[7]; A_=[];rhs=[];tag=[];pri={}
        base=MOD(kind,P,geos,lam,ow,k5)
        for j in ('s','t','pl','c'): pri['d_'+j]=(0.,1e-12 if j in fix else dmin)
        pri['f']=(0.,1.); pri['go']=(0.,7.5*max(1,2.**wo)*mz('go')); pri['c3']=(0.,2.**(9*xr)*mz('c3'))
        for i,(g,l,dd,O,n0) in enumerate(geos):
            v,b_,Jc=base[i]; x=th.xp_of(kind,v[0]); gm=P[2]*math.exp(v[2]); sgn=1 if g=='row' else -1; ll=math.log(l/LREF)
            def nu(a,k):
                for nm,vl,mean,wd in nuis(kind,g,k,l,v,gm,xr,o): n=f'A_{"" if nm in SHARED else g+"_"}{k}_{nm}'; pri[n]=(mean,wd); a[n]=vl
            for k in levels_:
                y_=val(dd,O[k],T0)[0]+(inject[k](l) if inject and k in inject else 0.); a={}; bk=b_[k]
                if k!='p': a['d_'+k]=1.
                dj,Jj=Jc[k]; phi=lambda w_: Jj*(l*math.exp(dj))**-w_; m=th.MAP[kind][k]
                c_=R2*4**(-(2+wo)) if k=='s' else (1/R2 if (k=='pl' if kind=='e' else k=='t') else 0.)      # first order of the dual operator V~: (0,2) for kind 'e', (4,0) for kind 'm'
                if c_: kv=KV(2+wo) if ow['bx'] else (0.,0.); a['go']=c_*phi(wo)*(1+sgn*(-.5 if k=='s' else 1.)*(v[4]*kv[0]+v[5]*kv[1]))
                if k in ('p','t') and .1<x<.45: a['c3']=float(OT[(g,k)](x))*gm*phi(9*xr)                      # O x (3,0)-descendant
                if k in ('p','s'):      # descendants of the energy operator (scalar: ratio sigma/p from the residues of S12; spin 4: independent)
                    pri['e2']=(0.,100*s*mz('eps')); a['e2']=(1. if k=='p' else .0935)*phi(2+4*xr); n='e4'+('s' if k=='s' else ''); pri[n]=(0.,100*s*(.3 if k=='s' else 1.)*mz('eps')); a[n]=sgn*phi(2+4*xr)
                if (m=='t' or k=='s') and wr<th.WG:       # descendants of V
                    cv=1. if m=='t' else R2*4**-(2+wr)
                    for n,c1 in (('v0',1.),('v4',sgn)): n=n+('s' if k=='s' else ''); pri[n]=(0.,s*l0**(4+wr)*mz('vd')); a[n]=c1*cv*phi(4+wr)
                if w6s and k in ('p','t','pl'):      # dimension-6 operators of the vacuum family: three couplings for all levels and both geometries
                    for n,c1,z in zip(('w33','w51a','w51b'),(1.,sgn,sgn),W6(k,x)): pri[n]=(0.,w6s); a[n]=c1*z*phi(4.)
                if k=='s': pri['o22']=(0.,R2*4**-(4*xr+1/xr)*l0**w22*mz('o22')); a['o22']=sgn*phi(w22)
                if k=='t' and mixing and (g=='diag' or (xi,n0) in GAPR):      # repulsion of the energy level and the marginal-operator level by the (2,2) operator (spin 4): d(gap-d)=M^2, M^2=l^(-2 w22)(A+B ln(l/20))
                    gp=gap(g,xi,n0,dd,T0); M2=(t[8]+t[9]*ll)*l**(-2*w22)/gp; f_=.24*math.tanh(M2/gp/.24); bk-=gp*(.5-math.sqrt(.25-f_))      # tanh: keeps M^2<gap^2/4
                nu(a,k); A_.append(a); rhs.append(y_-bk); tag.append((g,n0,k))
            if withc and not (ghost is not None and n0>60 and ghost(g,n0)):      # (c is not predicted for very large ghost sizes: the row would have weight N^2)
                y_=fval(D,xi,dd,g,T0)[0]; K=(12*n0**2/np.pi) if g=='diag' else (6*n0**2/np.pi)
                if ref[0] is None: ref[0]=y_
                a={'d_c':1.,'f':K}; nu(a,'c'); A_.append(a); rhs.append(K*(y_-ref[0])-b_['c']+(inject['c'](l) if inject and 'c' in inject else 0.)); tag.append((g,n0,'c'))
            if g=='row' and 's' in levels_:
                y_=val(dd,O['sp'],T0)[0]+(inject['sp'](l) if inject and 'sp' in inject else 0.); a={}; cg=v[1]
                if .1<x<.45: a['c3']=2*float(_u3(x))*l**(-9*xr)
                for nm,vl,sc in (('g3',gm**3,.025*kG),('g5',gm**5,.025*kG),('mgg',gm*cg*cg,.05*kG),('12gg',v[6]*cg*cg,C12*3),('ir',l**(-2-xr)*(1 if P[2]>=0 else -1),.075*s),('ir4',l**(-4-xr),.025*s*l0**4),('12i',l**-(d12+2),3*s*C12*l0**d12)): n='E_'+nm; pri[n]=(0.,max(sc*mz(nm),1e-12)); a[n]=vl
                nu_={}; A_.append(a); rhs.append(y_-b_['sp']); tag.append((g,n0,'sp'))
        return tag,np.array(rhs),A_,pri
    names=None
    def proj(t):
        """eliminate the linear parameters: full residual vector (data, priors), best linear parameters, scaled design matrix"""
        nonlocal names
        tag,yy,A_,pri=build(t)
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
            d=-np.linalg.solve(Hs+mu*np.eye(nth),g_/dg)/dg; d*=min(1.,min(l_/abs(a) for l_,a in zip((.01,.05,.2,.08,8.,4.,.08,2e-3,60.,60.),d) if a)); r2,c2,X2=proj(t+d); o2=float(r2@r2)
            if o2<obj: t,r,c,X,obj=t+d,r2,c2,X2,o2; mu=max(mu/10,1e-9); break
            mu=max(mu*6,1e-6)
        else: ok=dec<.05; break
    tag,yy,A,sg,sv,Vt,m=X; Ct=np.linalg.inv(Hs)/np.outer(dg,dg); Cl=((Vt.T/sv**2)@Vt)*np.outer(sg,sg); C=Cl+dC@Ct@dC.T; ev=-.5*obj-float(np.log(sv).sum())-.5*float(np.linalg.slogdet(Hs)[1]+2*np.log(dg*ps).sum()); chi=obj
    ix={n:i for i,n in enumerate(names)}; e=lambda n:float(np.sqrt(max(C[ix[n],ix[n]],0.))); et=np.sqrt(np.diag(Ct)); P=[float(a) for a in t[:7]]; GAM0[0]=P[2]
    X8=lambda P_:th.xp_of(kind,float(flow(kind,[P_[0],P_[1],0.,0.,0.,0.,0.],[80.],k5,.05,gam=0.)[0][0])); xi_=X8(P); j=np.zeros(nth); j[0]=(X8([P[0]+1e-5]+P[1:])-xi_)/1e-5; j[1]=(X8([P[0],P[1]+1e-5]+P[2:])-xi_)/1e-5
    dv={k:(float(c[ix['d_'+k]]),0. if k in fix else e('d_'+k)) for k in ('s','t','pl','c')}
    # x_t/4x_p and 4x_p x_plaq: error including the correlation with x_p (the prediction depends on x_p only through the parameters, so the error of d_j is the relevant one)
    q=dict(xi=xi,kind=kind,Tc=float(t[7]),dTc=float(et[7]),P=P,err=[float(a) for a in et[:7]],xp=(xi_,float(np.sqrt(max(j@Ct@j,0.)))),chi=chi,n=len(yy),ev=ev,it=it,conv=ok,obj=obj,d=dv,b={n:(float(c[ix[n]]),e(n)) for n in ('go','c3','w33','w51a','w51b') if n in ix},mix=[(float(t[i]),float(et[i])) for i in range(8,nth)],ns=[(q_[0],q_[4]) for q_ in geos],nlin=int((sg>1e-10).sum()))
    for k,f0,f1 in (('t',4*xi_,4.),('pl',1/(4*xi_),-1/(4*xi_*xi_))): i=ix['d_'+k]; var=C[i,i]+f1*f1*(j@Ct@j)+2*f1*(dC[i]@Ct@j); q['x_'+k]=(f0+dv[k][0],float(np.sqrt(max(var,0.))))      # asymptotic dimension itself
    q['rt']=(1+dv['t'][0]/(4*xi_),dv['t'][1]/(4*xi_)); q['rp']=(1+dv['pl'][0]*4*xi_,dv['pl'][1]*4*xi_); q['w2']=(16*th.y_of(kind,xi_)-2)
    if ghost is not None:      # predicted values of the ghost rows: data minus residual (independent of the data entered for them); error from the posterior of all parameters
        rs=yy-A@c; q['ghost']=[(tag[i],float(rs[i]),float(np.sqrt(A[i]@Cl@A[i]+1e12*sd*sd*(J[i]@Ct@J[i])))) for i in range(len(yy)) if ghost(tag[i][0],tag[i][1])]; q['n']=len(yy)-len(q['ghost'])
    if full: q['p']={**{n:(float(c[ix[n]]),e(n),float(m[ix[n]]),float(sg[ix[n]])) for n in names},**{n:(float(t[i]),float(et[i]),float(pm[i]),float(ps[i])) for i,n in enumerate((*NL,'Tc','mix','mixl')[:nth])}}; q['res']=list(zip(tag,(yy-A@c).tolist())); q['Ct']=Ct; q['t']=t
    return q
def show(r,ex=''):
    f=lambda t,n=5:f"{t[0]:+.{n}f}({t[1]*10**n:.0f})"; P=r['P']; E=r['err']
    print(f"xi={r['xi']:<4} Tc={r['Tc']:.6f}({r['dTc']*1e6:.0f}) xp={r['xp'][0]:.5f}({r['xp'][1]*1e5:.0f}) g={P[1]:+.4f}({E[1]*1e4:.0f}) gam={P[2]:+.4f}({E[2]*1e4:.0f}) | ds={f(r['d']['s'])} dt={f(r['d']['t'])} dpl={f(r['d']['pl'])} dc={f(r['d']['c'])} | rt={r['rt'][0]:.4f}({r['rt'][1]*1e4:.0f}) | u={P[3]:+.4f}({E[3]*1e4:.0f}) bT={P[4]:.2f}({E[4]*100:.0f}) bW={P[5]:.2f}({E[5]*100:.0f}) g12={P[6]:+.4f}({E[6]*1e4:.0f}) go={r['b']['go'][0]:.1f} c3={r['b']['c3'][0]:.1f}{' mix=%.0f(%.0f),%.0f(%.0f)'%(*r['mix'][0],*r['mix'][1]) if r['mix'] else ''} chi2={r['chi']:.1f}/{r['n']} lnE={r['ev']:.1f} it{r['it']}{'' if r['conv'] else ' NOCONV'} {ex}",flush=True)
if __name__=='__main__':
    D=load_diag(); R=load_row(); kw=eval(sys.argv[2]) if len(sys.argv)>2 else {}
    for x in sys.argv[1].split(','): show(fit(D,R,float(x),**kw))
