"""new runs: first-law residuals of my net and the stored loops, agreement with other runs at common points, S/S* along the new lines"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from net_own import *
NEW=['K103f','K103l','K103m','K103o','K105k','K105l','K105m','K105n','A102d','A103d','T107b']
st=json.load(open(sys.argv[1]+'/rows_rings.json'))['loops']; print('stored loops with new runs:'); [print('  ',l[0],l[1],l[2:5],'%.1e rel %.1e'%(l[5],l[6])) for l in st if l[0] in NEW or l[1] in NEW]
R=fam(RING,SKIPRING); seeds=[(t,0,seed(R[t][0]),5e-3) for t in ('L15','L17','L19','L21','L23','L26','L30','L36','L45')]; Phi,res,un,neq,c,idx,ph=solve(R,seeds)
print('own link residuals with new runs:')
for t,u,k,p,d,s in res:
    if t in NEW or u in NEW:
        i=int(np.abs(np.array([x(r) for r in R[t]])-p).max(1).argmin()); print('   %s-%s %s (%.4f,%.4f,%.3f) rel %.1e'%(t,u,k,np.exp(p[0]),1+np.exp(p[1]),p[2],d/Phi[t][i]))
Q=json.load(open(OUT+'/rings_own.json'))
for t in NEW[:-1]:
    print(t,' '.join('(%.4f,%.3f) %.4f z%.0e k%.0e'%(r['kap'],r['O2'],r['ratio'],r['z'],r['kerr']) for r in Q.get(t,[])))
