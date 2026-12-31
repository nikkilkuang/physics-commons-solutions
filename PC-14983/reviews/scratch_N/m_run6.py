# rank of the nine gaps at a point of T' for NON-integrable fields (terms of weighted degree 4 added), Prop. 3
import sys
src=open('reviews/scratch_N/m_run2b.py').read().split('def track(')[0]
for l,rp,seed in (('2.0,1.0,2.2','0.01','1'),('2.0,1.0,2.2','0.0','1'),('3.0,1.0,4.0','0.01','1'),('2.4,1.0,1.9','0.01','2')):
    sys.argv=['x',rp,'8',l,'',seed]
    ns={'__name__':'y'}
    try: exec(compile(src.replace("[float(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else []","[]"),'m','exec'),ns)
    except Exception as ex: print(l,rp,seed,'failed',type(ex),ex); continue
    np,b,aT,F=ns['np'],ns['b'],ns['aT'],ns['F']
    F.set(aT); g=np.abs(b(aT)).max(); lam={n:float(F.lam(n)) for n in F.sad}
    # integrability test: the product of all six exponents along ... f_1 etc. equals 1 for the integrable field
    pr=[lam['I']*lam['S1']*lam['M'],lam['Ip']*lam['I']*lam['S1'],lam['I']*lam['S2']*lam['Ip'],lam['Ip']*lam['Mp']*lam['S2']]
    out=[]
    for h in (1e-6,1e-7):
        J=np.array([(b(aT+h*np.eye(9)[k])-b(aT-h*np.eye(9)[k]))/(2*h) for k in range(9)]).T
        sv=np.linalg.svd(J/np.abs(J).max(axis=0))[1]; out.append(sv[-1])
    print(f'l={l} rpert={rp} seed={seed}: max gap {g:.1e}; products of exponents over the four triangles',np.round(pr,4),'; smallest scaled singular value',np.round(out,5))
