"""Weak reading of PIE (|f_n'|<=C_eta at distance >= eta from the branch points, 6.5(i) last bullet) does NOT exclude accumulating poles:
M_acc(s,t)=(s^2+1)h(t)+(t^2+1)h(s),  h(x)=sum_i i^{-2}/(x-m_i^2)=gamma+psi(x/(x-1)), m_i^2=1-1/i -> 1.
Single-valued, meromorphic on (C minus {1})^2, residue at s=m_i^2: i^{-2}(t^2+1)>0.
Checks: (1) closed form, residues; (2) t*_1 (zero of h in I_1): three zeros ~ (t-t*)^{-1/3}, cyclically permuted; number of zeros with |s|>R jumps;
(3) branch points: accumulate only at t=m_i^2 (and at 1); (4) sup |f'| over real t in [0,.9] with dist>=eta from all branch points is finite and grows as eta->0."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, sys
mp.mp.dps=25
g=mp.euler
h=lambda x: g+mp.digamma(x/(x-1))
dh=lambda x: -mp.polygamma(1,x/(x-1))/(x-1)**2
d2h=lambda x: mp.polygamma(2,x/(x-1))/(x-1)**4+2*mp.polygamma(1,x/(x-1))/(x-1)**3
M=lambda s,t:(s**2+1)*h(t)+(t**2+1)*h(s)
x=mp.mpc('0.3','0.7'); S=mp.nsum(lambda i:1/i**2/(x-(1-1/i)),[1,mp.inf]); print("(1) closed form:",mp.nstr(abs(S-h(x)),3))
for i in (1,2,5):
    e=mp.mpf(10)**-10; m=1-mp.mpf(1)/i; t=mp.mpc('0.4','0.8'); print("    residue at s=m_%d^2 relative error: %s"%(i,mp.nstr(abs((M(m+e,t)-M(m-e,t))*e/2/((t**2+1)/mp.mpf(i)**2)-1),3)))
ts=mp.findroot(h,mp.mpf('0.36')); print("(2) t*_1=",mp.nstr(ts,12)," in I_1=[0,1/2];  h'(t*)=",mp.nstr(dh(ts),6))
c=mp.zeta(2)
for r in (1e-3,1e-6,1e-9):
    vals=[]
    s=(-(ts**2+1)*c/(dh(ts)*r))**(mp.mpf(1)/3)
    def nw(s,t):
        for _ in range(100):
            d=M(s,t)/(2*s*h(t)+(t**2+1)*dh(s)); s-=d
            if abs(d)<1e-18*abs(s): return s
        raise RuntimeError
    s=nw(s,ts+r); s0=s; seq=[s]; N=60
    for turn in range(3):
        for k in range(1,N+1): s=nw(s,ts+r*mp.expjpi(2*mp.mpf(k)/N))
        seq.append(s)
    print("    |t-t*|=%g: |s|=%s, |s||t-t*|^(1/3)=%s; after 1,2,3 turns |s-s0|/|s0|=%s; |f'||t-t*|^(4/3)=%s"%(r,mp.nstr(abs(s0),6),mp.nstr(abs(s0)*mp.mpf(r)**(mp.mpf(1)/3),6),[mp.nstr(abs(q-s0)/abs(s0),3) for q in seq[1:]],mp.nstr(abs(-(2*(ts)*h(s0)+(s0**2+1)*dh(ts+r))/(2*s0*h(ts+r)+((ts+r)**2+1)*dh(s0)))*mp.mpf(r)**(mp.mpf(4)/3),5)))
# (3) critical points of H(s)=h/(s^2+1):  h'(s)(s^2+1)=2 s h(s)
def critz(z0):
    F=lambda z:-mp.polygamma(1,z)*(z**2+(z-1)**2)-2*z/(z-1)*(g+mp.digamma(z))
    return mp.findroot(F,z0,tol=1e-16)
crit_vals=[]
for k in list(range(1,60))+[80,120,200,400,1000,3000,10000]:
    y=mp.log(4*mp.pi**2*k)/(2*mp.pi)
    try:
        z=critz(mp.mpc(-k+0.5,y)); s=z/(z-1)
        if abs(z.real+k-0.5)<0.4: crit_vals.append((s,h(s)/(s**2+1),k))
    except Exception as ex: pass
print("(3) critical points of H found:",len(crit_vals)," first z_k:",[mp.nstr(s/(s-1),5) for s,_,_ in crit_vals[:4]]," H-values:",[mp.nstr(v,5) for _,v,_ in crit_vals[:4]],"... largest k:",mp.nstr(crit_vals[-1][1],5))
# corresponding branch points t in the segments I_1,I_2: H(t)=-H(s_k)
Br=[]
for s,v,kk in crit_vals[:]:
    for (a,b) in ((mp.mpf(0),mp.mpf(1)/2),(mp.mpf(1)/2,mp.mpf(2)/3),(mp.mpf(2)/3,mp.mpf(3)/4)):
        for frac in (0.3,0.6,0.8,0.9,0.95):
            t0=mp.mpc(a+(b-a)*frac,(b-a)*0.1)
            try:
                t=mp.findroot(lambda t:h(t)+v*(t**2+1),t0,tol=1e-16)
                if a-0.2<t.real<b+0.2 and abs(t.imag)<0.5 and all(abs(t-u)>1e-9 for u in Br): Br.append(t)
            except Exception: pass
near=[t for t in Br if abs(t.imag)<0.2 and -0.2<t.real<0.8]
print("    branch points t near [0,.75]:",len(near)," e.g.",[mp.nstr(t,4) for t in sorted(near,key=lambda u:u.real)[:3]]," closest to 1/2:",mp.nstr(min(near,key=lambda u:abs(u-0.5)),5))
sys.stdout.flush()
# (4) sup of |f'| for real t
Hd=lambda s:(dh(s)*(s**2+1)-2*s*h(s))/(s**2+1)**2
tstar=[ts,mp.findroot(h,(mp.mpf('0.55'),mp.mpf('0.62')),solver='anderson',verify=False)]
def zerosreal(t,J=60):
    L=-h(t)/(t**2+1); out=[]
    f=lambda s:h(s)/(s**2+1)-L
    for j in range(1,J):
        a,b=1-mp.mpf(1)/j,1-mp.mpf(1)/(j+1); d=(b-a)*mp.mpf(10)**-9
        out.append(mp.findroot(f,(a+d,b-d),solver='anderson',tol=1e-25,verify=False))
    # remaining zeros by Newton from several starting points: large |s| and near +-i, negative axis
    for s0 in [mp.mpc(a,b) for a in (-8,-3,-1,-0.3,0.2,1.3,2,4,9) for b in (0,0.6,1.1,2.5,6)]:
        for z0 in (s0,mp.conj(s0)):
            try:
                z=mp.findroot(f,z0,tol=1e-18,maxsteps=40)
                if abs(z-1)>1e-3 and all(abs(z-u)>1e-10 for u in out): out.append(z)
            except Exception: pass
    return out
for eta in (0.05,0.02,0.01):
    best=(0,None,None); cnt=0
    B=near+[mp.conj(u) for u in near]+tstar+[mp.mpf(1)/2,mp.mpf(2)/3]
    for k in range(-10,125):
        t=mp.mpf(k)/200+mp.mpf('0.0013')
        if min(abs(t-u) for u in B)<eta or abs(t)<1e-9: continue
        cnt+=1
        for z in zerosreal(t,30):
            v=abs(-Hd(t)/Hd(z))
            if v>best[0]: best=(v,t,z)
    print("(4) eta=%.2f: %d real t in [-.05,.62], max |f'|=%s at t=%s, s=%s"%(eta,cnt,mp.nstr(best[0],5),mp.nstr(best[1],5),mp.nstr(best[2],5))); sys.stdout.flush()
