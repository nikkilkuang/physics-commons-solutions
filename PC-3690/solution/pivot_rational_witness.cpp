#define PIVOT_RATIONAL
#define PIVOT_RATIONAL_AUDIT
#define main pivot_original_main
#include "pivot_cover.cpp"
#undef main

int main(int argc,char** argv){
    assert(argc==6||argc==7);
    Domain domain(argv[1]);
    Packets packets(argv[2],argv[3],5+domain.shear);
    RationalTangents rational;
    rational.load(argv[4],packets);
    std::ifstream in(argv[5]);Coord y{};
    std::cout<<std::setprecision(17);
    while(in>>y[0]){
        for(int i=1;i<5+domain.shear;i++)in>>y[i];
        assert(in);
        Box box{};box.l=y;box.h=y;Frame f(domain,box);
        const auto support=rational.make(packets,f.mid,f.gram,argc==7 && std::stoi(argv[6])!=0);
        std::cout<<packets.closest(f.mid)<<" "<<rational.selected_knots.size()<<"\n";
        for(const auto& a:rational.selected_reference){
            for(int64_t v:a)std::cout<<v<<" ";
            std::cout<<"\n";
        }
        for(int z:rational.selected_knots)std::cout<<z<<" ";
        std::cout<<"\n";
        for(int o=0;o<2;o++){
            std::cout<<support.intercept[o]<<"\n";
            for(int s=0;s<2;s++){
                for(const auto& row:support.tensor[o][s])for(double x:row)std::cout<<x<<" ";
                std::cout<<"\n";
            }
        }
    }
}
