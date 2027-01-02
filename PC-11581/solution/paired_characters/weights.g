Census:=function(k)
    local n,i,g,cs,el,zs,z,sub,data,h,normal,chi,word,odd,types,values,j,f,count,best,triple,sizes,root,bi;
    n:=2*k; best:=0;sizes:=[];count:=0;
    for i in [1..NrTransitiveGroups(n)] do
        g:=TransitiveGroup(n,i);
        zs:=Filtered(AsList(Centre(g)),x->Order(x)=2);
        if Length(zs)=0 then continue;fi;
        cs:=ConjugacyClasses(g);el:=List(cs,Representative);
        sub:=List(ConjugacyClassesSubgroups(g),Representative);
        sub:=Filtered(sub,h->Index(g,h)=n and IsTrivial(Core(g,h)));
        for z in zs do
            types:=[];data:=[];
            for h in sub do
                if z in h then continue;fi;
                chi:=List(el,u->Number(RightCosets(g,h),c->c*u=c));
                odd:=List([1..Length(el)],j->(chi[j]-chi[PositionProperty(cs,c->el[j]*z in c)])/2);
                j:=Position(types,odd);
                if j=fail then Add(types,odd);Add(data,[]);j:=Length(types);fi;
                Add(data[j],h);
            od;
            for f in data do
                count:=count+1;Add(sizes,Length(f));best:=Maximum(best,Length(f));
                if Length(f)>=3 then
                    # Same abstract group can have several catalogue actions.
                    # Report only families containing the distinguished point action.
                    if ForAny(f,h->IsConjugate(g,Stabilizer(g,1),h)) then
                        Print("multiple ",k," catalogue ",i," order ",Size(g)," central ",z,
                              " classes ",Length(f),"\n");
                    fi;
                fi;
            od;
        od;
    od;
    Print("dimension ",k," odd-character buckets ",count," by sizes ",Collected(sizes),
          " maximum ",best,"\n");
end;;
for k in [1..3] do Census(k);od;
QUIT;
