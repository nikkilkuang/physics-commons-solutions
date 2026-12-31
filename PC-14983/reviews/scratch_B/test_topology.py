"""Topology of a computed point of T' (non-integrable case c): discs, antisaddles, windings, free separatrices."""
import os
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
import test_prop3 as T
from model import *
np.set_printoptions(precision=5, suppress=True, linewidth=150)
rng=np.random.default_rng(5)
m=Model(c=(-1.,.3,1.5),l=(3.,1.,4.),d=0.05,pert={'P':rng.normal(size=6)*3,'Q':rng.normal(size=9)*3})
eT,JD,res=T.solve_T(m); th0=np.zeros(11); th0[8:]=eT
lp,kp=T.residues(m,th0,'p'); lq,kq=T.residues(m,th0,'q')
ep=eq=0.01
th,S,J,w,g=T.find_Tprime(m,ep,eq,eT,lp*8,lq*8,-np.array(kp),np.array(kq),verbose=False)
print('max gap',np.abs(g).max()); f=m.field(th)
def path(z0,v,sgn,section,Tm=60.,nmax=4000):
    def rhs(t,s):
        a=f(t,s,sgn); n=np.hypot(*a); r=np.hypot(*(s-z0)); return a/n*min(max(r,1e-8),1.)
    ev=lambda t,s: section(s); ev.terminal=True
    sol=solve_ivp(rhs,(0,Tm),z0+1e-8*v,method='DOP853',rtol=1e-11,atol=1e-14,events=ev,max_step=0.2)
    return sol.y.T, len(sol.t_events[0])>0
conn={}
for a,b in ARROWS:
    v,wd=S[a],S[b]
    if (a,b) in (('S1','Ip'),('Ip','I'),('I','S2')):
        sec=lambda s: s[0]-.5; sg=1. if a in('S1','I') else -1.
        A,ok1=path(v.z,orient(v.u,np.array([sg,0.])),1.,sec); B,ok2=path(wd.z,orient(wd.s,np.array([-sg,0.])),-1.,sec)
    else:
        t=wd.z-v.z; mid=(v.z+wd.z)/2; sec=lambda s: np.dot(s-mid,t)/np.hypot(*t)
        A,ok1=path(v.z,orient(v.u,t),1.,sec); B,ok2=path(wd.z,orient(wd.s,-t),-1.,sec)
    assert ok1 and ok2; conn[(a,b)]=np.vstack([v.z,A,B[::-1],wd.z])
tri={'f1':['I','S1','M'],'f12':['Ip','I','S1'],'f23':['I','S2','Ip'],'f2':['Ip','Mp','S2']}
def wind(poly,z):
    d=poly-z; an=np.unwrap(np.arctan2(d[:,1],d[:,0])); return (an[-1]-an[0])/(2*np.pi)
# antisaddles
G=np.roots([m.l.sum(),-(m.l[0]*(m.c[1]+m.c[2])+m.l[1]*(m.c[0]+m.c[2])+m.l[2]*(m.c[0]+m.c[1])),m.l[0]*m.c[1]*m.c[2]+m.l[1]*m.c[0]*m.c[2]+m.l[2]*m.c[0]*m.c[1]]); G=np.sort(G)
N={'N12':newton_zero(f,[.5,-G[0]/4]),'N23':newton_zero(f,[.5,-G[1]/4])}
def bary(ks):
    w=np.array([1/abs(np.linalg.det(jac(f,S[k].z,1e-6))) for k in ks]); w/=w.sum(); return sum(wi*S[k].z for wi,k in zip(w,ks))
N['Np']=newton_zero(f,bary(['I','S1','M']),h=1e-6); N['Nq']=newton_zero(f,bary(['Ip','S2','Mp']),h=1e-6)
print('distance of N_f from the point with barycentric coordinates ~1/|J_i|, relative to eps:',np.linalg.norm(N['Np']-bary(['I','S1','M']))/ep,np.linalg.norm(N['Nq']-bary(['Ip','S2','Mp']))/eq)
for k,z in N.items(): JJ=jac(f,z,1e-6); print('  ',k,z,'det %.4g trace %.4g disc %.4g'%(np.linalg.det(JJ),np.trace(JJ),np.trace(JJ)**2-4*np.linalg.det(JJ)))
for name,t in tri.items():
    poly=np.vstack([conn[(t[i],t[(i+1)%3])] for i in range(3)])
    print(name,'winding numbers:',{k:round(float(wind(poly,z)),6) for k,z in N.items()},' saddles inside:',[k for k in S if k not in t and abs(wind(poly,S[k].z))>.5])
used_out={}; used_in={}
for a,b in ARROWS: used_out.setdefault(a,[]).append(conn[(a,b)][1]-S[a].z); used_in.setdefault(b,[]).append(conn[(a,b)][-2]-S[b].z)
print('free separatrices:')
for k,s in S.items():
    for typ,vec,used,sg in (('out',s.u,used_out.get(k,[]),1.),('in',s.s,used_in.get(k,[]),-1.)):
        for d in (vec,-vec):
            if any(np.dot(d,u)>0 for u in used): continue
            sec=lambda z: (z[0]-.5)**2+abs(z[1])-12.
            P,ok=path(s.z,d,sg,sec,Tm=200.); z=P[-1]
            print('  ',k,typ,'direction',d,'reaches N-large point' if ok else 'STAYS',z,'c=Y/(X(X-1))=%.3f'%(z[1]/(z[0]*(z[0]-1))))

print('cyclic orders (counterclockwise) of the separatrices:')
lab={}
for a,b in ARROWS:
    lab.setdefault(a,[]).append(('to '+b,conn[(a,b)][3]-S[a].z)); lab.setdefault(b,[]).append(('from '+a,conn[(a,b)][-4]-S[b].z))
for k,sd in S.items():
    L=list(lab[k])
    for typ,vec in (('free(out)',sd.u),('free(in)',sd.s)):
        for d in (vec,-vec):
            if not any(np.dot(d,u/np.linalg.norm(u))>0.99 for n,u in L if (n.startswith('to') if typ=='free(out)' else n.startswith('from'))): L.append((typ,d))
    ang=sorted(L,key=lambda t: np.arctan2(t[1][1],t[1][0])); assert len(ang)==4,(k,[a[0] for a in ang])
    print('  ',k,[a[0] for a in ang])
paper={'S1':['from I','to M','free(in)','to Ip'],'S2':['from I','to Ip','from Mp','free(out)'],'M':['from S1','to I','free(in)','free(out)'],'Mp':['from Ip','to S2','free(in)','free(out)'],
 'I':['from Ip','to S1','from M','to S2'],'Ip':['from S2','to I','from S1','to Mp']}
for k in S:
    L=list(lab[k])
    for typ,vec in (('free(out)',S[k].u),('free(in)',S[k].s)):
        for d in (vec,-vec):
            if not any(np.dot(d,u/np.linalg.norm(u))>0.99 for n,u in L if (n.startswith('to') if typ=='free(out)' else n.startswith('from'))): L.append((typ,d))
    o=[a[0] for a in sorted(L,key=lambda t: np.arctan2(t[1][1],t[1][0]))]
    ok=any(paper[k]==(o[i:]+o[:i]) or paper[k]==(o[::-1][i:]+o[::-1][:i]) for i in range(4)); print('   agrees with section 4 list (up to orientation):',k,ok)
