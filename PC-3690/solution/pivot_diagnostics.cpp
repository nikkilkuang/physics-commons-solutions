// Values of the current finite support and best stored centers at sampled physical pivots.
#define PIVOT_AUX
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
int main(int argc,char**argv) {
    assert(argc==6);
    Domain d(argv[1]);Packets packets(argv[2],argv[3],d.shear+5);
    std::ifstream in(argv[4]);std::ofstream out(argv[5]);out<<std::setprecision(16);
    int lev;
    while(in>>lev){
        Box b{};
        for(int i=0;i<15;i++)in>>b.l[i];b.h=b.l;
        Frame f(d,b);
        auto z=packets.tangent(f.mid,f.gram);double best=1.e20,approx=1.e20;
        for(auto& t:d.centers)best=std::min(best,f.midpoint(t));
        auto list=d.aux.query(f.mid,500);
        for(int k=0;k<list.n;k++)approx=std::min(approx,f.midpoint(d.aux.rows[list.ids[k]].T));
        double bestaux=1.e20;
        for(auto& r:d.aux.rows)bestaux=std::min(bestaux,f.midpoint(r.T));
        out<<lev<<" "<<best<<" "<<approx<<" "<<bestaux<<" "<<z.intercept[0]-f.midpoint(z.tensor[0])<<" "<<z.intercept[1]-f.midpoint(z.tensor[1])<<"\n";
    }
}
