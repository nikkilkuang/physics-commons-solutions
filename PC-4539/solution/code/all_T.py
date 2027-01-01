"""Every temperature from finitely many (solution.md 5.5).  c(T)=log rho~(0+;T)=s*_N(T)-log T.  Exact inequalities at fixed N:
  (F2)            c(T) >= -log[T(1-e^{-1/T})]
  (3.2a), T<T2:   c(T) >= c(T2)+log eta(T2)-log eta(T),   eta(T)=T(e^{1/T}-1)   (T2=inf: eta=1)
  (3.2a), T>T1:   c(T) >= c(T1)-(1/T1-1/T)-log(T/T1)
With the simulated c(T_i) they bound c(T) from below for all T.  The jump of k_N at s*_N needs c(T) > log rho_loc (independent of T).
usage: all_T.py [L ...]"""
import sys,numpy as np, make_tables as mt, gap_table as gt
Ls=[int(x) for x in sys.argv[1:]] or [8,12,16,20,24,32]; S=mt.load(*mt.SC); loc=gt.loc() if hasattr(gt,'loc') else {}
eta=lambda T:T*np.expm1(1/T); G=np.geomspace(.02,1e4,40001)
def bound(L):
    b=-np.log(G*(-np.expm1(-1/G))); src=np.zeros(len(G)); used=[]
    for T in mt.Ts(S):
        if T is not None and T<.3: continue
        q=mt.best(S,T,L,0)
        if not q: continue
        c=q['l']-2*q['e']; used.append(T); lo=np.full(len(G),-9.)
        if T is None: lo=c-np.log(eta(G))
        else: m=G<=T; lo[m]=c+np.log(eta(T))-np.log(eta(G[m])); m=~m; lo[m]=c-(1/T-1/G[m])-np.log(G[m]/T)
        b=np.maximum(b,lo)
    return b,used
if __name__=='__main__':
    print('| L | simulated T | smallest lower bound of log ρ̃(0⁺;T) over all T > 0 | at T | log ρ̃_loc | margin |'); print('|---|---|---|---|---|---|')
    for L in Ls:
        b,u=bound(L); i=b.argmin(); l=loc.get(L); print('| %d | %s | %.3f | %.2f | %s | %s |'%(L,', '.join(mt.f(T) for T in u),b[i],G[i],'%.3f(%.0f)'%(l['x'],max(1,1e3*l['ex'])) if l else '','%.3f'%(b[i]-l['x']) if l else ''))
