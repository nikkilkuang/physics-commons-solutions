"""Nonlinear runs testing the dynamical statements of solution.md on the example shell (M=1, L0=15, E^0=0.98, Phi=alpha_+, l=1).
usage: python3 run_tests.py CASE [Tmax [fine]] ;  CASE in {rest,kick,bigkick,deform,beam,infall,heavy,small}.  Writes ../data/run_CASE.csv and prints a summary.
With "fine": 2.5 times as many macro-particles, half the cell size, half the time step (test of the resolution); writes ../data/run_CASE_fine.csv.
Only the case "small" satisfies the hypotheses (1.9) of Corollary 1.2; the others test the mechanism far outside the proved range."""
import sys,os,time
import numpy as np
from grs_shell import Shell, sL
from evolve import Sim, quiet_shell, bspl
case=sys.argv[1]; T=float(sys.argv[2]) if len(sys.argv)>2 else 3000.
delta={'heavy':1e-3,'small':1e-6}.get(case,1e-4); fine=sys.argv[3:]==['fine']; dt=.25 if fine else .5
S=Shell(delta); g=S.gap; Ed=S.Ed; kb=Ed/S.E0; rb=2.5; c1=.25; eth=S.E0+g/2; emin=0.9589571
r,q,L,w,f=quiet_shell(S,*((24,14,96) if fine else (18,10,72))); w0,f0v=w.copy(),f.copy(); E0j=Ed*(1-f/(delta*(L-S.L0)))
rng=np.random.default_rng(3); Mc=1.
def extra(rr,qq,LL,Etot,n=1500):                      # foreign particles with total local energy about Etot
    R=rng.uniform(*rr,n); Q=rng.uniform(*qq,n); l=rng.uniform(*LL,n); x=1-2/R; e=np.sqrt(x*(1+l/R**2+x*Q*Q)); return R,Q,l,np.full(n,Etot/e.sum())
