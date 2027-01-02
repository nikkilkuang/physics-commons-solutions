# Rebuild the actual 2b-point action and its kernel, including all pair characters.
(function()
    local dir,input,output,line,ints,header,b,r,c,x,rows,j,p,fine,group,pairs,ker,gens,types,
          qgroup,odds,fodds,record,count,hasOdd;
    dir:="solution/imprimitive_trees/odd_half/";
    input:=InputTextFile(Concatenation(dir,"cases.txt"));
    output:=OutputTextFile(Concatenation(dir,"gap-table.txt"),false);
    SetPrintFormattingStatus(output,false);
    ints:=s->List(Filtered(SplitString(s," \t\r\n",""),u->Length(u)>0),Int);
    hasOdd:=function(g,n)
        local sizes;
        # Every block at point one is generated as the minimal block with one
        # of its other symbols when the block is minimal. A minimal odd-size
        # one is therefore detected by any such completion (including the whole).
        if IsOddInt(n) and n>1 then return 1;fi;
        sizes:=List([2..n],j->Length(Blocks(g,[1..n],[1,j])[1]));
        if ForAny(sizes,s->s>1 and IsOddInt(s)) then return 1;fi;
        return 0;
    end;
    count:=0;
    while true do
        line:=ReadLine(input);if line=fail then break;fi;
        header:=ints(line);b:=header[1];r:=header[2];c:=header[3]+1;x:=header[4]+1;
        rows:=List([1..r],i->ints(ReadLine(input))+1);
        qgroup:=Group(List(rows,PermList));odds:=hasOdd(qgroup,b);
        fine:=[];
        for j in [1..r] do
            p:=List([1..2*b],i->2*rows[j][QuoInt(i+1,2)]-((i mod 2)));
            if j=c then p:=List(p,i->i^(2*x-1,2*x));fi;
            Add(fine,PermList(p));
        od;
        group:=Group(fine);
        pairs:=List([1..b],i->[2*i-1,2*i]);
        ker:=Kernel(ActionHomomorphism(group,pairs,OnSets,"surjective"));
        gens:=GeneratorsOfGroup(ker);
        types:=Set(List([1..b],i->List(gens,g->(2*i)^g<>2*i)));
        fodds:=hasOdd(group,2*b);
        record:=[b,c-1,x-1,LogInt(Size(ker),2),Length(types),b/Length(types),odds,fodds];
        if odds=1 and fodds=0 and record[6]>2 then Error("contradiction");fi;
        WriteLine(output,JoinStringsWithSeparator(List(record,String)," "));count:=count+1;
    od;
    CloseStream(output);CloseStream(input);Print("actual GAP comparisons ",count,"\n");
end)();
QUIT;
