(function()
    local pairs,g,classes,ro,sub,h,all,hit,H,m,r,nflip,tab,a,act;
    pairs:=[[1,2],[3,4],[5,6],[7,8]];
    g:=Stabilizer(SymmetricGroup(8),pairs,OnSetsSets);
    ro:=First(Elements(g),x->Order(x)=8);tab:=[];all:=0;
    for sub in ConjugacyClassesSubgroups(g) do
        for H in AsList(sub) do
            if not ro in H then continue;fi;
            all:=all+1;act:=ActionHomomorphism(H,pairs,OnSets,"surjective");
            if Size(Image(act))<>24 then continue;fi;
            Add(tab,[Size(H),Size(Kernel(act))]);
        od;
    od;
    Print("subgroups containing one eight-cycle ",all,"; with full action on four axes ",Collected(tab),"\n");
end)();
QUIT;
