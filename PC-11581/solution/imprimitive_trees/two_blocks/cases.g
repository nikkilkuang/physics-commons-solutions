if LoadPackage("transgrp") <> true then QUIT_GAP(1); fi;
for triple in [[7,5,168],[11,5,660],[13,7,5616],[15,47,2520],[15,72,20160]] do
    n:=triple[1];; G:=TransitiveGroup(n,triple[2]);;
    if Size(G)<>triple[3] then Error("wrong transitive group"); fi;
    classes:=List(ConjugacyClasses(G), Representative);;
    hasCycle:=ForAny(classes,g->CycleLengths(g,[1..n])=[n]);;
    moves:=Set(List(Filtered(classes,g->Order(g)=2),g->NrMovedPoints(g)/2));;
    Print("small ",n," ",triple[2]," ",hasCycle," ",moves,"\n");
od;
for row in [[11,660],[11,7920],[23,10200960]] do
    n:=row[1];; ids:=Filtered([1..NrTransitiveGroups(n)],i->Size(TransitiveGroup(n,i))=row[2]);;
    if Length(ids)<>1 or not IsTransitive(Stabilizer(TransitiveGroup(n,ids[1]),1),[2..n]) then
        Error("unexpected exceptional action");
    fi;
    Print("exceptional ",n," ",ids[1]," ",row[2]," rank 2\n");
od;
QUIT;
