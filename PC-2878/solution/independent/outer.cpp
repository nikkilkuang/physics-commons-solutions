// Proof of (O): outer mode D0 D1 nD p0 p1 np threads log [maxdepth]      mode 1: x in [0,4] ; mode 2: xi in [0,1], x=xi sqrt(R_L)/p
// The last line begins with PROVED, and the exit code is 0, only if every job was finished without an open box and the accepted and discarded boxes fill the whole domain.
#include "outer.hpp"
#include <thread>
#include <mutex>
#include <atomic>
#include <chrono>
static const double PIU=3.1415926535897936, TPI=6.283185307179587;   // > pi, > 2 pi
typedef std::vector<std::pair<double,double>> Psi;
struct Stat{ long nodes=0,trial=0,disc=0,acc=0,psi=0,neckpsi=0,outpsi=0,fail=0; int maxd=0; double mF=1e9,mG=1e9,mNF=1e9,mNG=1e9,vol=0; void add(const Stat&s){ vol+=s.vol; nodes+=s.nodes;trial+=s.trial;disc+=s.disc;acc+=s.acc;psi+=s.psi;neckpsi+=s.neckpsi;outpsi+=s.outpsi;fail+=s.fail;maxd=std::max(maxd,s.maxd);mF=std::min(mF,s.mF);mG=std::min(mG,s.mG);mNF=std::min(mNF,s.mNF);mNG=std::min(mNG,s.mNG);} };
static double PSIMIN=0.09; static double DUMP=0; static FILE*dumpf=nullptr; static std::mutex dmu;
static inline double rnd01(){ static thread_local uint64_t x=0x9E3779B97F4A7C15ull^(uint64_t)(uintptr_t)&x; x^=x<<13;x^=x>>7;x^=x<<17; return (x>>11)*0x1p-53; }
static inline double score(const OutC&o,double s0,double s1){ if(o.kind==1) return 1; if(o.kind==0) return -30; OutV v; if(evPsi(o,s0,s1,v)) return 1; double f=std::max(v.F,0.1*v.NF),g=std::max(v.G,0.1*v.NG); double m=std::min(f,g); if(!(m>-30)) m=-30; return std::min(m,1.0); }
struct Run{ int mode; Stat st; int maxdepth=40; FILE*log; std::mutex*mu; long budget=1L<<60;
  double cx0,cx1,cf0,cf1,cp0,cp1,boxv;
  void psiloop(const OutC&o,double a,double b,Psi&left){ OutV v; st.psi++; if(evPsi(o,a,b,v)){ st.vol+=boxv*(b-a);
      if(DUMP>0&&rnd01()<DUMP){ std::lock_guard<std::mutex> g(dmu); fprintf(dumpf,"%d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %d %.17g %.17g %.17g %.17g\n",mode,o.d.D0,o.d.D1,cp0,cp1,cx0,cx1,cf0,cf1,a,b,(int)v.out,v.F,v.G,v.NF,v.NG); } if(v.out) st.outpsi++; else { if(v.F>MF) st.mF=std::min(st.mF,v.F); else { st.mNF=std::min(st.mNF,v.NF); st.neckpsi++; } if(v.G>MG) st.mG=std::min(st.mG,v.G); else st.mNG=std::min(st.mNG,v.NG); } return; }
    if(b-a>PSIMIN){ double m=0.5*(a+b); psiloop(o,a,m,left); psiloop(o,m,b,left); } else if(!left.empty()&&left.back().second==a&&left.back().second-left.back().first<0.7) left.back().second=b; else left.push_back({a,b}); }
  bool rec(const DP&d,double p0,double p1,double x0,double x1,double f0,double f1,const Psi&L,int dep){ st.nodes++; st.maxd=std::max(st.maxd,dep); if(st.nodes>budget) return false; OutC o; mkOut(d,p0,p1,mode,x0,x1,f0,f1,o); cx0=x0;cx1=x1;cf0=f0;cf1=f1;cp0=p0;cp1=p1; boxv=(d.D1-d.D0)*(p1-p0)*(x1-x0)*(f1-f0);
    if(o.kind==1){ st.disc++; for(auto&q:L) st.vol+=boxv*(q.second-q.first); if(DUMP>0&&rnd01()<DUMP){ std::lock_guard<std::mutex> g(dmu); fprintf(dumpf,"%d %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g 0 0 2 0 0 0 0\n",mode,d.D0,d.D1,p0,p1,x0,x1,f0,f1);} return true; }
    Psi left; if(o.kind==2){ for(auto&q:L) psiloop(o,q.first,q.second,left); if(left.empty()){ st.acc++; return true; } } else left=L;
    if(dep>=maxdepth){ st.fail++; std::lock_guard<std::mutex> g(*mu); if(st.fail<200) fprintf(log,"F D %.17g %.17g p %.17g %.17g x %.17g %.17g phi %.17g %.17g psi %.6g %.6g (%zu)\n",d.D0,d.D1,p0,p1,x0,x1,f0,f1,left[0].first,left[0].second,left.size()); return false; }
    // choice of the variable to bisect: try all four at a failing psi interval
    auto J=left[left.size()/2]; double js=J.first,je=std::min(J.second,J.first+0.2); double best=-1e9; int bi=0; double Dm=0.5*(d.D0+d.D1),pm=0.5*(p0+p1),xm=0.5*(x0+x1),fm=0.5*(f0+f1); DP dl=d,dr=d; if(d.D1-d.D0>1e-9){ dl=mkDP(d.D0,Dm);dr=mkDP(Dm,d.D1); }
    double rw[4]={(d.D1-d.D0)/std::max(0.03,Dm),(p1-p0)/std::max(0.05,pm),(x1-x0)/(mode==1?3.0:1.0),(f1-f0)/3.0}; double rm=*std::max_element(rw,rw+4);
    for(int i=0;i<4;i++){ if(rw[i]<0.02*rm) continue; if(i==0&&!(d.D1-d.D0>1e-9)) continue; OutC a,b; st.trial+=2; if(i==0){ mkOut(dl,p0,p1,mode,x0,x1,f0,f1,a); mkOut(dr,p0,p1,mode,x0,x1,f0,f1,b);} else if(i==1){ mkOut(d,p0,pm,mode,x0,x1,f0,f1,a); mkOut(d,pm,p1,mode,x0,x1,f0,f1,b);} else if(i==2){ mkOut(d,p0,p1,mode,x0,xm,f0,f1,a); mkOut(d,p0,p1,mode,xm,x1,f0,f1,b);} else { mkOut(d,p0,p1,mode,x0,x1,f0,fm,a); mkOut(d,p0,p1,mode,x0,x1,fm,f1,b);} 
      double s=score(a,js,je)+score(b,js,je)+0.02*rw[i]; if(s>best){best=s;bi=i;} }
    if(best<-50) bi=int(std::max_element(rw+(d.D1-d.D0>1e-9?0:1),rw+4)-rw);
    if(bi==0){ bool r=rec(dl,p0,p1,x0,x1,f0,f1,left,dep+1); return rec(dr,p0,p1,x0,x1,f0,f1,left,dep+1)&&r; }
    if(bi==1){ bool r=rec(d,p0,pm,x0,x1,f0,f1,left,dep+1); return rec(d,pm,p1,x0,x1,f0,f1,left,dep+1)&&r; }
    if(bi==2){ bool r=rec(d,p0,p1,x0,xm,f0,f1,left,dep+1); return rec(d,p0,p1,xm,x1,f0,f1,left,dep+1)&&r; }
    bool r=rec(d,p0,p1,x0,x1,f0,fm,left,dep+1); return rec(d,p0,p1,x0,x1,fm,f1,left,dep+1)&&r; } };
