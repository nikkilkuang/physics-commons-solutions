if LoadPackage("transgrp")<>true then QUIT_GAP(1);fi;
SizeScreen([4096,100]);;
if not IsBound(CASESFILE) then CASESFILE:="search/small_degree/candidates.g";fi;
if not IsBound(OUTDIR) then OUTDIR:="search/small_degree/geometry";fi;
Read(CASESFILE);
CheckCase:=function(row)
    local n,i,t,g,cls,reps,iv,ivgroup,degree,fixed,act,k,matched,inv,file,stream,h,x,s,a;
    n:=row[1];i:=row[2];t:=row[3];
    g:=TransitiveGroup(n,i);
    cls:=ConjugacyClasses(g);reps:=List(cls,Representative);
    iv:=Filtered(reps,x->Order(x)=2);
    ivgroup:=TrivialSubgroup(g);
    if Length(iv)>0 then ivgroup:=NormalClosure(g,Group(iv));fi;
    degree:=Filtered(LowIndexSubgroups(g,n),k->Index(g,k)=n);
    fixed:=List(reps,c->n-NrMovedPoints(c));
    matched:=[];
    for k in degree do
        act:=ActionHomomorphism(g,RightCosets(g,k),OnRight);
        if List(reps,c->n-NrMovedPoints(Image(act,c)))=fixed then Add(matched,act);fi;
    od;
    if Length(matched)<>t then Error("character count",row,Length(matched));fi;
    Print("action ",n,"T",i," order ",Size(g)," index subgroups ",Length(degree),
          " equal ",Length(matched)," involution subgroup ",Size(ivgroup),"\n");
    if Size(ivgroup)<>Size(g) then return;fi;
    inv:=Concatenation(List(Filtered(cls,c->Order(Representative(c))=2),AsList));
    file:=Concatenation(OUTDIR,"/gap-",String(n),"-",String(i),".txt");
    stream:=OutputTextFile(file,false);SetPrintFormattingStatus(stream,false);
    PrintTo(stream,Size(g)," ",i," ",n," ",t," ",Length(inv),"\n");
    for h in matched do
        for s in inv do
            a:=Image(h,s);for x in [1..n] do PrintTo(stream,x^a-1," ");od;PrintTo(stream,"\n");
        od;
    od;
    CloseStream(stream);
end;
for row in Cases do CheckCase(row);od;
QUIT;
