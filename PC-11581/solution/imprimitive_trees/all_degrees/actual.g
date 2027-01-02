(function()
    local file,split,nums,text,hdr,tag,n,r,d,t,k,expected,rows,G,C,bl,ker,bh,qr,ng,root,hop,orbs,gr,
      idm,part,i,j,s,v,w,h,test,pairs,lines,ls,classes,types,coarse,entry,inverse,joins,toggles,np,nr,
      cert,theta,z,ss,mu,blocks4;
    split:=s->Filtered(SplitString(s," \n\r\t",""),x->Length(x)>0);nums:=s->List(split(s),Int);
    file:=InputTextFile("solution/imprimitive_trees/all_degrees/test-input.txt");np:=0;nr:=0;
    while true do
        text:=ReadLine(file);if text=fail then break;fi;
        hdr:=split(text);tag:=hdr[1];n:=Int(hdr[2]);r:=Int(hdr[3]);d:=Int(hdr[4]);t:=Int(hdr[5]);
        if tag="P" then expected:=nums(ReadLine(file));fi;
        rows:=List([1..r],j->PermList(nums(ReadLine(file))+1));G:=Group(rows);C:=Product(rows);if Order(C)<>n then Error("not full");fi;
        if tag="P" then
            bl:=List([1..t],i->[(i-1)*2*d+1..i*2*d]);
            ker:=Kernel(ActionHomomorphism(G,bl,OnSets,"surjective"));
            pairs:=List([1..n/2],i->[2*i-1,2*i]);
            lines:=List([1..t],i->pairs{[(i-1)*d+1..i*d]});
            ng:=Size(Action(ker,bl[1]));qr:=Size(Action(ker,lines[1],OnSets));
            if qr<>Factorial(d) or ng/qr<>2^expected[1] then Error("wrong local kernel");fi;
            idm:=[];
            for i in [1..t] do
                gr:=Stabilizer(ker,bl[i][1]);part:=Stabilizer(ker,lines[i][1],OnSets);
                for j in [1..t] do
                    Add(idm,Length(Orbits(gr,bl[j]))-Length(Orbits(part,lines[j],OnSets)));
                od;
            od;
            if idm<>expected{[2..Length(expected)]} then Error("signed character scalar products");fi;
            np:=np+1;
        else
            theta:=C^(n/4);z:=theta^2;ss:=NormalClosure(G,Group([theta]));
            bl:=Orbits(ss,[1..n]);if not IsAbelian(ss) or Set(List(bl,Length))<>[4] then Error("rotations");fi;
            classes:=List(bl,b->Stabilizer(ss,b[1]));types:=[];coarse:=[];
            for i in [1..Length(bl)] do
                j:=Position(types,classes[i]);
                if j=fail then Add(types,classes[i]);Add(coarse,[]);j:=Length(types);fi;
                Append(coarse[j],bl[i]);
            od;
            coarse:=List(coarse,Set);
            if Length(coarse)<>d or Length(coarse[1])<>4*t then Error("inertia dimensions");fi;
            hop:=List(rows,p->PermList(List(coarse,B->Position(coarse,OnSets(B,p)))));
            root:=List([1..d],i->fail);root[1]:=();orbs:=[1];
            for v in orbs do for j in [1..r] do
                w:=v^hop[j];if root[w]=fail then root[w]:=root[v]*rows[j];Add(orbs,w);fi;
            od;od;
            joins:=0;toggles:=0;
            for v in [1..d] do for j in [1..r] do
                if v^hop[j]<>v then continue;fi;
                s:=root[v]*rows[j]*root[v]^-1;
                if ForAny(coarse[1],x->x^s<>x) then joins:=joins+1;fi;
                if ForAll(coarse[1],x->x^(theta^s)=x^(theta^-1)) then toggles:=toggles+1;fi;
            od;od;
            if joins<>2 or toggles<>2 then Error("wrong path");fi;
            nr:=nr+1;
        fi;
    od;
    CloseStream(file);Print("agreed on ",np," primitive signed-kernel and orbital computations and ",nr," four-sheet inertia tests\n");
end)();
QUIT;
