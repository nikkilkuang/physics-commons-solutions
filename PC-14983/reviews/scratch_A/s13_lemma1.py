# Lemma 1: normal form for a random family of class F (generic dependence on alpha), numerically
import numpy as np
src=open('reviews/scratch_A/s3_open.py').read().split("c=[-1.,0.,1.];l=[3.,1.,4.]")[0]
exec(src)
c=[-1.,0.,1.];l=[3.,1.,4.]
vs=vstar(c,l); rng=np.random.default_rng(17)
allm=[(co,a,b) for co in (0,1) for a in range(6) for b in range(4) if a+b<=5]
hi=zeros()
for m in allm:
    if deg(*m)>=4 : hi[m]=rng.normal()
lin=[zeros() for _ in range(12)]; quad=[[zeros() for _ in range(12)] for _ in range(12)]
for k in range(12):
    for m in allm: lin[k][m]=rng.normal()
    for j in range(12):
        for m in allm[:20]: quad[k][j][m]=0.3*rng.normal()
def fam(al):
    F=(vs+hi).copy()
    for k in range(12):
        F=F+al[k]*lin[k]
        for j in range(12): F=F+al[k]*al[j]*quad[k][j]
    return F
drop=[(0,1,1),(0,3,0),(0,0,1)]; keep=[m for m in mon2 if m not in drop]
def solve_g(al):
    F=fam(al); g=np.zeros(3)
    r=lambda g:np.array([shift(F,*g)[m] for m in drop])
    for it in range(50):
        J=np.array([(r(g+1e-6*e)-r(g-1e-6*e))/2e-6 for e in np.eye(3)]).T
        dg=np.linalg.solve(J,-r(g)); g=g+dg
        if np.linalg.norm(dg)<1e-15: break
    return g,shift(F,*g)
newc=lambda al:np.array([solve_g(al)[1][m] for m in keep])
J=np.array([(newc(1e-5*e)-newc(-1e-5*e))/2e-5 for e in np.eye(12)]).T
print('at alpha=0: g=',solve_g(np.zeros(12))[0],' new coordinates',np.max(np.abs(newc(np.zeros(12)))))
print('det of d(new coordinates)/d alpha =%.4g, smallest singular value %.3g'%(np.linalg.det(J),np.linalg.svd(J)[1].min()))
# compare with the projection along W
def br(e):  # -[xi,v0] = d/dg of push forward
    h=1e-6; z=np.zeros(3); z[e]=h
    G1=shift(vs+hi,*z);G2=shift(vs+hi,*(-z)); return np.array([(G1[m]-G2[m])/(2*h) for m in mon2])
W=np.array([br(e) for e in range(3)]).T
AA=np.array([[lin[k][m] for k in range(12)] for m in mon2])
BB=np.hstack([AA,W]); print('det of (B): %.4g'%np.linalg.det(BB))
iD=[mon2.index(m) for m in drop]; iK=[mon2.index(m) for m in keep]
proj=AA[iK]-W[iK]@np.linalg.solve(W[iD],AA[iD]); print('|J - projection along W| = %.1e'%np.max(np.abs(J-proj)))
al=1e-2*rng.normal(size=12); g,F=solve_g(al)
print('alpha random 1e-2: g=',g,' dropped coefficients after g:',[float('%.1e'%F[m]) for m in drop],' principal part change %.2e'%max(abs(F[m]-vs[m]) for m in [(0,0,2),(0,2,1),(0,4,0),(1,1,2),(1,3,1),(1,5,0)]))
