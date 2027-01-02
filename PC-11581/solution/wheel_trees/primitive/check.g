# Catalogue and direct subgroup/coset calculations in the exceptional degrees.
if LoadPackage("tomlib")<>true then Error("TomLib required");fi;
MarksRow:=function(name,n)
    local t,o,inds,s,m,cy,i,j,k,v,rows;
    t:=TableOfMarks(name);o:=OrdersTom(t);inds:=Positions(o,Maximum(o)/n);
    s:=SubsTom(t);m:=MarksTom(t);cy:=Filtered([1..Length(o)],j->IsCyclicTom(t,j));rows:=[];
    for i in inds do
        v:=[];
        for j in cy do
            k:=Position(s[i],j);
            if k=fail then Add(v,0);else Add(v,m[i][k]);fi;
        od;
        Add(rows,v);
    od;
    return [Length(inds),Maximum(List(Collected(rows),x->x[2]))];
end;;
DirectRow:=function(g,n)
    local cc,els,subs,h,hs,hom,rows;
    cc:=ConjugacyClasses(g);els:=List(cc,Representative);
    subs:=Filtered(ConjugacyClassesSubgroups(g),c->Index(g,Representative(c))=n);
    rows:=[];
    for h in subs do
        hs:=Representative(h);hom:=ActionHomomorphism(g,RightCosets(g,hs),OnRight);
        Add(rows,List(els,a->n-NrMovedPoints(Image(hom,a))));
    od;
    return [Length(subs),Maximum(List(Collected(rows),x->x[2]))];
end;;
for pair in [["L2(11)",PSL(2,11),11,2],["M11",MathieuGroup(11),11,1]] do
    a:=MarksRow(pair[1],pair[3]);b:=DirectRow(pair[2],pair[3]);
    if a<>b or a<>[pair[4],pair[4]] then Error("exceptional index");fi;
    Print(pair[1]," order ",Size(pair[2])," index ",pair[3]," subgroup classes and largest common character ",a,"\n");
od;
a:=MarksRow("M23",23);;
if a<>[1,1] then Error("M23");fi;
Print("M23 index 23 subgroup classes and largest common character ",a,"\n");
# Read the printed BCDS permutations directly, in GAP's one-based notation.
p:=[(3,8)(4,12)(6,13)(9,19)(14,15)(16,18)(17,21),
    (1,18)(4,9)(5,13)(7,14)(10,20)(15,16)(17,19),
    (2,9)(3,17)(5,12)(6,20)(8,15)(11,18)(14,21)];;
l:=[(1,2)(5,18)(8,13)(10,17)(11,21)(12,14)(16,20),
    (1,21)(4,17)(7,12)(9,16)(10,20)(11,13)(15,19),p[3]];;
# The physical sector indices are supplied by rational dot products below.
prod:=function(a,b)return 2*a[1]*b[1]+a[1]*b[2]+a[2]*b[1]+2*a[2]*b[2];end;;
tri:=[[33,0],[0,0],[0,40]];;centre:=[12,12];;axes:=[[1,2],[-5,4]];;sectors:=[];;
for j in [1..3] do
    a:=tri[j mod 3+1];b:=tri[(j+1) mod 3+1];v:=b-a;
    u:=a+prod(centre-a,v)/prod(v,v)*v-centre;
    Add(sectors,Sum(Filtered([1,2],k->prod(u,axes[k])<0),k->2^(k-1)));
od;
Fine:=function(m)
    local letters,r,c,x,k,i,y,z;
    letters:=[];
    for c in [1..5] do
        r:=[];
        for x in [0..83] do
            k:=x mod 4;i:=QuoInt(x,4)+1;y:=i;z:=k;
            if c<=2 then
                if QuoInt(k,2^(c-1)) mod 2=0 then z:=k+2^(c-1);else z:=k-2^(c-1);fi;
            elif k=sectors[c-2] then y:=i^m[c-2];fi;
            Add(r,4*(y-1)+z+1);
        od;
        Add(letters,PermList(r));
    od;
    return letters;
end;;
Orbital:=function(a,b,n)
    local gen;
    gen:=List([1..Length(a)],j->PermList(List([0..n*n-1],t->
        n*((QuoInt(t,n)+1)^a[j]-1)+((t mod n)+1)^b[j])));
    return Length(Orbits(Group(gen),[1..n*n]));
end;;
fp:=Fine(p);;fl:=Fine(l);;
for table in [p,l] do
    g:=Group(table);
    if Size(g)<>120960 or not IsPrimitive(g,[1..21]) then Error("macro");fi;
    w:=Product(List([1,2,1,2,3,1,2,3],j->table[j]));
    if Length(Orbit(Group(w),1))<>21 then Error("cycle word");fi;
od;
f:=Group(fp);;
nn:=NormalClosure(f,Group(fp{[3..5]}));;
if Set(List(Orbits(nn,[1..84]),Length))<>[21] or Length(Orbits(nn,[1..84]))<>4 then Error("sector quotient");fi;
values:=[Orbital(fp,fp,84),Orbital(fp,fl,84),Orbital(fl,fl,84)];;
if Length(Set(values))<>1 then Error("fine characters");fi;
Print("84 sheets, contact sectors ",sectors,", normal-closure orbit lengths ",
      List(Orbits(nn,[1..84]),Length),", pair orbit counts ",values,"\n");
QUIT;
