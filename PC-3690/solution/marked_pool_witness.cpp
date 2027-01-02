// Export the pooled labels and the exact stored supports at prescribed matrices.
#include <map>
#define PIVOT_MARKED_POOL
#include <pivot_marked_tools.hpp>

int main(int argc,char** argv){
    assert(argc==3);
    std::string dir=argv[1];
    Domain d(dir+"/input.txt");Packets p(dir+"/packets.txt",argv[2],15);
    RationalTangents r;r.load(dir+"/physical_charges.txt",p);
    MarkedEnergy e(p,r,2.7,0.);
    std::cout<<std::setprecision(17)<<e.keys.size()<<"\n";
    for(size_t i=0;i<e.keys.size();i++){
        for(auto v:e.keys[i])std::cout<<v<<" ";
        std::cout<<e.pool[i].den<<" "<<e.pool[i].weight<<"\n";
    }
    int rev;
    while(std::cin>>rev){
        std::array<double,30> g;
        for(double& x:g)std::cin>>x;
        assert(std::cin && (rev==0||rev==1));
        int id=e.select_crop(g,true);
        const auto& chosen=e.templates[id];
        size_t j=0;
        std::cout<<chosen.size()<<"\n";
        for(size_t i=0;i<e.pool.size()&&j<chosen.size();i++){
            const auto& a=chosen[j];const auto& b=e.pool[i];
            if(a.slot==b.slot&&a.den==b.den&&a.xx==b.xx&&a.xy==b.xy&&a.yy==b.yy){
                std::cout<<i<<" ";j++;
            }
        }
        assert(j==chosen.size());std::cout<<"\n";
        auto s=e.make(id,g,rev);
        for(int o=0;o<2;o++){
            std::cout<<s.intercept[o]<<"\n";
            for(const auto& m:s.tensor[o]){
                for(const auto& row:m)for(double v:row)std::cout<<v<<" ";
                std::cout<<"\n";
            }
        }
    }
}
