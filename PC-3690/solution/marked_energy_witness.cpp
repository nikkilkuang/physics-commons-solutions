// Read the frozen production headers. The independent checker receives the
// active original label indices and the returned support, plus its input Gram pair.
#include <pivot_marked_tools.hpp>

int main(int argc,char** argv){
    assert(argc==5);
    std::string path=argv[1];
    Domain d(path+"/input.txt");
    Packets p(path+"/packets.txt",argv[2],5+d.shear);
    RationalTangents r;r.load(argv[3],p);
    double area=std::stod(argv[4]);
#ifdef FIXED_ENERGY_TEST
    MarkedEnergy e(p,r,area,0.,&d);
#else
    assert(d.shear==10);
    MarkedEnergy e(p,r,area,0.);
#endif
    std::cout<<std::setprecision(17);
    int id,rev;
    while(std::cin>>id>>rev){
        assert(id>=0&&id<int(p.bank.size())&&(rev==0||rev==1));
        std::array<double,30> g;
        for(double& x:g)std::cin>>x;
        assert(std::cin);
        Support s=e.make(id,g,rev);
        const auto& active=e.templates[id];const auto& input=r.lists[id];
        std::vector<int> ids;
        for(size_t i=0,j=0;i<input.size()&&j<active.size();i++){
            const auto& a=input[i];const auto& b=active[j];
            if(a.slot!=b.slot||a.den!=b.den||a.weight!=b.weight)continue;
            bool match=true;
            for(int k=0;k<15;k++)
                match&=(a.xx[k]==b.xx[k]&&a.yy[k]==b.yy[k]&&a.xy[k]==b.xy[k]);
            if(match){ids.push_back(i);j++;}
        }
        assert(ids.size()==active.size());
        std::cout<<id<<" "<<rev<<" "<<ids.size()<<"\n";
        for(int i:ids)std::cout<<i<<" ";
        std::cout<<"\n";
        for(int o=0;o<2;o++){
            std::cout<<s.intercept[o]<<"\n";
            for(const auto& part:s.tensor[o]){
                for(const auto& row:part)for(double x:row)std::cout<<x<<" ";
                std::cout<<"\n";
            }
        }
    }
}
