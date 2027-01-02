// Export the chosen displacement and the guarded trace row for an independent check.
#include <map>
#define PIVOT_MARKED_POOL
#define PIVOT_STATIONARY_SHIFT
#define PIVOT_SHIFT_AUDIT
#include <pivot_marked_tools.hpp>

int main(int argc,char** argv){
    assert(argc==3);
    std::string dir=argv[1];Domain d(dir+"/input.txt");
    Packets p(dir+"/packets.txt",argv[2],15);
    RationalTangents r;r.load(dir+"/physical_charges.txt",p);
    MarkedEnergy energy(p,r,2.7,0.);MarkedDisplacement shift;
    std::cout<<std::setprecision(17);
    for(int index;std::cin>>index;){
        Box box{};
        for(auto& a:box.l)std::cin>>a;
        for(auto& a:box.h)std::cin>>a;
        assert(std::cin);Frame frame(d,box);shift.reset(frame);
        for(int reverse=0;reverse<2;reverse++){
            auto z=energy.get(frame.mid,frame.gram,reverse,true);
            for(int o=0;o<2;o++){
                HullRow row{};double b=z.intercept[o]-small;
                bool ok=shift.propose(frame.gram,z.tensor[o],b,o,row);
                std::cout<<index<<" "<<reverse<<" "<<o<<" "<<ok<<"\n";
                if(!ok)continue;
                for(int k:{shift.audit_u,shift.audit_v}){
                    for(double x:shift.dirs[k].v)std::cout<<x<<" ";std::cout<<"\n";
                }
                std::cout<<shift.audit_step<<" "<<shift.audit_scale<<" "<<shift.audit_penalty<<" "<<b<<" "<<row.threshold<<"\n";
                for(auto tensor:{z.tensor[o],row.T.matrices(true)}){
                    for(const auto& m:tensor){
                        for(const auto& line:m)for(double x:line)std::cout<<x<<" ";
                        std::cout<<"\n";
                    }
                }
            }
        }
    }
}
