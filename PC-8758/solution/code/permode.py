#!/usr/bin/env python3
"""mode-by-mode extrapolation without any global correction model: for every orbit n and model m separately ln P_n(L) = 2 alpha_n ln(L/16) + s + e (16/L)^w, w = 2-2/d (or given), sizes with k<=kmax.
 Combination of the alpha_n with their full covariance; chi2 tests whether all modes give one alpha. usage: permode.py D models kmax Lmin [w] [L-list]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); w=float(sys.argv[5]) if len(sys.argv)>5 and float(sys.argv[5])>0 else 2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]; SZ=[int(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [8,12,16,24,32,48,64,96,128,192]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); G={}
for r in R: G.setdefault((r[0][0],r[2]),[]).append(r)
G={g:v for g,v in G.items() if len(v)>=3}; keys=sorted(G,key=lambda g:(X.n2[g[1]],g[1],g[0])); al=[];er=[];co=[]
for g in keys:
    v=G[g]; L=np.array([r[0][1] for r in v],float); y=np.array([X.y[r[0]][r[1]] for r in v]); e=np.array([X.e[r[0]][r[1]] for r in v]); A=np.array([2*np.log(L/16),np.ones_like(L),(16/L)**w]).T/e[:,None]; C=np.linalg.inv(A.T@A); h=C@A.T/e; p=h@y; chi=(((y-(A*e[:,None])@p)/e)**2).sum(); al.append(p[0]); er.append(np.sqrt(C[0,0])); co.append((h[0],v,chi,len(L)-3,p[2]))
n=len(keys); S=np.zeros((n,n))
for a in range(n):
    for b in range(a+1):
        if keys[a][0]!=keys[b][0]: continue
        s=0
        for i,ra in enumerate(co[a][1]):
            for j,rb in enumerate(co[b][1]):
                if ra[0]==rb[0]: s+=co[a][0][i]*co[b][0][j]*X.rho[ra[2],rb[2]]*X.e[ra[0]][ra[1]]*X.e[rb[0]][rb[1]]
        S[a,b]=S[b,a]=s
print('| n | K4 | model | sizes | alpha_n | e_n | chi2/ndf |'); print('|---|---|---|---|---|---|---|')
for g,a,e,c in zip(keys,al,er,co):
    if e<0.06: print(f"| {''.join(map(str,X.orbs[g[1]]))} | {X.K4[g[1]]:+.3f} | m={g[0]} | {min(r[0][1] for r in c[1])}-{max(r[0][1] for r in c[1])} | {a:.4f}({e:.4f}) | {c[4]:+.3f} | {c[2]:.1f}/{c[3]} |")
def comb(sel,lab):
    if len(sel)<2: return
    ix=np.array(sel); a=np.array(al)[ix]; Q=S[np.ix_(ix,ix)]; d=np.sqrt(np.diag(Q)); ev,U=np.linalg.eigh(Q/np.outer(d,d)); Qi=np.linalg.inv((U*np.maximum(ev,.05))@U.T*np.outer(d,d)); o=np.ones(len(ix)); v=1/(o@Qi@o); m=v*(o@Qi@a); print(f'{lab}: alpha = {m:.4f} +- {np.sqrt(v):.4f}, chi2/ndf = {(a-m)@Qi@(a-m):.1f}/{len(ix)-1}')
print(f'w={w:.3f}, k<={km}, L>={Lm}'); comb(range(n),'all modes, all models')
for m in ms: comb([i for i,g in enumerate(keys) if g[0]==m],f'model {m}')
comb([i for i,g in enumerate(keys) if X.K4[g[1]]>0.02],'modes with K4 > 0.02'); comb([i for i,g in enumerate(keys) if X.K4[g[1]]<-0.02],'modes with K4 < -0.02')
