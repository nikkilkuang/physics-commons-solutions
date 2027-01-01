import sys,numpy as np, tables6 as t6
from check_lines import lines,strings,integral,C
R,_=t6.ring_rows(); T,_=t6.sat_rows()
for name,Q in (('rings',R),('Saturns',T)):
    o=lines([r for t in Q for r in Q[t]]); G={}
    for t in Q:
        for r in Q[t]: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    o0={k[0] for k in o if k[1]==0}; print(name,'Omega1 with O2>0 line but no O2=0 line:',sorted({k[0] for k in o if k[1]>0}-o0), 'lines O2>0:',len([k for k in o if k[1]>0]))
    for a in sorted(o0):
        V=sorted(k[1] for k in o if k[0]==a and k[1]>0)
        for w in (V if name=='Saturns' else V[:1]):
            lo=max(o[a,0.][0],o[a,w][0]); hi=min(o[a,0.][1],o[a,w][1]); q=[]; m=max(G[a,w],key=lambda r:r['ratio'])
            for x in np.linspace(lo,hi,15):
                g=lambda v,n:float(np.exp(o[a,v][2][n](x))); N=[v for v in V if o[a,v][0]-1e-9<=x<=o[a,v][1]+1e-9]; N=sorted(N,key=lambda v:abs(v-w))[:3]; P=g(w,'Phi'); D=[]
                for n in range(1,len(N)+1):
                    u=[(v*v,g(v,'J2')/v) for v in N[:n]]; I=integral([z[0] for z in u],[z[1] for z in u],0.,w*w,lambda t,p:p/2); D.append((P-g(0.,'Phi')+I)/P)
                q.append((float(np.exp(x)),len(N),D,I/P))
            print('%s (%.4g,%.3g) line kappa %.3f-%.3f, max S/S* %.3f at %.3f; tested %.3f-%.3f %s'%(name,a,w,np.exp(o[a,w][0]),np.exp(o[a,w][1]),m['ratio'],m['kap'],np.exp(lo),np.exp(hi),'REACHES max' if np.exp(lo)<=1.01*m['kap'] else 'max NOT reached'))
            for z in (q if name=='Saturns' and (a,w) in ((1.4,.7),(2.,1.),(2.,1.8)) else q[:1]+[max(q,key=lambda z:abs(z[2][-1]))]): print('     k=%.3f n=%d  defects by number of lines used: %s ; integral/Phi %.3f'%(z[0],z[1],' '.join('%+.1e'%v for v in z[2]),z[3]))
