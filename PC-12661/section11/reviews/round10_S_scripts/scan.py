from fe import solve
for arcs in [(4,4,4),(1,5,6),(2,4,6),(1,6,5),(2,5,5),(3,6,3),(1,8,3),(1,3,8),(1,9,2),(1,2,9),(3,3,6),(2,8,2),(2,2,8)]:
    R,u,v,c,zr,near,en,_=solve(0.0,1,480,ratio=1.02,Ns1=3,Ns2=3,Ns3=50,arcs=arcs)
    print(arcs,[round(x*R/1.02,3) for x in zr],"near:",[round(x*R/1.02,3) for x in near],"en %.3f"%en)
