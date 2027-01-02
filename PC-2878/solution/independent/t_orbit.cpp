#include "orbit.hpp"
#include <chrono>
int main(int c,char**v){ static Orbit o; double D0=atof(v[1]),D1=atof(v[2]),p0=atof(v[3]),p1=atof(v[4]); auto t0=std::chrono::steady_clock::now(); bool ok=orbit(D0,D1,p0,p1,o); double dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
  printf("ok %d (%s) D_0 %.3e sig %.3e E %.3e eps %.3e epsd %.3e Lam %.3f Dz %.3f zsup %.4f time %.4f s\n",ok,o.why,o.D_0,o.sig,o.E,o.eps,o.epsd,o.Lam,o.Dz,o.zsup,dt);
  if(ok){ I t=range(o.Tmean); printf("T-mean [%.6f,%.6f] (needs > -24); b_B(0+) = %.8f %.8f +- %.2e\n",t.lo,t.hi,o.cell[0].b1.c(),o.cell[0].b2.c(),o.eps); for(int j=0;j<NS;j+=9) printf("  cell %d b=(%.6f,%.6f) b'=(%.6f,%.6f)\n",j,o.cell[j].b1.c(),o.cell[j].b2.c(),o.cell[j].d1.c(),o.cell[j].d2.c()); }
  if(c>5&&v[5][0]=='x'){ I t=range(o.Tmean); printf("T %.17g %.17g\n",t.lo,t.hi); for(int j=0;j<NS;j++) printf("C %.17g %.17g %.17g %.17g %.3e %.3e\n",sgrid(j,NS),sgrid(j+1,NS),o.cell[j].b1.c(),o.cell[j].b2.c(),o.eps+4*fabs(o.cell[j].b1[3])*0,o.epsd); return 0; }
  if(c>5){ OrbC q; memset(&q,0,sizeof q); orbitD(D0,p0,q); for(int i=0;i<NM;i++) printf(" n=%d %.10g\n",modn(i),q.x[i]); double b1,b2; bD(q,p0*p0*p0,0,b1,b2); printf("b(0)=%.12g %.12g\n",b1,b2);} }
