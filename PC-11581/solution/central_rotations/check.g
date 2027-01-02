# Build the examples as right regular group actions and check the averaging identity.
CheckDrawing:=function(a,b,z)
 local group,sheets,colors,blocks,h,w,total;
 group:=Group(a,b);sheets:=AsList(group);colors:=[a,b,()];
 if not z in Centre(group) or Order(z)<>2 then Error("center");fi;
 h:=Subgroup(group,[z]);blocks:=RightCosets(group,h);
 for w in group do
   total:=Number(sheets,x->x*w=x)+Number(sheets,x->x*z*w=x);
   if total<>2*Number(blocks,u->u*w=u) then Error("quotient character");fi;
 od;
 Print(Size(group)," sheets, ",Length(blocks)," orbits, fixed counts ",
       List(colors,s->Number(sheets,x->x*s=x*z)),"\n");
end;;
CheckDrawing((2,4),(2,4)*(1,2,3,4),(1,3)(2,4));
CheckDrawing((1,2),(),(1,2));
QUIT;
