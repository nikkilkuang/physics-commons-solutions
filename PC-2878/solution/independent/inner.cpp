// Proof of (E),(T),(I),(A) on boxes of (kappa,p): inner k0 k1 nk p0 p1 np threads logfile [maxdepth] [required margin of F/(8p^2)] [of 4G/k] [fraction of leaves to dump, file]
// The last line begins with PROVED, and the exit code is 0, only if every job was finished without an open box and the parameter boxes (proved or without admissible parameters) fill the whole domain.
#include "inner.hpp"
#include <thread>
#include <mutex>
#include <atomic>
#include <map>
#include <chrono>
#include <functional>
static const double TMAX=0.63;                 // |u^|<=0.6 and |u^_B|<0.03 imply t<0.63
static const double PI2=6.283185307179587;     // > 2 pi
struct Stat{ long evals=0,leaves=0,core=0,ann=0,out=0; double mF=1e9,mG=1e9; double vol=0; };
static double MF=0,MG=0;                        // required margins (0: plain positivity)
static double DUMP=0; static FILE*dumpf=nullptr; static std::mutex dmu;
static inline double rnd01(){ static thread_local uint64_t x=0x9E3779B97F4A7C15ull^(uint64_t)(uintptr_t)&x; x^=x<<13;x^=x>>7;x^=x<<17; return (x>>11)*0x1p-53; }
struct Runner{ Orbit o; std::vector<SC> cache[12]; int ns0=6; Stat st; long limit=40000; bool verbose=false;
  SC& sc(int lev,int j){ std::vector<SC>&c=cache[lev]; if(c.empty()) c.resize((size_t)ns0<<lev); SC&k=c[j]; if(k.st==0){ int n=ns0<<lev; mkSC(o,sgrid(j,n),sgrid(j+1,n),k);} return k; }
  bool rec(int lev,int j,double t0,double t1,double c0,double c1){ if(++st.evals>limit) return false; SC&k=sc(lev,j); InV v; evalIn(o,k,var(4,t0,t1),var(5,c0,c1),v); double mf=marginF(v),mg=marginG(v,o.q);
    if(mf>MF&&mg>MG){ st.leaves++; st.vol+=(1.5707963267948966/(ns0<<lev))*(t1-t0)*(c1-c0);
      if(DUMP>0&&v.kind>1&&rnd01()<DUMP){ std::lock_guard<std::mutex> g(dmu); fprintf(dumpf,"%.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %d %.17g %.17g\n",o.D0,o.D1,o.p0,o.p1,sgrid(j,ns0<<lev),sgrid(j+1,ns0<<lev),t0,t1,c0,c1,v.kind,mf,mg); } if(v.kind==1) st.out++; else { if(v.kind==2) st.core++; else st.ann++; if(mf<st.mF) st.mF=mf; if(mg<st.mG) st.mG=mg; } return true; }
    double ws=(1.5707963267948966/(ns0<<lev)),wt=t1-t0,wc=c1-c0; double es=8*(v.kind?v.wid:1)*ws*ws+1e-4*ws, et=0.5*wt*wt+1e-4*wt, ec=(0.12*std::min(1.0,(t1/0.3))+0.03)*wc*wc+1e-4*wc;
    if((ws<0.002&&wt<0.003&&wc<0.01)||lev>10) { return false; }
    if(es>=et&&es>=ec&&lev<11) return rec(lev+1,2*j,t0,t1,c0,c1)&&rec(lev+1,2*j+1,t0,t1,c0,c1);
    if(et>=ec){ double m=0.5*(t0+t1); return rec(lev,j,t0,m,c0,c1)&&rec(lev,j,m,t1,c0,c1); }
    double m=0.5*(c0+c1); return rec(lev,j,t0,t1,c0,m)&&rec(lev,j,t0,t1,m,c1); }
  // 1 proved, 2 no parameter with Gamma>Gamma_L, 0 not proved
  int box(double k0,double k1,double p0,double p1,const char*&why){ for(auto&c:cache) c.clear(); st=Stat(); why="";
    I RL; double GL; if(critR(I(k0,k1),RL,GL)&&p0>0){ // Gamma=1/(4p^2)-4p decreasing in p: largest at p0
      I G=inv(I(4)*sqr(I(p0)))-I(4)*I(p0); if(G.hi<=GL) return 2; }
    if(!orbit(k0,k1,p0,p1,o)){ why=o.why; return 0; }
    int nt=4,nc=12; for(int j=0;j<ns0;j++) for(int a=0;a<nt;a++) for(int b=0;b<nc;b++){ double c0=PI2*b/nc,c1=(b==nc-1)?PI2:PI2*(b+1)/nc; if(!rec(0,j,TMAX*a/nt,a==nt-1?TMAX:TMAX*(a+1)/nt,c0,c1)){ why=st.evals>limit?"limit":"stuck"; return 0; } }
    double full=1.5707963267948966*TMAX*PI2; if(std::fabs(st.vol/full-1)>1e-9){ why="coverage"; return 0; } // the accepted boxes fill the whole (s,t,chi)-box
    return 1; } };
