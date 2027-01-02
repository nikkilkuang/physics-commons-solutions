# Use the library only for the primitive exceptional actions in the full-cycle list.
(function()
    local file, rows, target, d, ord, ids, g, reps, sy, stab, q, perm, i, config;
    if LoadPackage("transgrp")<>true then Error("TransGrp required");fi;
    file:="solution/imprimitive_trees/odd_half/models.txt";
    PrintTo(file,"");
    rows:=[[7,168],[13,5616],[15,20160],[11,660],[11,7920],[23,10200960]];
    for target in rows do
        d:=target[1];ord:=target[2];
        ids:=Filtered([1..NrTransitiveGroups(d)],i->Size(TransitiveGroup(d,i))=ord and IsPrimitive(TransitiveGroup(d,i),[1..d]));
        for i in ids do
            g:=TransitiveGroup(d,i);
            reps:=List(ConjugacyClasses(g),Representative);
            if not ForAny(reps,x->CycleLengths(x,[1..d])=[d]) then continue;fi;
            sy:=SylowSubgroup(g,2);stab:=Stabilizer(g,1);
            q:=AbelianInvariants(stab);
            Print("primitive ",d," ",i," order ",ord," Sylow2 ",Size(sy),
                  " involution costs ",List(Filtered(reps,x->Order(x)=2),x->NrMovedPoints(x)/2),
                  " stabilizer abelianization ",q,"\n");
            AppendTo(file,d," ",i," ",ord,"\n");
            for config in [GeneratorsOfGroup(g),GeneratorsOfGroup(sy)] do
                AppendTo(file,Length(config),"\n");
                for perm in config do AppendTo(file,JoinStringsWithSeparator(List([1..d],v->String(v^perm-1))," "),"\n");od;
            od;
        od;
    od;
end)();
QUIT;
