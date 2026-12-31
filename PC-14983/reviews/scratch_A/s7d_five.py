# the five label changes bounded<->inf of s7_table without close approach: redo them with a 20 times longer integration
import sys; sys.path.insert(0,'reviews/scratch_A')
from flow import *
import s7_table as T
pert=np.zeros(1)
def lab(sep,c,l,e,smax,Nb=20.0):
    d=index_ok(c,l,e); G,H,S,ro,si=d; X,Y=start(*sep,c,l,e,d); out=np.zeros((400000,2))
    code,Xe,Ye,m=integrate(X,Y,G,H,S,pert,1,Nb,smax,1e-9,True,out); tr=out[:m]
    L=np.sum(np.hypot(*np.diff(tr,axis=0).T)); 
    wind=0
    return code,L,tr
import re
src=open('reviews/scratch_A/s7_table.py').read()
for seed,sep in ((1138,('q','L',2)),(1734,('q','R',1)),(2073,('p','R',1))):
    # repeat the search of job(seed) for this separatrix, but keep the end point of the bisection for 'noclose' cases
    s2=src.replace("res.append(('noclose',seed,sep,float(rm),la,lb))","res.append(('noclose',seed,sep,float(rm),la,lb,e,c,l,par(hi)))")
    ns={}; exec(s2.split("if __name__=='__main__':")[0],ns)
    for r in ns['job'](seed):
        if r[0]!='noclose' or r[2]!=sep or 'inf?' in (r[4],r[5]): continue
        e,c,l,ehi=r[6],r[7],r[8],r[9]
        for nm,ee in (('lo',e),('hi',ehi)):
            for smax in (1000.0,20000.0):
                code,L,tr=lab(sep,c,l,ee,smax)
                j=len(tr)-1
                sg=np.sign(tr[:,1]-0.05); 
                print(seed,sep,nm,'smax',smax,'code',code,'length %.1f'%L,'end',np.round(tr[-1],3),'points',len(tr),'max N along the path %.2f'%np.max((tr[:,0]**4+tr[:,1]**2)**0.25))
        print('   |e_hi-e_lo|=%.1e'%np.max(np.abs(e-ehi)),'c',np.round(c,3),'l',np.round(l,3),'e',np.round(e,4))
        break
