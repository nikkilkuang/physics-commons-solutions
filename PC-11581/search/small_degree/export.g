if LoadPackage("transgrp")<>true then QUIT_GAP(1);fi;
SizeScreen([4096,100]);;
if not IsBound(DEGREES) then DEGREES:=[2..23];fi;
if not IsBound(OUTDIR) then OUTDIR:="search/small_degree";fi;
for n in DEGREES do
 filename:=Concatenation(OUTDIR,"/degree-",String(n),".txt");;
 stream:=OutputTextFile(filename,false);; SetPrintFormattingStatus(stream,false);
 nn:=NrTransitiveGroups(n);;
 for i in [1..nn] do
    g:=TransitiveGroup(n,i);; gs:=GeneratorsOfGroup(g);;
    PrintTo(stream,n," ",i," ",Size(g)," ",Length(gs));
    for p in gs do for x in [1..n] do PrintTo(stream," ",x^p-1);od;od;
    PrintTo(stream,"\n");
 od;
 CloseStream(stream);
 Print(n," ",nn,"\n");
od;
QUIT;
