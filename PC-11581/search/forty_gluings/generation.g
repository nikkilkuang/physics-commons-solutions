# Inspect a family of equal-character actions in the single original group.
GenerationTest:=function(id,order,rows)
    local g,ab,center,classes,invol,sub;
    g:=Group(List(rows,PermList));
    if Size(g)<>order then Error("input order");fi;
    ab:=AbelianInvariants(g);
    if ForAny(ab,k->k<>2) then
        Print(id," ",order," abelian ",ab,"\n");
        return;
    fi;
    center:=Size(Center(g));
    if center>2 then
        Print(id," ",order," central ",center,"\n");
        return;
    fi;
    classes:=ConjugacyClasses(g);
    invol:=Filtered(List(classes,Representative),x->Order(x)=2);
    if IsEmpty(invol) then sub:=TrivialSubgroup(g);
    else sub:=NormalClosure(g,Group(invol));fi;
    if Size(sub)<order then
        Print(id," ",order," generated ",Size(sub),"\n");
    else
        Print(id," ",order," eligible ",center," ",
              Sum(Filtered(classes,c->Order(Representative(c))=2),Size),"\n");
    fi;
end;
