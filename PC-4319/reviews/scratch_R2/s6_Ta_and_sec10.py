"""R2 checks for Section 5.3, 8 and 10.
(i)  T_a=2Hess phi_a w.r.t. g_in: trace free, divergence free, DEin(T_a)=0 follows; expansion T_a = M d_par hhat + L_Psi g_fl + O(M^2|Y|^-3)
(ii) (5.6): int <Theta,T_a> dv = B M_* c_*,  scaling of the two other quantities
(iii) Section 10: rank of (U,t)->(t+U p_a)_a on so(3)+R^3 for all configurations."""
import sympy as sp, numpy as np
Y=sp.symbols('Y1:4',real=True); M,B=sp.symbols('M B',positive=True); r=sp.sqrt(sum(y*y for y in Y)); th=sp.symbols('theta phi_',real=True)
h=M/(2*r); N=B*(1-h)/(1+h); u4=(1+h)**4; phi=Y[2]*(1+M**2/(4*r**2))
# Hessian for the static conformally flat metric, from Christoffels
f=2*sp.log(1+h)  # g=e^{2f}
Hs=[[sp.diff(phi,a,b)-(sp.diff(f,a)*sp.diff(phi,b)+sp.diff(f,b)*sp.diff(phi,a)-(sum(sp.diff(f,c)*sp.diff(phi,c) for c in Y) if a==b else 0)) for b in Y] for a in Y]
Tt=2*N*sum(sp.diff(N,c)*sp.diff(phi,c) for c in Y)/u4; T=[[2*Hs[i][j] for j in range(3)] for i in range(3)]
pt={Y[0]:sp.Rational(3,5),Y[1]:-sp.Rational(7,4),Y[2]:sp.Rational(11,6),M:sp.Rational(2,3),B:sp.Rational(5,7)}
tr=Tt/N**2+sum(T[i][i] for i in range(3))/u4
print('(i) trace T_a at a random rational point:',sp.nsimplify(sp.simplify(tr.subs(pt))) if False else sp.N(tr.subs(pt),30))
# divergence: div(T)_j = (1/N) h-div(N T)_j with T_tautau contribution: nabla^a T_aj = u^-4-form; use general formula
V=N**2; 
def div(j):
    s=0
    for i in range(3):
        s+=sp.diff(T[i][j],Y[i])/u4
        s-=(sum((1 if a==i else 0)*sp.diff(f,Y[i])+(1 if a==i else 0)*sp.diff(f,Y[i])-sp.diff(f,Y[a]) if True else 0 for a in [0])*0)
    # Christoffels G^a_ij = d_ai f_j + d_aj f_i - d_ij f_a ; G^a_tt=-1/2 u^-4 d_a V ; G^t_{ta}=d_a log N
    F=[sp.diff(f,c) for c in Y]; dl=lambda a,b:1 if a==b else 0
    G=lambda a,i,k: dl(a,i)*F[k]+dl(a,k)*F[i]-dl(i,k)*F[a]
    s=sum(sp.diff(T[i][j],Y[i]) for i in range(3))-sum(G(a,i,i)*T[a][j] for a in range(3) for i in range(3))-sum(G(a,i,j)*T[i][a] for a in range(3) for i in range(3)); s/=u4
    # tau tau part: V^{-1}( -G^a_tt T_aj - G^t_{tj} T_tt )
    s+=(sum(sp.diff(V,Y[a])/(2*u4)*T[a][j] for a in range(3))-sp.diff(sp.log(N),Y[j])*Tt)/V
    return s
