"""First law between neighbouring lines of constant (Omega1,Omega2) at fixed kappa: Phi(b)-Phi(a), with Phi from the net of runs (phi_net.py), against -int J1 dOmega1 or -int J2 dOmega2.
Tests also the lines that hang on the net at one point only, i.e. that are in no closed loop of tables6.py.  J1 is interpolated as e^2 J1 (e=Omega1-1) in e/(e+0.2), J2/Omega2 in Omega2^2, by the polynomial through the
3 to 5 nearest lines (for Omega1<1.06 with the limit string of the same Omega2 as the point e=0, limit_table.py); "interp." is the change of the integral when one line less is used, both relative to Phi.  Pairs with interp. > 2e-3 are too far apart for a test and are only counted; a value of kappa is used
only if the stored solutions next to it on all lines involved are closer than a factor 1.28 in kappa.  The defects contain the errors of these interpolations; for the steps in Omega2 they dominate.
Then: which lines of the tables of Secs. 6.3-6.5 are followed down to their largest S/S*_K by closed loops (covered), by the test above (table), or only by a cruder version with an interpolation between two lines (crude);
how many loops of tables6.py are overlaps of two runs on the same line (dirs); effect of an error of Phi on S/S*_K.  Lines starting with SUM and COV are summaries.  Run time about 5 min."""
import numpy as np
from scipy.interpolate import CubicSpline
from numpy.polynomial import Polynomial as Po
from numpy.polynomial.legendre import leggauss
import os,thermo as th,tables6 as t6, limit_table as lt
from phi_net import paths
def lines(L):
    G={}
    for r in L: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    o={}
    for k,q in G.items():
        if any(abs(r['O1']-k[0])>3e-5 or abs(r['O2']-k[1])>2e-4 for r in q): q=[r for r in q if abs(r['O1']-k[0])<3e-5 and abs(r['O2']-k[1])<2e-4]
        s=[]                                                                    # of solutions closer than 2 % in kappa keep the most accurate one: pairs of slightly different runs spoil the interpolation
        for r in sorted(q,key=lambda r:r['xi2']*min(1.,r['S']**(2/3))+r['kerr']):
            if all(abs(np.log(r['kap']/w['kap']))>.02 for w in s): s.append(r)
        q=sorted(s,key=lambda r:r['kap'])
        if len(q)>3: x=np.log([r['kap'] for r in q]); o[k]=(x[0],x[-1],{n:CubicSpline(x,np.log([max(r[n],1e-300) for r in q])) for n in ('Phi','J1','J2')},x)
    return o
qx,qw=leggauss(20)
GAP=.25; C=.2
def gap(k,x): i=min(max(int(np.searchsorted(k,x)),1),len(k)-1); return 0. if min(abs(k-x))<2e-3 else k[i]-k[i-1]
def integral(x,y,a,b,w):
    """int_a^b w(x,p(x)) dx with the polynomial p through (x,y)"""
    p=Po.fit(x,y,len(x)-1); t=a+(b-a)*(qx+1)/2; return (b-a)/2*np.sum(qw*w(t,p(t)))
def strings():
    """{Omega2: (ln kappa range, ln f(ln kappa))} of the limit strings: f=lim (Omega1-1)^2 J1 is the value of the interpolated function at e=0"""
    o={}
    for b in (0.,.5,1.,1.1,1.15,1.2,1.25,1.3,1.5):
        q=[]
        for r in sorted(lt.line(b),key=lambda r:r['kap']):
            if not q or np.log(r['kap']/q[-1]['kap'])>.02: q.append(r)
        x=np.log([r['kap'] for r in q]); o[b]=(x[0],x[-1],CubicSpline(x,np.log([r['fI'] for r in q])),x)
    return o
