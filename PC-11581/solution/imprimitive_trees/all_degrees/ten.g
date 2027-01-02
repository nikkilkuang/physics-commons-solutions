(function()
    local file,g,i,d,cls,cost,inv3,h,a,s,t,order,ids,config,perm;
    if LoadPackage("transgrp")<>true then Error("TransGrp required");fi;
    d:=10;file:="solution/imprimitive_trees/all_degrees/ten-models.txt";PrintTo(file,"");
    for i in [1..NrTransitiveGroups(d)] do
        g:=TransitiveGroup(d,i);
        if not IsPrimitive(g,[1..d]) or Size(g)>=Factorial(d)/2 then continue;fi;
        cls:=List(ConjugacyClasses(g),Representative);
        if not ForAny(cls,x->CycleLengths(x,[1..d])=[d]) then continue;fi;
        cost:=Set(List(Filtered(cls,x->Order(x)=2),x->NrMovedPoints(x)/2));
        inv3:=Filtered(Elements(g),x->Order(x)=2 and NrMovedPoints(x)=6);
        if ForAny(cost,k->k<3) then Error("unexpected small cost");fi;
        h:=Group(Concatenation([()],inv3));
        if Size(h)>20 and ForAny(ConjugacyClasses(h),cl->CycleLengths(Representative(cl),[1..d])=[d]) then Error("check generation separately");fi;
        Print("degree 10 id ",i," order ",Size(g)," costs ",cost," cost-three involutions ",Length(inv3)," subgroup order ",Size(h)," subgroup has ten-cycle ",ForAny(ConjugacyClasses(h),cl->CycleLengths(Representative(cl),[1..d])=[d]),"\n");
        AppendTo(file,d," ",i," ",Size(g),"\n");config:=GeneratorsOfGroup(g);AppendTo(file,Length(config),"\n");
        for perm in config do AppendTo(file,JoinStringsWithSeparator(List([1..d],v->String(v^perm-1))," "),"\n");od;
    od;
end)();
QUIT;
