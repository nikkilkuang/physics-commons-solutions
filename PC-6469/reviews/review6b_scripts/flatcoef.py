"""test 7 of 6.2 with own flat ring: (S/S_flat-1)*O1^2 and (J/J_flat-1)*O1^2 for all one-spin rings with 1/O1^2<=0.16; exact limits S/S* of the flat ring"""
import sys,json; sys.path.insert(0,'reviews/review6b_scripts'); sys.argv=['x','scratch/review6/solution/data']; from own import *
A=[dict(r,t=t) for t,L in json.load(open('scratch/r6b/rings_own.json')).items() for r in L if r['z']<.01 and r['O2']==0]
v=[]
for r in A:
    e=1/r['O1']**2
    if e<=.16: s,j=flatring(r['kap']/r['O1']); v.append((e,r['kap']/r['O1'],(r['S']*r['O1']**3/s-1)/e,(r['J1']*r['O1']**3/j-1)/e))
v=np.array(v); print(len(v),'e %.3f-%.3f w %.2f-%.2f cS %.2f-%.2f cJ %.2f-%.2f'%(v[:,0].min(),v[:,0].max(),v[:,1].min(),v[:,1].max(),v[:,2].min(),v[:,2].max(),v[:,3].min(),v[:,3].max()))
# flat ring: S*_K for small E at J << E: S*=static hole entropy of mass M: S=pi^2/2 * (8M/3pi)^(3/2)
best=max((S/(pi**2/2*(8*1.5*(w*S/(2*pi)+J)/(3*pi))**1.5),w) for w in np.linspace(.3,3,2701) for S,J in [flatring(w)]); print('flat ring: largest S/S* %.4f at kappa/Omega %.4f'%best)