def test(o,which,st={}):
    """which=1: Omega1 varies at fixed Omega2, 2: Omega2 varies at fixed Omega1"""
    out=[]; X=lambda e:e/(e+C); E=lambda x:C*x/(1-x)
    for f in sorted({k[2-which] for k in o}):
        V=sorted(k[which-1] for k in o if k[2-which]==f and (which==1 or k[1]>0))
        for a,b in zip(V,V[1:]):
            key=lambda v:(v,f) if which==1 else (f,v); lo=max(o[key(a)][0],o[key(b)][0]); hi=min(o[key(a)][1],o[key(b)][1])
            if hi<lo-1e-9: continue
            best=[]
            for x in np.linspace(lo,hi,max(2,int((hi-lo)/.1)+2)):
                ok=lambda l:l[0]-1e-9<=x<=l[1]+1e-9 and gap(l[3],x)<=GAP
                N=sorted((v for v in V if ok(o[key(v)])),key=lambda v:abs(np.log((v-1)**2/((a-1)*(b-1)))) if which==1 else abs(v-(a+b)/2))[:5]
                if a not in N or b not in N: continue
                g=lambda v,n:float(np.exp(o[key(v)][2][n](x))); I=[]
                if which==1:
                    Q=[(X(v-1),(v-1)**2*g(v,'J1')) for v in N]
                    if f in st and ok(st[f]) and a<1.06: Q=Q[:4]+[(0.,float(np.exp(st[f][2](x))))]
                    w=lambda t,p:p/E(t)**2*C/(1-t)**2; u=(X(a-1),X(b-1))                                                       # J1 dOmega1
                else: Q=[(v*v,g(v,'J2')/v) for v in N]; w=lambda t,p:p/2; u=(a*a,b*b)                                            # J2 dOmega2=(J2/Omega2) d(Omega2^2)/2
                if len(Q)<3: continue
                for M in (Q,Q[:-1]): I.append(-integral([z[0] for z in M],[z[1] for z in M],*u,w))
                P=g(a,'Phi'); best.append((float(np.exp(x)),(g(b,'Phi')-P-I[0])/P,abs(I[0]-I[1])/P,len(Q)))
            if best: out.append((key(a),key(b),best))
    return out
def crude(o,k,x0):
    """the same test with an interpolation between two lines only (error not estimated) for a line k that the other tests do not follow to its largest S/S* (at ln kappa=x0).  At every stored kappa the partners are the nearest
    lines on each side in Omega1 and in Omega2 (Omega1-1 within a factor 3, Omega2 within 0.6).  Partners with Omega2=0: J2/Omega2 is continued linearly in Omega2^2 from two lines with Omega2>0"""
    W=[]; X=lambda e:e/(e+C); E=lambda x:C*x/(1-x); ok=lambda l,x:l[0]-1e-9<=x<=l[1]+1e-9 and gap(l[3],x)<=.6; g=lambda v,n,x:float(np.exp(o[v][2][n](x)))
    for x in sorted(x for x in o[k][3] if x>=x0-1e-3 and ok(o[k],x)):
        near={}
        for l in o:
            if l==k or (l[0]!=k[0] and l[1]!=k[1]) or not (1/3<(l[0]-1)/(k[0]-1)<3 and abs(l[1]-k[1])<.61) or not ok(o[l],x): continue
            s=(1,l[0]>k[0]) if l[1]==k[1] else (2,l[1]>k[1]); d=abs(np.log((l[0]-1)/(k[0]-1)))+abs(l[1]-k[1])
            if s not in near or d<near[s][0]: near[s]=(d,l)
        for (which,_),(_,l) in near.items():
            if which==1: Q=[(X(v[0]-1),(v[0]-1)**2*g(v,'J1',x)) for v in (k,l)]; u=(X(l[0]-1),X(k[0]-1)); w=lambda t,p:p/E(t)**2*C/(1-t)**2
            else:
                N=[m for m in (k,l) if m[1]>0]; N+=sorted((m for m in o if m[0]==k[0] and m[1]>0 and m not in N and ok(o[m],x)),key=lambda m:abs(m[1]-N[0][1]))[:2-len(N)]
                if len(N)<2: continue
                Q=[(v[1]**2,g(v,'J2',x)/v[1]) for v in N]; u=(l[1]**2,k[1]**2); w=lambda t,p:p/2
            P=g(k,'Phi',x); W.append((float(np.exp(x)),float(abs((P-g(l,'Phi',x)+integral([z[0] for z in Q],[z[1] for z in Q],*u,w))/P)),l))
    if not W: return None
    m=min(z[0] for z in W); return max((z for z in W if z[0]==m),key=lambda z:z[1]),max(W,key=lambda z:z[1]),sum(z[0]==m for z in W)