X=None
if case=='kick': q=q-.08                              # inward kick of the canonical momentum (measure preserving, Casimirs unchanged)
if case in('bigkick','heavy'): q=q-.25*np.exp(-((r-15)/12)**2)
if case=='deform': fac=1+.3*np.sin(r/3)*np.tanh(5*q)+.2*np.cos(L); w=w*fac; f=f*fac; Mc=1.001
if case=='beam': X=extra((2.31,2.49),(3.,12.),(0.,30.),.3*S.Mshell)          # fast outgoing matter from close to the black hole
if case=='infall': X=extra((25.,35.),(-.3,.0),(0.,11.),.3*S.Mshell); q=q-.03  # matter with small L that falls through the shell into the hole
if case=='small':                                     # M'=1.00001; particles with 8e-5 of the number of the shell are thrown inwards over the barrier
    Mc=1.00001; ej=lambda:np.sqrt((1-2/r)*(1+L/r**2+(1-2/r)*q*q)); e1=ej(); kk=rng.permutation(np.argsort(w)[:len(w)//3]); kk=kk[:np.searchsorted(np.cumsum(w[kk]),8e-5*w.sum())]; q[kk]-=1.5
    eta0=g/56; print(f"[small] hypotheses of Corollary 1.2: M^delta={S.Mshell:.3e} <= eta_0/2={eta0/2:.3e}; |M'-M|={Mc-1:.2e} <= eta_0/4={eta0/4:.2e}; int <v>|f-f^delta| = {np.sum(w[kk]*(e1+ej())[kk])/S.Mshell:.2e} M^delta <= g/16={g/16:.2e} M^delta; {len(kk)} of {len(w)} particles kicked")
good0=(L>=S.L0)&(L<=S.L1)&(r>sL(np.maximum(L,12.01))-c1); n0=len(r)
if X: r,q,L,w=[np.concatenate([a,b]) for a,b in zip((r,q,L,w),X)]; f=np.concatenate([f,np.zeros(len(X[0]))]); good0=np.concatenate([good0,np.zeros(len(X[0]),bool)])
sim=Sim(r,q,L,w,Mc=Mc,nt=4,h=.05 if fine else .1,Rout={'beam':3200.,'bigkick':1200.,'heavy':1200.}.get(case,450.)); good=good0
Ng=w[good].sum(); aL=np.where(good,sL(np.maximum(L,12.01))-c1,0)
# Casimir per particle C(f,L)/f, with f_max(L)=phi(E_m(L),L), A(L)=delta K2 max(1,L-L0), K2=2/E^0
Lg=np.linspace(S.L0,S.L1+.5,400); rr=np.linspace(2.6,60,6000); y=S.y(rr); Em=np.array([min(Ed,np.min((Ed*np.exp(-y)*np.sqrt(1+l/rr**2))[rr>sL(l)])) for l in Lg])
def Cas(f,L):
    d=delta*np.maximum(L-S.L0,1e-300); em=np.interp(L,Lg,Em); fm=d*(1-em/Ed); A=delta*2/S.E0*np.maximum(1,L-S.L0)
    a=np.minimum(f,fm); C=-Ed*a+Ed*a*a/(2*d); b=np.clip(f-fm,0,None); return C-em*b+np.where(b<=A,b*b/(2*A),b-A/2)
cpf=np.where(good,Cas(f,L)/np.maximum(f,1e-300),0.); Dref=np.sum(w0*(Cas(f0v,S_L:=L[:n0])/f0v+E0j)); I0=np.sum(w0*E0j)
rg=np.linspace(rb,sim.Rout,int(100*(sim.Rout-rb))); m0g=S.m0(rg); kg=S.kappa(rg); dk=np.gradient(kg,rg)
m_in=lambda s,x:np.interp(x,s.edges,s.m)
em_=lambda r,q,L,m:-((1+L/r**2)+2*(1-2*m/r)*q*q)/(r*np.sqrt((1-2*m/r)*(1+L/r**2+(1-2*m/r)*q*q)))
omega=np.sum((w*sim.eps())[(r<rb)&(q>0)]); mb0=m_in(sim,rb); MA=sim.Madm(); inn=np.zeros(len(r),bool); outE=0.; rows=[]; back=0; t0=time.time(); Tr=dict()
Imin=np.inf
for n in range(int(T/dt)+1):
    if n%int(20/dt)==0:
        a=sim.alive&(sim.r>rb)&~inn; e=sim.eps(); h0=np.where(a,S.Efun(sim.r,sim.q,sim.L),0.); wl=np.sum(w[inn&good])
        D=np.sum((w*(cpf+h0))[a])-Dref; lin=np.sum((w*h0)[a])-I0
        mj=m_in(sim,sim.r); m0j=S.m0(sim.r); kj=S.kappa(sim.r); x0=1-2*m0j/sim.r; e0=np.sqrt(np.clip(x0*(1+L/sim.r**2+x0*sim.q**2),0,None))
        Dg=m_in(sim,rg)-m0g; Rem=np.sum((w*kj*(e-e0))[a])+np.trapezoid(Dg*dk,rg)
        Dinf=sim.m[-1]-S.mt; Db=m_in(sim,rb)-1.; res=(Dinf-kb*Db)-(lin+Rem)
        N_well=np.sum(w[a&good&(sim.r>aL)&(sim.r<57.45)]); J=(m_in(sim,S.Rmax)-m_in(sim,S.Rmin))/S.Mshell
        tr=a&good&(sim.r<=aL); Imin=min(Imin,(m_in(sim,57.45)-m_in(sim,2.75))/S.Mshell)
        rows.append([sim.t,N_well/Ng,wl/Ng,D,Rem,res,J,m_in(sim,rb),np.min(e[tr]) if tr.any() else np.nan,sim.Madm()-MA,np.abs(Dg[rg<100]).max(),outE])
    if n==int(T/dt): break
    r_old=sim.r.copy(); sim.step(dt)
    for j in sim.outw:
        outE+=w[j]*sim.eps(np.array([j]))[0]; back+=bool(inn[j])
    for j in sim.cr:
        if not inn[j]: inn[j]=True
R=np.array(rows); os.makedirs('../data',exist_ok=True)
np.savetxt(f'../data/run_{case}{"_fine"*fine}.csv',R,delimiter=',',header='t,N_well/N_g,N_lost/N_g,D,Rem,residual_of_6.4,mass_in_J/M_shell,m(t;r_b),min_eps_in_transit,M_ADM_drift,sup|Delta|(r<100),E_out(r_b)',comments='',fmt='%.8e')
ce=np.array([(t,e) for j,(t,e) in sim.cr.items() if good[j]]); In=sum(w[j]*e for j,(t,e) in sim.cr.items())
D0,Rm0=R[0,3],R[0,4]; slack=(D0+kb*omega+Rm0-R[:,4])-(R[:,3]+.5*kb*g*R[:,2]*Ng); u=eth*Ng-(MA-Mc); low=u/(eth-emin)/Ng
print(f"[{case}] T={sim.t:.0f} particles={len(r)} wall={time.time()-t0:.0f}s M_shell={S.Mshell:.3e} eta_energy={MA-Mc:.3e} N_g/N_shell={Ng/w0.sum():.4f}")
print(f"   ADM drift {np.abs(R[:,9]).max():.1e}; residual of (6.4) max {np.abs(R[:,5]).max():.1e}; re-emerging after inward crossing: {back};  particles that left the grid (r<{sim.Rout:.0f}): {sim.nout}, largest radius at the end {sim.r[sim.alive].max():.1f}")
print(f"   outflow through r_b {outE:.3e} <= omega bound {omega:.3e}: {outE<=omega*(1+1e-6)+1e-15};  (4.4) m(t,r_b)-M' = {R[-1,7]-Mc:.4e} >= In = {In:.4e}: {R[-1,7]-Mc>=In-2e-7}")
if len(ce): print(f"   good particles lost: {len(ce)} (fraction {R[-1,2]:.4f}); crossing energy min {ce[:,1].min():.5f}  vs E^0+g/2={eth:.5f}, E^0+3g/4={S.E0+.75*g:.5f};  last loss at t={ce[:,0].max():.0f}")
print(f"   min_t N_well/N_g={R[:,1].min():.4f} >= bound (5.2)|eta->0 {low:.4f};  mass in J: min {R[:,6].min():.4f} max {R[:,6].max():.4f} of M_shell")
print(f"   D(0)={D0:.4e} max D={R[:,3].max():.4e} min D={R[:,3].min():.4e};  main inequality (6.9): min slack {slack.min():.3e} (>=0 expected up to discretisation error {np.abs(R[:,5]).max():.1e})")
if case=='small': print(f"   conclusion of Corollary 1.2: min_t mass in I_*=[2.75,57.45] = {Imin:.6f} M^delta >= 0.8 zeta_0 = {.8*g/(4*(S.E0-emin)+3*g):.4f} M^delta;  1-N_well/N_g max {1-R[:,1].min():.2e}")
