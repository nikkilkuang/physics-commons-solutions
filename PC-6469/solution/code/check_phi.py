"""Supplement to check_lines.py (Sec. 6.2(5)).  (a) The rings along the maximum for Omega1 -> 1 (runs X12r, X12s: Omega2=1.2; X10r, X10s, X10t: Omega2=1), which are on no line of constant Omega1: at the kappa of each solution
Phi(solution)-Phi(1.03,Omega2) against -int J1 dOmega1, with e^2 J1 (e=Omega1-1) as a polynomial in e/(e+0.2) through the solution, the lines Omega1=1.03, 1.05, 1.07 and, where it exists, the limit string (e=0).  Where the line (1.03,Omega2) ends
at larger kappa, its splines are continued ("ext": by how much in kappa).  (b) The step from Omega2=0 to the lowest line with Omega2>0: J2/Omega2 as a polynomial in Omega2^2 through the two or three lowest lines with Omega2>0 (one line only: constant, listed separately),
continued to Omega2=0, at 161 values of kappa per line; defects relative to Phi.  (c) How wrong Phi would have to be: for every solution the y with S*_K=S if Phi is replaced by y Phi at fixed S, J1, J2 (S*_K grows with E); y<0: S<S*_K even for Phi=0.  Also the change of S/S*_K by an error of 1 % of Phi.
The 2371 solutions of (c) are the 2359 of the text and the 12 start points with Omega2=0 of runs with two spins.  About 2 min on 12 cores."""
import sys, numpy as np, tables6 as t6
from multiprocessing import Pool
from scipy.optimize import brentq
from gg_entropy import sstar_d
from check_lines import lines,strings,integral,C
X=lambda e:e/(e+C); EE=lambda x:C*x/(1-x); w1=lambda t,p:p/EE(t)**2*C/(1-t)**2
def need(r):
    f=lambda d:float(np.squeeze(sstar_d(d,r['J1'],r['J2'])))-r['S']; hi=r['delta']; lo=hi*.5                          # S*_K(delta) at fixed J1,J2; delta=E-J1-J2
    while f(lo)>0: hi=lo; lo*=.5
    h=1e-3*abs(r['Phi']); g=(f(r['delta']+h)-f(r['delta']-h))/(2*h)*r['Phi']/r['Sst']*r['ratio']                         # d(S/S*)/d ln Phi up to the sign
    return 1-(r['delta']-brentq(f,lo,hi,xtol=1e-6*hi))/r['Phi'],abs(g)*.01
if __name__=='__main__':
    R,_=t6.ring_rows(); T,_=t6.sat_rows(); o=lines([r for t in R for r in R[t] if t[0]!='X']); st=strings()
    print('(a) rings along the maximum: kappa, Omega1, S/S*; defect of Phi; change if one point less is used; ext')
    A=[]
    for t in ('X12r','X12s','X10r','X10s','X10t'):
        for r in R.get(t,[]):
            b=round(r['O2'],4); e=r['O1']-1
            if (1.03,b) not in o or e>.0299: continue
            x=np.log(r['kap']); L=o[1.03,b]; ext=np.exp(max(L[0]-x,0))-1; g=lambda v,n:float(np.exp(o[v,b][2][n](x)))
            Q=[(X(e),e*e*r['J1']),(X(.03),.03**2*g(1.03,'J1'))]; s=st.get(b)
            if s and s[0]<=x<=s[1]: Q.append((0.,float(np.exp(s[2](x)))))
            Q+=[(X(v-1),(v-1)**2*g(v,'J1')) for v in (1.05,1.07) if (v,b) in o and o[v,b][0]-.07<=x<=o[v,b][1]]
            I=[-integral([z[0] for z in M],[z[1] for z in M],X(.03),X(e),w1) for M in (Q,Q[:-1])]; d=(r['Phi']-g(1.03,'Phi')-I[0])/r['Phi']; A.append((b,ext,abs(d),r['ratio'])); print('   %s %.4f %.4f %.3f; %+.1e; %.0e; %.1f %%'%(t,r['kap'],r['O1'],r['ratio'],d,abs(I[0]-I[1])/r['Phi'],100*ext))
    for b in sorted({a[0] for a in A}):
        for lab,c in (('line (1.03,Omega2) exists',lambda a:a[1]==0),('line continued in kappa',lambda a:a[1]>0)):
            q=[a for a in A if a[0]==b and c(a)]
            if q: print('SUM (a) Omega2=%.3g, %s: %d rings, S/S* up to %.3f, largest |defect| %.1e, continued by at most %.1f %%'%(b,lab,len(q),max(a[3] for a in q),max(a[2] for a in q),100*max(a[1] for a in q)))
    print('(b) step from Omega2=0: (Omega1,lowest Omega2>0): kappa range; number of lines for J2/Omega2; largest |defect of Phi| and its kappa')
    for name,Q in (('rings',R),('Saturns',T)):
        o=lines([r for t in Q for r in Q[t]]); B=[]
        for a in sorted({k[0] for k in o if k[1]==0}):
            V=sorted(k[1] for k in o if k[0]==a and k[1]>0)
            for w in (V if name=='Saturns' else V[:1]):
                lo=max(o[a,0.][0],o[a,w][0]); hi=min(o[a,0.][1],o[a,w][1]); q=[]
                for x in np.linspace(lo,hi,161):
                    g=lambda v,n:float(np.exp(o[a,v][2][n](x))); N=[v for v in V if o[a,v][0]-1e-9<=x<=o[a,v][1]+1e-9]; N=sorted(N,key=lambda v:abs(v-w))[:3]; u=[(v*v,g(v,'J2')/v) for v in N]
                    P=g(w,'Phi'); q.append((abs(P-g(0.,'Phi')+integral([z[0] for z in u],[z[1] for z in u],0.,w*w,lambda t,p:p/2))/P,float(np.exp(x)),len(N)))
                for lab,c in (('2-3 lines',lambda z:z[2]>1),('1 line',lambda z:z[2]==1)):
                    u=[z for z in q if c(z)]
                    if u: m=max(u); B.append((lab,m[0],a,w)); print('   %s (%.4g,%.3g), %s: kappa=%.3f-%.3f; %.1e at %.3f'%(name,a,w,lab,min(z[1] for z in u),max(z[1] for z in u),m[0],m[1]))
        for lab in ('2-3 lines','1 line'):
            u=[z[1:] for z in B if z[0]==lab]
            if u: print('SUM (b) %s, %s: %d lines, largest |defect| %.1e at (%.4g,%.3g)'%(name,lab,len(u),*max(u)))
    for name,Q in (('rings',R),('Saturns',T)):
        L=[r for t in Q for r in Q[t]]
        with Pool(12) as p: y,c=zip(*p.map(need,L,chunksize=8))
        i=int(np.argmax(y)); r=L[i]; print('SUM (c) %s: %d solutions, largest y=%.3f at (%.3f,%.4f,%.3g), S/S*=%.3f; smallest y=%.3f; an error of 1 %% of Phi changes S/S* by at most %.4f'%(name,len(L),y[i],r['kap'],r['O1'],r['O2'],r['ratio'],min(y),max(c)))
