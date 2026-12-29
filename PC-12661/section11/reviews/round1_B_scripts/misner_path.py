import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/tmp/refB')
import numpy as np, misner_cross as M
w,Rf=0.03,4.1
print('--- m=240 fixed, T increasing: data fixed, f = T*(same profile)')
for T in [0.0,0.5,1.0,2.0,3.0,4.0,6.0,8.0]:
    d=M.run(240,w,Rf,T); print('T=%.1f critical points in r>R: %.3f  min|dZbar/dZ| on r=R %.4f  position |Z|/R: %s'%(T,d['W']/2,d['minH'],', '.join('%.4f'%abs(z) for z in d['cands']) or '-'),flush=True)
print('--- resolution, m=240, T=6')
for nper,nr,N1 in [(8,36,60),(12,48,60),(12,48,40),(20,48,60),(12,90,60),(24,90,60)]:
    d=M.run(240,w,Rf,6.0,nper=nper,nr=nr,N1=N1); print('nper=%d nr=%d N1=%d unknowns %d: critical points in r>R: %.3f, |Z|/R = %s, min|dZbar/dZ| on r=R %.4f'%(nper,nr,N1,d['n'],d['W']/2,', '.join('%.5f'%abs(z) for z in d['cands']),d['minH']),flush=True)
print('--- same with R = 5 R0, m=480')
d=M.run(480,w,5.0,7.0); print('R=5R0 T=7 m=480: critical points in r>R: %.3f |Z|/R %s'%(d['W']/2,['%.4f'%abs(z) for z in d['cands']]))
