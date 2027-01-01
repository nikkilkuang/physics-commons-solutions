import sys,numpy as np, tables6 as t6
from check_lines import lines,integral
R,_=t6.ring_rows(); T,_=t6.sat_rows()
for name,Q in (('rings',R),('Saturns',T)):
    o=lines([r for t in Q for r in Q[t]])
    for a in sorted({k[0] for k in o if k[1]==0}):
        V=sorted(k[1] for k in o if k[0]==a and k[1]>0)
        for w in (V if name=='Saturns' else V[:1]):
            lo=max(o[a,0.][0],o[a,w][0]); hi=min(o[a,0.][1],o[a,w][1]); q=[]
            for x in np.linspace(lo,hi,161):
                g=lambda v,n:float(np.exp(o[a,v][2][n](x))); N=[v for v in V if o[a,v][0]-1e-9<=x<=o[a,v][1]+1e-9]; N=sorted(N,key=lambda v:abs(v-w))[:3]; P=g(w,'Phi'); u=[(v*v,g(v,'J2')/v) for v in N]
                q.append((abs((P-g(0.,'Phi')+integral([z[0] for z in u],[z[1] for z in u],0.,w*w,lambda t,p:p/2))/P),float(np.exp(x)),len(N)))
            s='; '.join('n=%d: %.2e at %.3f (%d)'%(n,*max((z[0],z[1]) for z in q if z[2]==n),sum(z[2]==n for z in q)) for n in sorted({z[2] for z in q})); print('%s (%.4g,%.3g): 161 kappa: %s'%(name,a,w,s))
