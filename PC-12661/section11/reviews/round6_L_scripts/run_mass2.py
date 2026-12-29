import sys,time,mass2
g=(140,560,60)
for a in sys.argv[1:]:
    n,t,L,N,Mc=a.split(":"); t0=time.time(); mass2.go(int(n),float(t),int(L),int(N),int(Mc),grid=g); print("   %.0f s"%(time.time()-t0),flush=True)
