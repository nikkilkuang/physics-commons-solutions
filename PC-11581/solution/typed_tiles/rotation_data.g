if LoadPackage("transgrp")<>true then QUIT_GAP(1);fi;
SizeScreen([4096,100]);;
# MODELSFILE and OUTDIR are set by verify.py.
Read(MODELSFILE);
ExportRotations:=function(row)
    local n,i,t,g,reps,fixed,actions,h,rep,act,chk,inv,cyclic,relevant,r,m,
          gens,models,proof,stream,p,x,ss,allmax,maxima,c,ms,missing,om,b;
    n:=row[1];i:=row[2];t:=row[3];
    g:=TransitiveGroup(n,i);gens:=GeneratorsOfGroup(g);
    reps:=List(ConjugacyClasses(g),Representative);
    fixed:=List(reps,z->n-NrMovedPoints(z));actions:=[];
    for h in Filtered(LowIndexSubgroups(g,n),h->Index(g,h)=n) do
        act:=ActionHomomorphism(g,RightCosets(g,h),OnRight);
        chk:=List(reps,z->n-NrMovedPoints(Image(act,z)));
        if chk=fixed then Add(actions,act);fi;
    od;
    if Length(actions)<>t then Error("wrong equal-character multiplicity",row);fi;
    models:=Concatenation(OUTDIR,"/actions-",String(n),"-",String(i),".txt");
    stream:=OutputTextFile(models,false);SetPrintFormattingStatus(stream,false);
    PrintTo(stream,i," ",Size(g)," ",t," ",Length(gens)," ",n,"\n");
    for act in actions do for x in gens do
        p:=Image(act,x);for b in [1..n] do PrintTo(stream,b^p-1," ");od;
        PrintTo(stream,"\n");
    od;od;
    CloseStream(stream);
    inv:=Filtered(AsList(g),z->Order(z)=2);
    cyclic:=Filtered(reps,z->Order(z)>1 and Order(z)<n and n mod Order(z)=0 and
        ForAll(Set(FactorsInt(Order(z))),p->NrMovedPoints(z^(Order(z)/p))=n));
    relevant:=Filtered(cyclic,z->Size(Group(Concatenation([z],inv)))=Size(g));
    proof:=Concatenation(OUTDIR,"/clauses-",String(n),"-",String(i),".txt");
    stream:=OutputTextFile(proof,false);SetPrintFormattingStatus(stream,false);
    PrintTo(stream,n," ",i," ",t," ",Length(inv)," ",Length(cyclic)," ",Length(relevant),"\n");
    if not IsEmpty(relevant) then
        maxima:=MaximalSubgroupClassReps(g);
        allmax:=Concatenation(List(maxima,z->AsList(ConjugacyClassSubgroups(g,z))));
        for act in actions do for x in inv do
            p:=Image(act,x);for b in [1..n] do PrintTo(stream,b^p-1," ");od;
            PrintTo(stream,"\n");
        od;od;
        for r in relevant do
            ms:=Filtered(allmax,h->r in h);
            PrintTo(stream,Order(r)," ",Length(ms),"\n");
            for act in actions do
                p:=Image(act,r);for b in [1..n] do PrintTo(stream,b^p-1," ");od;
                PrintTo(stream,"\n");
            od;
            for h in ms do
                missing:=Filtered([1..Length(inv)],b->not inv[b] in h);
                if IsEmpty(missing) then Error("empty generator clause");fi;
                PrintTo(stream,Length(missing));
                for b in missing do PrintTo(stream," ",b-1);od;PrintTo(stream,"\n");
            od;
        od;
    fi;
    CloseStream(stream);
    Print(n,"T",i," ",Length(cyclic)," ",Length(relevant),"\n");
end;
for row in Cases do ExportRotations(row);od;
QUIT;
