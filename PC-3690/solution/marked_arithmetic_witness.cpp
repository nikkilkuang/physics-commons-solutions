// Export the production affine models for comparison with direct Arb evaluations.
#include "pivot_marked_tools.hpp"
#include "pivot_marked_polytope.hpp"
#include <memory>

template<class Array>
void output(const Array& a) {
    for(auto v:a) std::cout<<" "<<v;
}

int main(int argc,char** argv) {
    assert(argc==3);
    Domain domain(std::string(argv[1])+"/input.txt");
    std::ifstream input(argv[2]);
    std::cout<<std::setprecision(17);
    int count;
    input>>count;
    for(int index=0;index<count;index++) {
        Box b{};
        for(auto* end:{&b.l,&b.h}) for(auto& x:*end)input>>x;
        Frame frame(domain,b);
        MarkedAffine affine(frame,151./128.,79./64.);
        std::cout<<"B "<<index;output(affine.mid);std::cout<<"\n";
        ShortLists lists(domain,b);
        for(int side=0;side<2;side++) {
            ShortVector v;
            lists.enumerate(side,0,v,0.,higher(16./9.));
            for(const auto& z:lists.vectors[side]) {
                auto bound=affine.vector_limit(z,side);
                std::cout<<"V "<<side;output(z.z);
                std::cout<<" "<<bound.lower<<" "<<bound.upper<<" "<<bound.negative;
                output(bound.coeff);std::cout<<"\n";
            }
        }
        int queries;
        input>>queries;
        for(int j=0;j<queries;j++) {
            Dual tensor{};Coord linear{};
            for(auto& m:tensor)for(auto& row:m)for(double& x:row) input>>x;
            for(auto& x:linear)input>>x;
            double threshold,vertex_threshold;
            input>>threshold>>vertex_threshold;
            MarkedLinearSystem system(frame);
            system.rows.clear();
            system.trace(tensor,linear,threshold);
            Box narrowed=b;
            bool ok=system.narrow(narrowed,2);
            std::cout<<"T "<<j<<" "<<ok<<" "<<system.rows.size();
            output(narrowed.l);output(narrowed.h);
            if(!system.rows.empty()) {
                const auto& row=system.rows.back();
                std::cout<<" "<<row.b;output(row.a);output(system.low);output(system.high);
            }
            std::cout<<"\n";
            frame.vertices(b);
            assert(frame.vc>0);
            auto blocked=std::make_unique<MarkedVertices>();
            blocked->reset(frame);
            std::cout<<"C "<<j<<" "<<frame.direct(tensor,vertex_threshold,nullptr,nullptr,&linear)
                     <<" "<<blocked->check(frame,tensor,vertex_threshold,nullptr,nullptr,&linear)<<"\n";
        }
    }
    assert(input);
}
