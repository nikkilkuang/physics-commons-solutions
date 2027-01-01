"""enclosure of int z^3/det Y dmu (= Vol/2pi^2 of the approximate solution, gamma=z^2 g). usage: volume.py data.npz out.json"""
import sys,json; from fballs import *; from coef_fields import load
D=load(sys.argv[1]); Y,z=D['Y'],D['z']; det=lambda Y: es('abc,a...,b...,c...->...',eps,Y[:,0],Y[:,1],Y[:,2]); n=40
q=node(lambda d: 1/det(d['Y'][0]),dict(Y=(Y,0)),'S',0,0,n,3*Y.n+n,defect=lambda d,o: det(d['Y'][0])*o-1.0+0*o if not isinstance(o,MB) else det(d['Y'][0])*o+1.0,r=1.6,Dq=2*n+60,name='1/det Y (relative)'); e=q.eps; assert e<.5
G=CGrid.quad(3*z.n+n,nmax=max(z.n,n)); I=0.; er=0.
for ix in chunks(G,16):
    a,qa=z.vals(G,ix); b,qb=q.vals(G,ix); w=G.w[ix][:,None,None]/(G.n1*G.N2); I+=(w*a[0][0]**3*b[0][0]).sum(); er+=w.sum()*G.n1*G.N2*(3*(qa[0].m.max()+qa[0].e.max())**2*qa[0].e.max()*qb[0].m.max()+qa[0].m.max()**3*qb[0].e.max())*1.01
lo,hi=(I-er)/(1+e)*(1-1e-12),(I+er)/(1-e)*(1+1e-12); print('int z^3/det Y in [%.8f, %.8f] (relative defect %.1e, evaluation %.1e)'%(lo,hi,e,er)); json.dump(dict(lo=lo,hi=hi),open(sys.argv[2],'w'))
