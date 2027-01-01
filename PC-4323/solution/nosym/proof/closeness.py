"""Lemma 15.10: constants kappa_1, kappa_2 with |b(X,v)-b_U(X,v)| <= kappa_1 |X|_1|v|_1 and |b_U(V,v)| <= kappa_2 |V|_1|v|_1 (V: gauge vector field), from the bounds of the solution (final.json); test kappa_1+kappa_2 <= kappa.
usage: closeness.py supnorms.json final.json gauge_killing.json out.json"""
import sys,json; from flint import arb,ctx; ctx.prec=100
if not __debug__: raise SystemExit("do not run with python -O or PYTHONOPTIMIZE: the inequalities are enforced by assert")
C,F,K=[json.load(open(f)) for f in sys.argv[1:4]]; A=arb; sq=lambda x: A(x).sqrt(); c=lambda k: A(C[k]); f=lambda k: A(F[k])
S,G4,N2,J,W,a4,A2=[f(k) for k in ('S','G4','N2','J','W','a4','A2')]; assert S<=A('1e-3'); Sf=S/4; o=1/(1-S); r=(1+S)**(A(3)/2); sg=A(C['sigh'][1]); smin,smax=A(C['s'][0]),A(C['s'][1]); p=c('p'); V2=f('V2')
cg=(1+S)**(A(5)/2)/(1-S)-1; cD=sq(A(C['P'][1])**2+(sq(2)*c('N')+c('kap'))**2); cC=A(3)/2*o*sq(sg*G4); cf=sq(sg*G4)/4; ca=sq(sg*A2)*a4; e2=(2*Sf).exp(); b=c('b')
t=dict(metric=cg*(cD+cC)**2/2,connection=(2*cD*cC+cC**2)/2,phi=A(3)/4*((r-1)*p**2+r*(2*p*cf+cf**2)),V1=(Sf*(c('dv')+Sf*V2/2)*(1+S)*r+((1+S)*r-1)*c('v1'))/2,A=3*((r*e2-1)*b**2+r*e2*(2*b*ca+ca**2))); k1=sum(t.values())
# gauge field V^c = H^ab H^cd (D_a h_bd - 1/2 D_d h_ab) - 3 f D^c phi^ ; the contraction has norm <= sqrt7/2 + 2.9 S <= 1.33 ; terms with D H: 3 sqrt3 o^3 |Dh|^2
l=A('1.33'); dV=(l*N2+3*sq(3)*o**3*G4+A(3)/4*p*J+A(3)/4*sq(3)*c('H')*W)/smin; CV=A(3)/2*o*(l*G4+3*Sf*p*J)/smin; k2=(1+S)*r*sg*smax/2*(dV+CV)
g=lambda x: float(x.upper()); print('kappa_1 terms',{k:'%.2e'%g(v) for k,v in t.items()},'sum %.3e'%g(k1)); print('|D V| <= %.2e, |C V| <= %.2e, kappa_2 = %.3e'%(g(dV),g(CV),g(k2))); k=A(K['kappa']); ok=bool(k1+k2<=k); print('kappa_1+kappa_2 = %.4e <= kappa = %.4e : %s'%(g(k1+k2),K['kappa'],ok)); json.dump(dict(kappa1=g(k1),kappa2=g(k2),kappa=K['kappa'],ok=ok,terms={a:g(v) for a,v in t.items()}),open(sys.argv[4],'w'),indent=1)
