"""convert a stored solution (old variables) to data (Y,z,A) of degree n: usage conv.py state n out"""
import sys; from data3 import *; from stretch import SL
st,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; d=np.load(st); lev=int(d['lev']); G=Grid(2*n+8); B=SL(lev,d['Lam'],Nx=G.NX,N1=G.N1,N2=G.N2); j=B.jets(d['z']).reshape(10,13,G.n1*G.N2,G.NX); assert abs(B.S.x-G.x).max()<1e-14
j=np.moveaxis(j,3,2).reshape(10,13,-1); q=ops.Geo(j); sh=lambda a: a.reshape(a.shape[:-1]+G.shape); D=Data(n).fit(G,sh(q.Y),sh(q.z),sh(j[7:10,0])); D.save(out,Lam=d['Lam']); print(D.spec())
g=G2(D,G); print('check of the derivatives: dY %.1e  H %.1e  om %.1e  DA %.1e'%(abs(g.dY-q.dY).max(),abs(g.H-q.H).max(),abs(g.om-q.om).max(),abs(g.DA-q.DA).max()))
s1=es('abN,bcN,cdN,daN->N',g.g,g.g,g.g,g.g)**.125; E=rows(g,g.residual(),s1,3.,.35); W=G.W.ravel(); print('weighted residual |F| = %.3e'%np.sqrt(((E**2).sum(0)*W).sum()),'max %.1e'%np.sqrt((E**2).sum(0)).max())
