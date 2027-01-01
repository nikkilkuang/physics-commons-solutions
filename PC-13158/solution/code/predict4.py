"""Predictions of the reference fit for sizes that have not been computed yet, and their later comparison with the data.
usage: predict4.py predict <file> xi,xi,...  (diagonal N=22, row L=22,24, as far as they do not exist in the data; dummy entries get weight 1e-12)
       predict4.py compare <file>            (pulls, once the data exist; the fit is not repeated: data are evaluated at the stored T_c of the prediction)
For comparison every prediction is accompanied by a polynomial in 1/size through the last six sizes (no theory)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,time
from at4 import *
from record4 import from_result
NEW={'diag':(22,),'row':(22,24)}; GEO=(('diag','N','lnq0',DIA),('row','L','lnL0',ROW))
def dummy(X,xi,n,size,lnk):
    m=max(k for k in sizes(X,xi) if k<n); X[(xi,n)]={t:{**d,size:n,lnk:d[lnk]*n/m} for t,d in X[(xi,m)].items()}
def value(D,X,xi,g,n,k,T,f0):
    """the number that enters the fit at temperature T: level or K*(f-f0)"""
    if k=='c': return (12 if g=='diag' else 6)*n*n/np.pi*(float(fval(D,xi,X[(xi,n)],g,T)[0])-f0)
    return float(val(X[(xi,n)],(DIA if g=='diag' else ROW)[k],T)[0])
def poly(D,X,xi,g,n,k,T,f0):
    ns=[m for m in sizes(X,xi) if m<=20][-6:]; y=[value(D,X,xi,g,m,k,T,f0)/(m*m if k=='c' else 1) for m in ns]; return float(np.polyval(np.polyfit([1/m-1/20 for m in ns],y,5),1/n-1/20))*(n*n if k=='c' else 1)
if __name__=='__main__':
    D=load_diag(); R=load_row(); XX={'diag':D,'row':R}
    if sys.argv[1]=='predict':
        out=dict(time=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),pred=[])
        for xi in map(float,sys.argv[3].split(',')):
            r=json.load(open(os.path.join(DATA,f'record4/xi_{xi:g}.json')))['ref']; S=dict(START); S[xi]=from_result(r); new=[(g,n) for g in NEW for n in NEW[g] if (xi,n) not in XX[g]]
            for g,s,l,_ in GEO:
                for n in NEW[g]:
                    if (g,n) in new: dummy(XX[g],xi,n,s,l)
            q=fit(D,R,xi,start=S,ghost=lambda g,n:(g,n) in new); T=q['Tc']; f0=float(fval(D,xi,D[(xi,min(n for n in sizes(D,xi) if n*R2>=14))],'diag',T)[0])
            rows=[(*t,value(D,XX[t[0]],xi,*t,T,f0)-rs,er,poly(D,XX[t[0]],xi,*t,T,f0)) for t,rs,er in q['ghost']]; out['pred'].append(dict(xi=xi,Tc=T,f0=f0,conv=q['conv'],rows=rows)); print(xi,'Tc',T,'conv',q['conv'],' '.join(f'{g}{n}{k}={a:.7f}({e*1e7:.0f})' for g,n,k,a,e,_ in rows),flush=True)
        json.dump(out,open(sys.argv[2],'w'),indent=0)
    else:
        P=json.load(open(sys.argv[2])); print('predictions of',P['time'],'; pull of the reference fit (data - prediction in 1e-7; same for the polynomial in 1/size)'); al=[];po=[]
        for p in P['pred']:
            t=[]
            for g,n,k,a,e,b in p['rows']:
                if (p['xi'],n) not in XX[g]: continue
                v=value(D,XX[g],p['xi'],g,n,k,p['Tc'],p['f0']); t.append((g,n,k,(v-a)/e,(v-a)*1e7,(v-b)*1e7))
            for s in sorted({q[:2] for q in t}): print(f"xi={p['xi']:<4} {s[0]:4} {s[1]}",' '.join(f'{k}:{u:+.2f} ({d:+.1f}; {b:+.1f})' for g,n,k,u,d,b in t if (g,n)==s))
            al+=[(q[3],q[4],q[5],q[1]) for q in t]
        if al: a=np.array(al); print(len(al),'numbers: rms pull %.2f, largest %.2f; rms difference %.1e (theory), %.1e (polynomial)'%(np.sqrt(np.mean(a[:,0]**2)),a[np.argmax(abs(a[:,0])),0],1e-7*np.sqrt(np.mean(a[:,1]**2)),1e-7*np.sqrt(np.mean(a[:,2]**2))))