int main(int argc,char**argv){ if(argc<9){ puts("inner k0 k1 nk p0 p1 np threads log [maxdepth]"); return 1; }
  double K0=atof(argv[1]),K1=atof(argv[2]); int nk=atoi(argv[3]); double P0=atof(argv[4]),P1=atof(argv[5]); int np=atoi(argv[6]),nth=atoi(argv[7]); FILE*log=fopen(argv[8],"w"); int maxd=argc>9?atoi(argv[9]):6; if(argc>10) MF=atof(argv[10]); if(argc>11) MG=atof(argv[11]); if(argc>12){ DUMP=atof(argv[12]); dumpf=argc>13?fopen(argv[13],"w"):nullptr; }
  if(nk<1||np<1||nth<1||!(0<=K0&&K0<K1&&K1<=1&&0<=P0&&P0<P1&&P1<=0.25)||!(MF>=0&&MG>=0)||!log||(DUMP>0&&!dumpf)){ puts("bad arguments"); return 2; }
  if(addu(1.0,1e-30)<=1.0||muld(0.1,0.1)>=mulu(0.1,0.1)){ puts("rounding test failed"); return 2; }
  std::atomic<int> next(0); std::mutex mu; long nb[3]={0},ev=0,lv=0,core=0,ann=0; double mF=1e9,mG=1e9,mT=1e9,mU=0,mD=0,mI=0,meps=0,area=0; long fails=0; int done=0; auto T0=std::chrono::steady_clock::now(); int N=nk*np;
  auto work=[&](){ static thread_local Runner R; for(;;){ int i=next++; if(i>=N) break; int a=i%nk,b=i/nk; b=np-1-b; 
      std::function<void(double,double,double,double,int)> go=[&](double k0,double k1,double p0,double p1,int d){ const char*why; int r=R.box(k0,k1,p0,p1,why);
        { std::lock_guard<std::mutex> g(mu); ev+=R.st.evals; if(r){ nb[r]++; area+=(k1-k0)*(p1-p0); fprintf(log,"%s %.17g %.17g %.17g %.17g",r==1?"P":"X",k0,k1,p0,p1); if(r==1){ double T=lower(R.o.Tmean); fprintf(log," lv %ld mF %.3e mG %.3e T %.3f eps %.2e",R.st.leaves,R.st.mF,R.st.mG,T,R.o.eps); lv+=R.st.leaves;core+=R.st.core;ann+=R.st.ann; mF=std::min(mF,R.st.mF);mG=std::min(mG,R.st.mG);mT=std::min(mT,T);meps=std::max(meps,R.o.eps); mU=std::max(mU,R.o.umax); mD=std::max(mD,R.o.dmax); mI=std::max(mI,R.o.idx);} fprintf(log,"\n"); return; }
          if(d>=maxd){ fails++; fprintf(log,"F %.17g %.17g %.17g %.17g %s evals %ld eps %.2e D_0 %.2e\n",k0,k1,p0,p1,why,R.st.evals,R.o.eps,R.o.D_0); fflush(log); return; } 
          fprintf(log,"S %.17g %.17g %.17g %.17g %s evals %ld eps %.2e\n",k0,k1,p0,p1,why,R.st.evals,R.o.eps); }
        // error of the linear ansatz: kappa ~ 1152 h^2, p ~ 6000 h^2 (experience of the test runs)
        double hk=k1-k0,hp=p1-p0; if(hk>2.2*hp){ double m=0.5*(k0+k1); go(k0,m,p0,p1,d+1); go(m,k1,p0,p1,d+1);} else { double m=0.5*(p0+p1); go(k0,k1,p0,m,d+1); go(k0,k1,m,p1,d+1);} };
      go(K0+(K1-K0)*a/nk,a==nk-1?K1:K0+(K1-K0)*(a+1)/nk,P0+(P1-P0)*b/np,b==np-1?P1:P0+(P1-P0)*(b+1)/np,0); std::lock_guard<std::mutex> g(mu); done++; fflush(log); } };
  std::vector<std::thread> th; for(int i=0;i<nth;i++) th.emplace_back(work); for(auto&t:th) t.join(); double dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count();
  double ar=area/((K1-K0)*(P1-P0))-1; bool ok=fails==0&&done==N&&std::fabs(ar)<1e-12;
  char buf[1400]; snprintf(buf,1400,"region kappa [%g,%g] p [%g,%g]: parameter boxes proved %ld, without admissible parameters %ld, NOT proved %ld; evaluations %ld, accepted leaves %ld (core %ld, annulus %ld)\nsmallest certified margins: F/(8p^2) %.3e, 4G/k %.3e; smallest lower bound of the mean in (T) %.3f (needed > -24); largest eps %.2e; largest |u_B|/k %.4f, |u_B'|/k %.4f, |u_B|/k+|u_B'|/2k %.4f; time %.1f s, %d threads\n%s: %d of %d jobs finished, %ld open boxes, the parameter boxes %s\n",K0,K1,P0,P1,nb[1],nb[2],fails,ev,lv,core,ann,mF,mG,mT,meps,mU,mD,mI,dt,nth,ok?"PROVED":"NOT PROVED",done,N,fails,std::fabs(ar)<1e-12?"fill the whole domain":"do NOT fill the whole domain"); fputs(buf,stdout); fputs(buf,log); fclose(log); if(dumpf) fclose(dumpf); return ok?0:3; }
