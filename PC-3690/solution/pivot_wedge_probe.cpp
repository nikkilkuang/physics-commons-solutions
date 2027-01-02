// Candidate projective wedge comparisons and pivot contractions on saved boxes.
#define PIVOT_GEOM
#define PIVOT_LEAST
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
#include "pivot_wedge.hpp"
#include <chrono>
int main(int argc,char**argv){
    assert(argc==5);Domain d(argv[1]);std::ifstream in(argv[2]);std::ofstream out(argv[3]);int cuts=std::stoi(argv[4]);
    int lev;while(in>>lev){
        Box b{};for(int j=0;j<15;j++)in>>b.l[j];for(int j=0;j<15;j++)in>>b.h[j];assert(in);
        Box orig=b;auto start=std::chrono::steady_clock::now();bool good=true;
        for(int i=0;i<2&&good;i++)good=WedgeSweep(b).possible(20,cuts)&&contract(d,b)&&least_steps(d,b);
        double relative=1.;
        for(int j=0;j<15&&good;j++)if(j!=4&&orig.h[j]>orig.l[j])relative*=(b.h[j]-b.l[j])/(orig.h[j]-orig.l[j]);
        out<<lev<<" "<<good<<" "<<relative<<" "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
    }
}
