// input: D p x phi psi r mode(1/2) ; output centre and radius of F_W/(8p^2), 4G_W/k, and the quantities of the neck criterion
#include "outer.hpp"
int main(){ double D,p,x,f,s,r; int mode; while(scanf("%lf %lf %lf %lf %lf %lf %d",&D,&p,&x,&f,&s,&r,&mode)==7){ DP d=mkDP(std::max(0.0,D-r),std::min(1.0,D+r)); OutC o; mkOut(d,p-r,p+r,mode,x-r,x+r,f-r,f+r,o); if(o.kind!=2){ printf("kind %d\n",o.kind); continue; }
  A sp,cp; sincos(var(5,s-r,s+r),sp,cp); A Ys=o.Y*sp,U2=Ys+o.xU,W=o.Y2+2.0*(o.xU*Ys)+sqr(o.xU); A im=(o.e*(o.Y*cp)-o.hr*U2)*powmc(W,2,0.0),t=(o.x5*o.P)*im; A F=o.F0+Ys*o.F1+0.25*t,G=o.G0-Ys*o.G1-8.0*(o.P*t);
  A n[8]; for(auto&z:n) z=A(QNAN); double th=QNAN; if(o.neck){ A v2=o.y*sp,v1=o.y*cp,u2=o.y2+2.0*(o.kb*v2)+sqr(o.kb),Ru=o.R*u2,R2u=o.R*Ru,km=0.25*((o.k-6.0*o.R)*o.kb)-0.25*o.y2,bRu=2.0*(o.beta*Ru); n[0]=(o.om-2.0*o.beta)*Ru-2.0*(o.kb+v2); n[1]=(0.5*o.om-2.0*o.beta)*R2u+km; n[2]=2.0*(o.kb+v2)+bRu; n[3]=km-2.0*(o.beta*R2u); n[4]=o.q;n[5]=o.che;n[6]=o.y;n[7]=u2; th=o.th; }
  printf("%.17g %.17g %.17g %.17g",F.c(),rad(F),G.c(),rad(G)); for(auto&z:n) printf(" %.17g %.17g",z.c(),rad(z)); printf(" %.17g %.17g %.17g %.17g %.17g\n",th,o.Y.c(),o.d.c.c(),o.d.kap.c(),o.d.GL.c()); } }