print('    div T_a at the same point:',[sp.N(div(j).subs(pt),20) for j in range(3)])
# expansion in M
hhat_t=-2*B**2/r; Psi=[0,0,-2*M/r]     # Psi = (1+h)^-4 e_3 - e_3 + O(M^2)
lead_t=M*sp.diff(hhat_t,Y[2]); lead=[[ (M*sp.diff(2/r,Y[2]) if i==j else 0)+sp.diff(Psi[i],Y[j])+sp.diff(Psi[j],Y[i]) for j in range(3)] for i in range(3)]
c1t=sp.simplify(sp.diff(Tt,M).subs(M,0)*M-lead_t); c1=[[sp.simplify(sp.diff(T[i][j],M).subs(M,0)*M-lead[i][j]) for j in range(3)] for i in range(3)]
print('    first order in M of T_a minus (M d_par hhat + L_Psi g_fl):',c1t,c1,'; zeroth order:',sp.simplify(Tt.subs(M,0)),[sp.simplify(T[i][j].subs(M,0)) for i in range(3) for j in range(3)]==[0]*9)
# (ii) numerics
ft=sp.lambdify((*Y,M,B),Tt,'numpy'); fT=[[sp.lambdify((*Y,M,B),T[i][j],'numpy') for j in range(3)] for i in range(3)]
def chi(t): 
    t=np.asarray(t,float); o=np.where(t<=1,1.,0.); i=(t>1)&(t<2); o[i]=1/(1+np.exp(np.clip(1/(2-t[i])-1/(t[i]-1),-700,700))); return o
gx,gw=np.polynomial.legendre.leggauss(200); cx,cw=np.polynomial.legendre.leggauss(8)
def integ(Mv,Bv,weight,lo,hi,power):
    """int weight(rho)|T|^power dv over lo<rho<hi, log-spaced panels, axisymmetric integrand"""
    tot=0; ed=np.exp(np.linspace(np.log(lo),np.log(hi),12))
    for a,b in zip(ed[:-1],ed[1:]):
        rr=a+(b-a)*(gx+1)/2; w=(b-a)/2*gw; RR,CC=np.meshgrid(rr,cx,indexing='ij'); W=2*np.pi*w[:,None]*cw[None]*RR**2
        P=(RR*np.sqrt(1-CC**2),0*RR,RR*CC); hh=Mv/2/RR; Nn=Bv*(1-hh)/(1+hh); U=(1+hh)**4
        with np.errstate(all='ignore'): t2=np.where(Nn>0,ft(*P,Mv,Bv)/Nn**2,0)**2+sum(fT[i][j](*P,Mv,Bv)**2 for i in range(3) for j in range(3))/U**2
        tot+=(weight(RR)*t2**(power/2)*Nn*U**1.5*W).sum()
    return tot
cs=integ(1.,1.,lambda R:chi(R/4),.5,8,2); print('(ii) c_* =',cs)
for Mv,Bv in((1e-3,.9),(1e-6,.99)):
    v=integ(Mv,Bv,lambda R:chi(R/(4*Mv)),.5*Mv,8*Mv,2); k=integ(Mv,Bv,lambda R:(Mv+R)**(-2.1),.5*Mv,(Mv)**(1/3)*.2,1)
    print(f'    M_*={Mv:.0e} B={Bv}: int<Theta,T>dv/(B M_* c_*)={v/(Bv*Mv*cs):.10f};  int w^(nu-2)|T|dv / m^nu = {k/Mv**-.1:.3f}')
# (iii)
import itertools
g=(1+5**.5)/2
C={f'{n}-gon':[(np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n),0) for k in range(n)] for n in(3,4,5,6,17)}
C['tetra']=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]; C['cube']=list(itertools.product((1,-1),repeat=3)); C['two antipodal points (n=2, must fail)']=[(1,0,0),(-1,0,0)]
E=[np.array(m,float) for m in([[0,0,0],[0,0,-1],[0,1,0]],[[0,0,1],[0,0,0],[-1,0,0]],[[0,-1,0],[1,0,0],[0,0,0]])]
for k,P in C.items():
    P=np.array(P,float); P/=np.linalg.norm(P,axis=1)[:,None]; A=np.vstack([np.column_stack([*(e@p for e in E),np.eye(3)]) for p in P]); print('(iii)',k,'rank of (U,t)->(t+U p_a):',np.linalg.matrix_rank(A),'of 6')
