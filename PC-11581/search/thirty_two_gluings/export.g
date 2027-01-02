# Supply INPUT, FIRST, LAST and OUTPUT in the invoking GAP file.
if LoadPackage("transgrp")<>true then Error("TransGrp unavailable");fi;
TRANSGRP[32]:=[];;
TRANSPROPERTIES[32]:=[];;
Read(INPUT);
stream:=OutputTextFile(OUTPUT,false);;
SetPrintFormattingStatus(stream,false);;
for ix in [FIRST..LAST] do
 if not IsBound(TRANSGRP[32][ix]) or not IsBound(TRANSPROPERTIES[32][ix]) then Error("missing index");fi;
 stored:=TRANSGRP[32][ix];;
 if ForAll(stored,g->IsPerm(g) or IsString(g)) then
    gens:=Filtered(stored,IsPerm);;
 else
    Error("GAP generator aliases require full package resolution in this batch");
 fi;
 ord:=TRANSPROPERTIES[32][ix][1];;
 PrintTo(stream,"32 ",ix," ",ord," ",Length(gens));
 for perm in gens do for j in [1..32] do PrintTo(stream," ",j^perm-1);od;od;
 PrintTo(stream,"\n");
od;
CloseStream(stream);;
Print("exported ",FIRST," through ",LAST,"\n");
QUIT;