ROOTS=('L15','L17','L19','L21','L23','L26','L30','L36','L45')                            # runs of small rings with an independent start value of Phi (Saturns: one start value, S11)
def covered(P,roots):
    """{(Omega1,Omega2): largest ln(kappa)-intervals [(a,b),...] of the line that lie on a closed loop of the net}.  The legs of all runs are merged to straight segments in (ln kappa, ln(Omega1-1), Omega2); two runs on the same segment
    count once, because their comparison tests only S.  Start values of different runs count as joined (ground node).  A piece of a segment lies on a closed loop if it is no bridge of the resulting graph."""
    legs_=[]
    for t in P:
        X,lg=th.legs(P[t])
        for a,b in lg: legs_.append((X[a:b+1],t))
    seg=[]                                                                                   # segments: direction, foot point, positions, intervals
    legs_=[u for u in legs_ if np.linalg.norm(u[0][-1]-u[0][0])>1e-9]
    for X,t in sorted(legs_,key=lambda u:-np.linalg.norm(u[0][-1]-u[0][0])):                 # longest first, so that a short, slightly inclined leg cannot tilt a segment
        for g in seg:
            s=X@g[0]; off=np.abs(X-g[1]-np.outer(s,g[0])).max()
            if off<(1e-3 if g[0][0]>1-1e-6 else 1e-4): break                                 # lines of constant (Omega1,Omega2): runs whose Omega1-1 differs by < 0.1 % count as one line
        else:
            d=X[-1]-X[0]; d=d/np.linalg.norm(d); d=d*np.sign(d[np.abs(d).argmax()]); g=[d,X[0]-X[0]@d*d,[],[],0.]; seg.append(g); s=X@d; off=0.
        g[2].extend(s); g[3].append((s.min(),s.max())); g[4]=max(g[4],off)
    for g in seg:                                                                            # union of the intervals
        u=[]
        for a,b in sorted(g[3]):
            if u and a<=u[-1][1]+1e-5: u[-1][1]=max(u[-1][1],b)
            else: u.append([a,b])
        g[3]=u
    N=[sorted(g[2]) for g in seg]; link=[]
    for i,g in enumerate(seg):
        for j in range(i):
            h=seg[j]; M=np.c_[g[0],-h[0]]; v=h[1]-g[1]; G=M.T@M
            if np.linalg.det(G)<1e-8: continue
            s=np.linalg.solve(G,M.T@v)
            if np.abs(M@s-v).max()<3e-5+g[4]+h[4] and all(any(a-3e-5<=x<=b+3e-5 for a,b in q[3]) for x,q in zip(s,(g,h))): N[i].append(s[0]); N[j].append(s[1]); link.append((i,s[0],j,s[1]))
    node={}; E=[]
    for i,g in enumerate(seg):                                                               # nodes: positions on a segment, merged at 3e-5
        last=None; k=-1
        for s in sorted(N[i]):
            if last is None or s-last>3e-5: k+=1; node[i,k]=s
            last=s
        for m in range(k):
            a,b=node[i,m],node[i,m+1]
            if any(u-3e-5<=a and b<=v+3e-5 for u,v in g[3]): E.append(((i,m),(i,m+1)))
    near=lambda i,s:min((abs(x-s),n) for n,x in node.items() if n[0]==i)[1]
    par={}
    def root(n):
        while par.get(n,n)!=n: n=par[n]
        return n
    for i,s,j,u in link: par[root(near(i,s))]=root(near(j,u))                                    # crossing points are one node
    for t in roots:
        if t in P: x=th.P(P[t][0]); par[root(min((np.abs(seg[i][1]+s*seg[i][0]-x).max(),(i,k)) for (i,k),s in node.items())[1])]=root('ground')
    adj={}
    for e,(a,b) in enumerate(E): a,b=root(a),root(b); adj.setdefault(a,[]).append((b,e)); adj.setdefault(b,[]).append((a,e))
    disc,low,bridge={},{},set(); c=0
    for r0 in adj:                                                                           # bridges (depth-first search without recursion)
        if r0 in disc: continue
        st=[(r0,-1,iter(adj[r0]))]; disc[r0]=low[r0]=c; c+=1
        while st:
            v,pe,it=st[-1]
            for w,e in it:
                if e==pe: continue
                if w in disc: low[v]=min(low[v],disc[w])
                else: disc[w]=low[w]=c; c+=1; st.append((w,e,iter(adj[w]))); break
            else:
                st.pop()
                if st:
                    low[st[-1][0]]=min(low[st[-1][0]],low[v])
                    if low[v]>disc[st[-1][0]]: bridge.add(pe)
    comp={root(a) for a,b in E}; seen=set(); nc=0                                                # self-check: the net must be connected
    for v in comp:
        if v in seen: continue
        nc+=1; st=[v]; seen.add(v)
        while st:
            for w,_ in adj[st.pop()]:
                if w not in seen: seen.add(w); st.append(w)
    covered.parts=nc
    o={}
    for e,(a,b) in enumerate(E):
        g=seg[a[0]]
        if e not in bridge and abs(g[0][0])>1-1e-6: o.setdefault((round(1+np.exp(g[1][1]),3),round(g[1][2],2)),[]).append((node[a],node[b]))
    return o