int main(int argc,char**argv){ if(argc<10){ puts("outer mode D0 D1 nD p0 p1 np threads log [maxdepth] [nx] [nphi] [margin F] [margin G] [dump fraction, file]"); return 1; } int mode=atoi(argv[1]); double D0=atof(argv[2]),D1=atof(argv[3]); int nD=atoi(argv[4]); double P0=atof(argv[5]),P1=atof(argv[6]); int np=atoi(argv[7]),nth=atoi(argv[8]); FILE*log=fopen(argv[9],"w"); int maxd=argc>10?atoi(argv[10]):40, nx=argc>11?atoi(argv[11]):8, nf=argc>12?atoi(argv[12]):2; if(argc>13) MF=atof(argv[13]); if(argc>14) MG=atof(argv[14]); if(argc>15){ DUMP=atof(argv[15]); dumpf=argc>16?fopen(argv[16],"w"):nullptr; }
  if(mode<1||mode>2||nD<1||np<1||nth<1||nx<1||nf<1||!(0<=D0&&D0<D1&&D1<=1&&0<=P0&&P0<P1&&P1<=0.25)||!(MF>=0&&MG>=0)||!log||(DUMP>0&&!dumpf)){ puts("bad arguments"); return 2; }
  if(addu(1.0,1e-30)<=1.0||muld(0.1,0.1)>=mulu(0.1,0.1)){ puts("rounding test failed"); return 2; }
  std::atomic<int> next(0); int done=0; std::mutex mu; Stat tot; auto T0=std::chrono::steady_clock::now(); int N=nD*np*nx*nf; std::vector<double> cellt(nD*np,0); std::vector<int> bad(nD*np,0);
  auto G=[](double a,double b,int i,int n){ return i==n?b:a+(b-a)*i/n; };
  auto work=[&](){ for(;;){ int i=next++; if(i>=N) break; int c=i/(nx*nf), r=i%(nx*nf), a=c%nD,b=c/nD, ix=r%nx, jf=r/nx; Run R; R.mode=mode;R.log=log;R.mu=&mu;R.maxdepth=maxd; auto t0=std::chrono::steady_clock::now(); Psi L; for(int j=0;j<16;j++) L.push_back({G(0,TPI,j,16),G(0,TPI,j+1,16)});
      DP d=mkDP(G(D0,D1,a,nD),G(D0,D1,a+1,nD)); double X=mode==1?4.0:1.0; bool okb=R.rec(d,G(P0,P1,b,np),G(P0,P1,b+1,np),G(0,X,ix,nx),G(0,X,ix+1,nx),G(0,PIU,jf,nf),G(0,PIU,jf+1,nf),L,0); double dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count();
      std::lock_guard<std::mutex> g(mu); tot.add(R.st); cellt[c]+=dt; if(okb) done++; else bad[c]=1; fprintf(log,"T D %.6g %.6g p %.6g %.6g x %.4g %.4g phi %.4g %.4g : %s nodes %ld acc %ld disc %ld psi %ld depth %d time %.2f\n",G(D0,D1,a,nD),G(D0,D1,a+1,nD),G(P0,P1,b,np),G(P0,P1,b+1,np),G(0,X,ix,nx),G(0,X,ix+1,nx),G(0,PIU,jf,nf),G(0,PIU,jf+1,nf),okb?"proved":"NOT",R.st.nodes,R.st.acc,R.st.disc,R.st.psi,R.st.maxd,dt); fflush(log); } };
  std::vector<std::thread> th; for(int i=0;i<nth;i++) th.emplace_back(work); for(auto&t:th) t.join(); double dt=std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count(); int nb=0; for(int c=0;c<nD*np;c++){ nb+=bad[c]; }
  // Every job is a binary tree of boxes and has one leaf (accepted, discarded or failed) more than bisections: a lost box changes this count.  A lost psi interval changes the volume.
  double vr=tot.vol/((D1-D0)*(P1-P0)*(mode==1?4.0:1.0)*PIU*TPI)-1; bool full=2*(tot.acc+tot.disc+tot.fail)==tot.nodes+N&&std::fabs(vr)<1e-12; bool ok=nb==0&&tot.fail==0&&done==N&&full;
  char buf[1900]; snprintf(buf,1900,"mode %d D [%g,%g] p [%g,%g]: %d parameter cells, %d NOT proved; nodes %ld (trial evaluations %ld), accepted %ld, discarded %ld, failed %ld, psi evaluations %ld (outside %ld, neck %ld), max depth %d\nsmallest certified lower bounds: F/(8p^2) %.3e, 4G/k %.3e, neck brackets F %.3e, G %.3e; volume of accepted+discarded/whole = 1%+.1e; time %.1f s, %d threads\n%s: %d of %d jobs finished without an open box, the boxes %s\n",mode,D0,D1,P0,P1,nD*np,nb,tot.nodes,tot.trial,tot.acc,tot.disc,tot.fail,tot.psi,tot.outpsi,tot.neckpsi,tot.maxd,tot.mF,tot.mG,tot.mNF,tot.mNG,vr,dt,nth,ok?"PROVED":"NOT PROVED",done,N,full?"fill the whole domain":"do NOT fill the whole domain"); fputs(buf,stdout); fputs(buf,log); fclose(log); if(dumpf) fclose(dumpf); return ok?0:3; }
