# Kernel and orbit counts from independent permutation groups.
TreeRows:=function(b,edges)
    local r,e;
    r:=List([1..3],j->[1..b]);
    for e in edges do r[e[3]][e[1]]:=e[2];r[e[3]][e[2]]:=e[1];od;
    return r;
end;;
FinePerms:=function(base,d,ports)
    local b,c,j,i,e,rows,v;
    b:=Length(base[1]);rows:=[];
    for c in [1..3] do
        v:=[];
        for j in [1..b] do
            e:=First(ports,t->t[1]=j and t[2]=c);
            for i in [1..d] do
                if e=fail then Add(v,(base[c][j]-1)*d+i);
                else Add(v,(j-1)*d+i^e[3]);fi;
            od;
        od;
        Add(rows,PermList(v));
    od;
    return rows;
end;;
Types:=function(perms,b,d)
    local g,bl,bh,n,r,i,j,stab,types,t,k,rank,ans;
    g:=Group(perms);bl:=List([1..b],j->[(j-1)*d+1..j*d]);
    bh:=ActionHomomorphism(g,bl,OnSets,"surjective");n:=Kernel(bh);
    if ForAny(bl,v->not IsTransitive(n,v)) then Error("fiber not transitive");fi;
    rank:=Length(Orbits(Stabilizer(n,1),bl[1]));types:=[];
    for i in [1..b] do
        if ForAll(types,j->Length(Orbits(Stabilizer(n,bl[j][1]),bl[i]))<>rank) then Add(types,i);fi;
    od;
    t:=Length(types);k:=b/t;
    return [Size(Image(bh)),Size(Action(n,bl[1])),t,k];
end;;
cases:=[[3,[[1,2,2],[2,3,1]]],[4,[[1,2,1],[2,3,2],[3,4,1]]],
        [4,[[1,2,1],[1,3,2],[1,4,3]]],[5,[[1,2,1],[2,3,2],[3,4,1],[4,5,2]]],
        [5,[[1,2,1],[1,3,2],[1,4,3],[2,5,2]]]];;
tally:=[];;
for case in cases do
    b:=case[1];base:=TreeRows(b,case[2]);slots:=[];
    for c in [1..3] do for j in [1..b] do if base[c][j]=j then Add(slots,[j,c]);fi;od;od;
    for d in [3,5] do
        s:=PermList(List([0..d-1],x->((-x) mod d)+1));t:=PermList(List([0..d-1],x->((1-x) mod d)+1));
        for pair in Combinations(slots,2) do
            ports:=[Concatenation(pair[1],[s]),Concatenation(pair[2],[t])];
            row:=Types(FinePerms(base,d,ports),b,d);
            Add(tally,Concatenation([d],row{[2..4]}));
        od;
    od;
od;
Print("small affine lifts ",Length(tally)," distribution ",Collected(tally),"\n");
P0:=[(1,2)(3,6),(1,3)(5,4),(1,5)(2,7)];;P1:=[(1,5)(3,4),(1,2)(5,7),(1,3)(2,6)];;
for b in [3,5,7,11] do
    base:=TreeRows(b,List([1..b-1],i->[i,i+1,(i mod 2)+1]));
    pp:=[];
    for donor in [P0,P1] do
        Add(pp,FinePerms(base,7,[[1,1,donor[1]],[b,2,donor[2]],[(b+1)/2,3,donor[3]]]));
    od;
    mixed:=Group(List([1..3],c->PermList(Concatenation(List([1..7*b],i->i^pp[1][c]),
                                                        List([1..7*b],i->7*b+i^pp[2][c])))));
    stab:=Stabilizer(mixed,1);stab2:=Stabilizer(mixed,7*b+1);
    dims:=[Length(Orbits(stab,[1..7*b])),Length(Orbits(stab,[7*b+1..14*b])),Length(Orbits(stab2,[7*b+1..14*b]))];
    if ForAny(Orbits(stab,[7*b+1..14*b]),a->Length(a)=1) or Length(Set(dims))<>1 then Error("wrong Fano pair");fi;
    info:=List(pp,rows->Types(rows,b,7));
    if info[1]<>info[2] then Error("different kernel data");fi;
    Print("Fano sectors ",b," core data ",info[1]," orbitals ",dims,"\n");
od;
# Equitable relative incidence of the only ambiguous primitive tree models.
if LoadPackage("transgrp")<>true then QUIT_GAP(1);fi;
for md in [[7,5],[13,7],[15,72]] do
    d:=md[1];g:=TransitiveGroup(d,md[2]);costs:=Set(List(Filtered(ConjugacyClasses(g),a->Order(Representative(a))=2),a->NrMovedPoints(Representative(a))/2));
    totals:=[0];for i in [1..d] do UniteSet(totals,Filtered(Concatenation(List(totals,y->List(costs,x->x+y))),s->2*s<=d-1));od;
    if (d-1)/2 in totals then Error("balanced cost unexpectedly possible");fi;
    Print("degree ",d," involution costs ",costs," attainable half budgets ",totals,"\n");
od;
QUIT;
