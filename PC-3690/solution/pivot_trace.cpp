// Sample actual accepted certificate comparisons for an exact rational cross-check.
#define PIVOT_TRACE_OUTPUT
#define PIVOT_CERTIFY
#define PIVOT_GEOM
#define PIVOT_MIX
#define main chart_single_driver
#include "pivot_cover.cpp"
#undef main

struct Sample {Box box;Dual t;double threshold;};
std::array<uint64_t,2> seen{};
std::array<Sample,2> picked{};
uint64_t state=0x581294abc375ULL;
void record_trace(const Domain& d,const Box& b,const Dual& T,double threshold){
    int k=std::abs(threshold-d.center_limit)<1.e-6?0:1;
    ++seen[k];
    state^=state<<13;state^=state>>7;state^=state<<17;
    if(state%seen[k]==0)picked[k]={b,T,threshold};
}
int main(int argc,char** argv){
    assert(argc==7);
    Domain d(argv[1]);Packets pack(argv[2],argv[3],5+d.shear);
    int cap=std::stoi(argv[4]);
    Engine engine(d,48,cap,0,"/dev/null");engine.packets=&pack;
    engine.visit(d.initial,0,3,{{-1,-1}},-1);
    std::ofstream out(argv[5]);out<<std::setprecision(17);
    out<<d.shear<<" "<<engine.nodes<<" "<<seen[0]<<" "<<seen[1]<<"\n";
    for(const auto& axis:d.axes)out<<axis[0]<<" "<<axis[1]<<" ";
    out<<"\n";
    for(int k=0;k<2;k++)if(seen[k]){
        const auto& sample=picked[k];out<<k<<" "<<sample.threshold<<"\n";
        for(const Coord& v:{sample.box.l,sample.box.h}){
            for(int j=0;j<5+d.shear;j++)out<<v[j]<<" ";
            out<<"\n";
        }
        for(const Mat& m:sample.t)for(const Vec& row:m){
            for(double x:row)out<<x<<" ";
            out<<"\n";
        }
    }
    assert(out);
}
