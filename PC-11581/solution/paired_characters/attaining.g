Run:=function(t)
 local i,s,j,p,q,r,u,g,bl,hom,n,m,fp,z;
 i:=function(w,s,j) return 16*w+8*s+(j mod 8)+1;end;
 p:=[1..64];q:=[1..64];r:=[1..64];
 for u in [0..3] do for s in [0,1] do for j in [0..7] do
    p[i(u,s,j)]:=i(u,1-s,j);q[i(u,s,j)]:=i(u,1-s,j+(-1)^s);
 od;od;od;
 r:=PermList(r)*(i(0,0,0),i(1,0,0))*(i(2,0,0),i(3,0,0))*(i(0,0,t),i(2,0,t));
 g:=Group(PermList(p),PermList(q),r);
 bl:=List([1..32],k->[k,k+32]);
 hom:=ActionHomomorphism(g,bl,OnSets);n:=Kernel(hom);
 fp:=List(bl,b->List(GeneratorsOfGroup(n),h->b[1]^h=b[2]));
 Print("rotation ",t," group ",Size(g)," pair kernel ",Size(n)," pair-character multiplicities ",
       Collected(List(Collected(fp),Last)),"\n");
end;;
Run(3);Run(5);QUIT;
