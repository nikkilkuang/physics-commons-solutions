import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/tmp/refB')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    src=open('/tmp/refB/misner_smooth.py').read().split("w,Rf=0.03,4.1")[0]
    exec(src)
w,Rf=0.03,4.1
for m,T,nper,nr in [tuple(float(v) for v in a.split(',')) for a in sys.argv[1:]]:
    q=M.run(int(m),w,Rf,T,nper=int(nper),nr=int(nr)); print('C^inf profile m=%d T=%.1f nper=%d nr=%d unknowns %d: critical points in r>R: %.3f, |Z|/R=%s, min|dZbar/dZ| on r=R %.4f (%.0fs)'%(m,T,nper,nr,q['n'],q['W']/2,', '.join('%.4f'%abs(z) for z in q['cands']) or '-',q['minH'],q['t']),flush=True)
