"""Own numerical rings with small thickness against the leading-order thin-ring formulas (Sec. 4.3 of solution.md).
For every stored singly spinning ring: E, J from the first law, then (R,eps) and S_lead from the leading-order formulas at the same (E,J).
usage: thin_own.py [eps_max]"""
import sys; from tables6 import *; from check_text_numbers import lead
if __name__=='__main__':
    em=float(sys.argv[1]) if len(sys.argv)>1 else .1; R,l=ring_rows(); A=[]
    for t in R:
        for r in R[t]:
            if r['O2']!=0: continue
            E=r['delta']+r['J1']
            try: Rr,e,S=lead(E,r['J1'])
            except ValueError: continue
            if e<=em: A.append((Rr,e,r['S']/S,(r['S']/S-1)/e,r['ratio'],r['kap'],r['O1'],r['J1']*8/ (8*r['delta']**2*16/(9*pi)) ,r['Phi']))
    A=np.array(A); print('%d own rings with eps<=%.2f: R %.3f..%.3f, eps %.4f..%.4f, largest S/S* %.3f'%(len(A),em,A[:,0].min(),A[:,0].max(),A[:,1].min(),A[:,1].max(),A[:,4].max()))
    print('|  R  | number | ε | S/S_lead | (S/S_lead−1)/ε | largest S/S* |')
    b=[0,.5,1,2,3,4,10]
    for lo,hi in zip(b,b[1:]):
        k=(A[:,0]>=lo)&(A[:,0]<hi)
        if k.any(): q=A[k]; print('| %.3f–%.3f | %d | %.3f–%.3f | %.3f–%.3f | %.2f–%.2f | %.3f |'%(q[:,0].min(),q[:,0].max(),k.sum(),q[:,1].min(),q[:,1].max(),q[:,2].min(),q[:,2].max(),q[:,3].min(),q[:,3].max(),q[:,4].max()))
