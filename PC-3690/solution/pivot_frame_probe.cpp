// Test the two simultaneous bases on previously retained least-plane boxes.
#define PIVOT_GEOM
#define PIVOT_LEAST
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
#include "pivot_frames.hpp"
#include <chrono>
int main(int argc,char** argv) {
    assert(argc==5);
    Domain d(argv[1]);std::ifstream in(argv[2]);std::ofstream out(argv[3]);
    int lev;
    while(in>>lev){
        Box b{};for(int i=0;i<15;i++)in>>b.l[i];for(int i=0;i<15;i++)in>>b.h[i];assert(in);
        const auto start=std::chrono::steady_clock::now();
        PairedFrames f(d,b,std::stod(argv[4]));int cause=f.exclude();
        double t=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        out<<lev<<" "<<cause<<" "<<f.rows[0].size()<<" "<<f.rows[1].size()<<" "<<f.attempts<<" "<<t;
        out<<" "<<f.bad_side<<" "<<f.bad_ratio;for(int z:f.bad_plane)out<<" "<<z;out<<"\n";
    }
}
