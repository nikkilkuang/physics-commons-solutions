#define PIVOT_RATIONAL
#define main pivot_original_main
#include "pivot_cover.cpp"
#undef main

int main(int argc,char** argv){
    assert(argc==6);Domain d(argv[1]);Packets packets(argv[2],argv[3],5+d.shear);
    RationalTangents moving;moving.load(argv[4],packets);
    std::ifstream in(argv[5]);Coord row{};
    std::cout<<std::setprecision(17);
    while(in>>row[0]){
        for(int j=1;j<5+d.shear;j++)in>>row[j];assert(in);
        Box x{};x.l=row;x.h=row;Frame f(d,x);
        const auto s=packets.tangent(f.mid,f.gram),t=moving.make(packets,f.mid,f.gram);
        for(auto& support:{s,t})for(int k=0;k<2;k++)std::cout<<support.intercept[k]-f.midpoint(support.tensor[k])<<" ";
        std::cout<<"\n";
    }
}