def table(name,Q,P,roots,pairs):
    """per line: range of the solutions used, place of the largest S/S*, coldest kappa on a closed loop, coldest kappa in the test above"""
    c=covered(P,roots); cold={}
    for a,b,q in pairs:
        u=[z[0] for z in q if z[2]<LIM]
        if u: cold[a]=min(cold.get(a,9.),min(u)); cold[b]=min(cold.get(b,9.),min(u))
    G={}
    for t in Q:
        for r in Q[t]:                                                                       # same selection of lines and solutions as in the tables of Secs. 6.3-6.5
            if (name=='rings' and r['O2']>0) or (abs(r['O1']-round(r['O1'],3))<2e-5 and (name!='rings' or round(r['O1'],2) in T63)): G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    print('%s: lines of the tables of maxima: kappa of the solutions used; kappa at the largest S/S*; closed loops (that compare different lines) reach down to; the test above reaches down to   [graph of the net: %d connected part(s)]'%(name,covered.parts)); S={}
    for k,q in sorted(G.items(),key=lambda z:(z[0][1]>0,z[0])):
        x=np.array([r['kap'] for r in q])
        if len(np.unique(x.round(3)))<4 or x.max()/x.min()<1.25: continue
        m=max(q,key=lambda r:r['ratio'])['kap']; w=float(np.exp(min(a for a,b in c[k]))) if k in c else None; v=cold.get(k); f=lambda y:'none' if y is None else '%.3f%s'%(y,'' if y<=1.01*m else ' (hotter than the maximum)')
        print('   (%.4g,%.3g): %.3f-%.3f; %.3f; %s; %s'%(*k,x.min(),x.max(),m,f(w),f(v))); S[k]=tuple(0 if y is None else 1 if y>1.01*m else 2 for y in (w,v))
    for lab,g in (('Omega2=0',lambda k:k[1]==0),('Omega2>0',lambda k:k[1]>0)):
        L=[k for k in S if g(k)]; z=lambda ks:' '.join('(%.4g,%.3g)'%k for k in ks) or '-'
        if L: print('COV %s, %s: %d lines; closed loops: none on %d, hotter than the maximum on %d, reach it on %d; test above: none on %d, hotter on %d, reaches it on %d; neither reaches the maximum on %d: %s'%(name,lab,len(L),*[sum(S[k][0]==j for k in L) for j in (0,1,2)],*[sum(S[k][1]==j for k in L) for j in (0,1,2)],sum(max(S[k])<2 for k in L),z([k for k in L if max(S[k])<2])))
    o=lines([r for t in Q for r in Q[t]]); q=[]
    for k in S:
        if 2 in S[k]: continue
        m=max(G[k],key=lambda r:r['ratio'])['kap']; z=crude(o,k,np.log(m)) if k in o else None
        if z: q.append((z[0][0]/m,z[0][1],k,z[0][0],m,z[1][1])); print('   two lines only: (%.4g,%.3g), maximum at kappa=%.3f: coldest common kappa %.3f, %d partner(s), largest |defect| there %.1e with (%.4g,%.3g); at any kappa %.1e with (%.4g,%.3g) at %.3f'%(*k,m,z[0][0],z[2],z[0][1],*z[0][2],z[1][1],*z[1][2],z[1][0]))
        else: print('   two lines only: (%.4g,%.3g), maximum at kappa=%.3f: no partner'%(*k,m))
    n=sum(2 not in S[k] for k in S); u=[z for z in q if z[0]<1.03]; v=[z for z in q if z[0]>=1.03]
    print('SUM two lines only, %s: of %d lines that the other tests do not follow to the maximum %d are followed to within 3 %% in kappa; no partner for %d; hotter, kappa reached (kappa of the largest S/S*): %s; largest |defect| at the coldest common kappa %.1e at (%.4g,%.3g), at any kappa %.1e'%(name,n,len(u),n-len(q),' '.join('(%.4g,%.3g):%.3f(%.3f)'%(*z[2],z[3],z[4]) for z in v) or '-',*max((z[1],*z[2]) for z in q),max(z[5] for z in q)))
    print()
LIM=2e-3; T63={3.5,2.8,2.4,2.0,1.7,1.5,1.4,1.3,1.2,1.15,1.1,1.07,1.05,1.03,1.02}            # T63: lines of the table of Sec. 6.3
def dirs(P,t,x):
    """directions in (ln kappa, ln(Omega1-1), Omega2) of run t at the point x (two at a corner)"""
    X,lg=th.legs(P[t]); o=[]
    for a,b in lg:
        d=X[b]-X[a]; n=np.linalg.norm(d)
        if n<1e-9: continue
        s=np.clip((x-X[a])@d/n**2,0,1); o.append((np.abs(X[a]+s*d-x).max(),d/n))
    m=min(z[0] for z in o); return [z[1] for z in o if z[0]<m+2e-5]
