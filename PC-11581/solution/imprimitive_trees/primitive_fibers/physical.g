# Recover all four side matrices in the plane before checking the fine transplantation.
P:=[(1,2)(3,6),(1,3)(5,4),(1,5)(2,7)];;
L:=[(1,5)(3,4),(1,2)(5,7),(1,3)(2,6)];;
small:=[[1,0,0,1,0,1,1],[0,0,1,0,1,-1,-1],[0,1,0,-1,1,-1,0],[1,0,-1,1,-1,0,0],
        [0,1,1,-1,0,0,-1],[1,-1,-1,0,0,1,0],[1,-1,0,0,-1,0,1]];;
MacroReflect:=function(z,c)
    if c=1 then return ComplexConjugate(z);fi;
    if c=2 then return E(3)*ComplexConjugate(z);fi;
    return 2*E(12)-E(6)*ComplexConjugate(z);
end;;
Records:=function(donor,b)
    local words,queue,i,j,c,z,q,sector,smallTile,tiles,f0,f1,k,table,sides,seams,mats,pair,expected,ends,all;
    words:=List([1..7],i->fail);words[1]:=[];queue:=[1];
    for i in queue do for c in [1..3] do
        j:=i^donor[c];if words[j]=fail then words[j]:=Concatenation(words[i],[c]);Add(queue,j);fi;
    od;od;
    z:=E(12*b);q:=2/(z+ComplexConjugate(z));
    smallTile:=[q/4,q,z^2*q,z^2*q/4];
    tiles:=[];
    for j in [0..b-1] do
        if j mod 2=0 then sector:=z^(2*j)*smallTile;
        else sector:=z^(2*j+2)*List(smallTile,ComplexConjugate);fi;
        for i in [1..7] do
            f0:=sector;
            for c in Reversed(words[i]) do f0:=List(f0,v->MacroReflect(v,c));od;
            Add(tiles,f0);
        od;
    od;
    sides:=[[1,2],[3,4],[2,3],[1,4]];
    all:=List(sides,ij->List(tiles,t->Set(t{ij})));
    for pair in Combinations([1..4],2) do
        if Intersection(all[pair[1]],all[pair[2]])<>[] then Error("different physical ports meet");fi;
    od;
    mats:=[];seams:=0;
    for c in [1..4] do
        table:=-IdentityMat(7*b);
        for i in [1..7*b] do
            ends:=Filtered([i+1..7*b],j->all[c][i]=all[c][j]);
            if Length(ends)>1 then Error("overlapping physical halves");fi;
            for j in ends do
                if table[i][i]<>-1 or table[j][j]<>-1 then Error("nonmanifold seam");fi;
                table[i][j]:=1;table[j][i]:=1;table[i][i]:=0;table[j][j]:=0;seams:=seams+1;
            od;
        od;Add(mats,table);
    od;
    if seams<>7*b-1 then Error("wrong physical contacts");fi;
    return mats;
end;;
for b in [3,5,7] do
    a:=Records(P,b);v:=Records(L,b);T:=KroneckerProduct(IdentityMat(b),small);
    if ForAny([1..4],i->T*a[i]<>v[i]*T) or DeterminantMat(T)<>(-32)^b then Error("signed maps");fi;
    Print("physical fine tiles ",7*b," seams ",7*b-1," signed determinant ",DeterminantMat(T),"\n");
od;
QUIT;
