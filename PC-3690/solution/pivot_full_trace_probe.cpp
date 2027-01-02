// Compare determinant and shear vertex tests with a Taylor upper bound on the same input boxes.
#define PIVOT_CERTIFY
#define PIVOT_GEOM
#define PIVOT_LEAST
#define PIVOT_AUX
#define PIVOT_RATIONAL
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
int main(int argc,char**argv){
    assert(argc==6);Domain d(argv[1]);Packets p(argv[2],argv[3],15);RationalTangents r;
    std::string inp=argv[1];r.load(inp.substr(0,inp.find_last_of('/'))+"/physical_charges.txt",p);
    std::ifstream in(argv[4]);std::ofstream out(argv[5]);int lev;
    while(in>>lev){
        Box b{};for(int j=0;j<15;j++)in>>b.l[j];for(int j=0;j<15;j++)in>>b.h[j];assert(in);
        Frame f(d,b);f.vertices(b);assert(f.vc);
        Support s=r.make(p,f.mid,f.gram);
        int aff=0,exact=0,center=0,alt=0;
        for(int k=0;k<2;k++){
            double t=s.intercept[k]-small;
            if(f.below(s.tensor[k],t))aff|=1<<k;
            if(f.direct(s.tensor[k],t))exact|=1<<k;
        }
        auto n=d.aux.query(f.mid,600);
        std::vector<std::pair<double,int>> pos;
        for(int j=0;j<n.n;j++)pos.push_back({f.midpoint(d.aux.rows[n.ids[j]].T),n.ids[j]});
        std::sort(pos.begin(),pos.end());
        for(int j=0;j<std::min(int(pos.size()),5);j++){
            const auto& T=d.aux.rows[pos[j].second].T;
            if(f.below(T,10.76-small))center=1;
            if(f.direct(T,10.76-small))alt=1;
        }
        out<<lev<<" "<<aff<<" "<<exact<<" "<<center<<" "<<alt<<" "<<s.intercept[0]-f.midpoint(s.tensor[0])<<" "<<s.intercept[1]-f.midpoint(s.tensor[1])<<"\n";
    }
}