if __name__=='__main__':
    R,LR=t6.ring_rows(); T,LS=t6.sat_rows(); lim=LIM; pairs={}
    for name,Q in (('rings',R),('black Saturns in equilibrium',T)):
        o=lines([r for t in Q for r in Q[t]]); A=[]
        for which,lab in ((1,'Omega1 varies'),(2,'Omega2 varies')):
            print('%s, %s: pair of lines (Omega1,Omega2): kappa range of the test; defect of Phi / interp. at the coldest common kappa; largest |defect|; number of kappa (not used)'%(name,lab))
            W=test(o,which,strings() if name=='rings' else {}); pairs.setdefault(name,[]).extend(W)
            for a,b,q in W:
                u=[z for z in q if z[2]<lim]; A+=[(abs(z[1]),z[2],a,b,z[0]) for z in u]
                print('   (%.3g,%.3g)-(%.3g,%.3g): '%(*a,*b)+('kappa=%.3f-%.3f; %+.1e / %.0e; %.1e; %d (%d)'%(u[0][0],u[-1][0],u[0][1],u[0][2],max(abs(z[1]) for z in u),len(u),len(q)-len(u)) if u else 'too far apart (%d)'%len(q)))
        for lab,c in (('Omega1 varies',lambda x:x[2][1]==x[3][1]),('Omega2 varies',lambda x:x[2][0]==x[3][0]),('Omega1 varies, both Omega1<1.11, Omega2>1.05 (cold lines)',lambda x:x[2][1]==x[3][1]>1.05 and x[3][0]<1.11)):
            B=[x for x in A if c(x)]
            if B: d=np.array([x[0] for x in B]); w=max(B); print('SUM %s, %s: %d tests, |defect| median %.1e, 90 %% below %.1e, largest %.1e at (%.3g,%.3g)-(%.3g,%.3g), kappa=%.3f'%(name,lab,len(d),np.median(d),np.quantile(d,.9),d.max(),*w[2],*w[3],w[4]))
        V=[z for a,b,q in pairs[name] for z in q if z[2]>=lim]; print('SUM %s: %d comparisons with interp. > %.0e are not counted; largest |defect| there %.1e'%(name,len(V),lim,max(abs(z[1]) for z in V)) if V else 'SUM %s: no comparison left out'%name); print()
    have=lambda tags:[t for t in tags if os.path.exists(os.path.join(th.data,t+'.jsonl'))]
    P=paths(have(t6.S1+t6.COLD+t6.DS),kmax=1e-3,xmax=t6.XC); table('rings',R,{t:P[t] for t in P if t in R},ROOTS,pairs['rings']); PS=paths(have(t6.SAT+t6.SDS),kmax=1e-3,xmax=t6.XC)
    table('black Saturns in equilibrium',T,{t:PS[t] for t in PS if t in T},('S11',),pairs['black Saturns in equilibrium'])
    for lab,Z,N in (('rings with one spin',[z for z in LR if z[4]==0],P),('rings with two spins',[z for z in LR if z[4]!=0],P),('Saturns',LS,PS)):
        K=[max((max(np.abs(a)) for a in dirs(N,z[0],x) for b in dirs(N,z[1],x) if abs(abs(a@b)-1)<1e-6),default=0.) for z in Z for x in [np.array([np.log(z[2]),np.log(z[3]-1),z[4]])]]
        print('SUM loops, %s: in %d of %d the two runs follow the same line where they meet (overlap: tests only the function integrated along this line)'%(lab,sum(k>0 for k in K),len(Z)))
    from gg_entropy import sstar_d                                                            # effect of an error of Phi on S/S*_K at fixed (S,J1,J2): d ln S*_K/d ln Phi = Phi dS*_K/dE / S*_K
    for name,Q in (('rings',R),('black Saturns in equilibrium',T)):
        w=[]
        for r in (r for t in Q for r in Q[t]): h=1e-3*abs(r['Phi']); a,b=(sstar_d(r['delta']+s*h,r['J1'],r['J2']) for s in (1,-1)); w.append(float(np.squeeze(r['Phi']*(a-b)/(2*h)/r['Sst'])))
        print('SUM effect, %s: d ln(S*)/d ln(Phi) at fixed S, J1, J2 between %.3f and %.3f (all %d solutions)'%(name,min(w),max(w),len(w)))
