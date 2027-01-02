// Estimate the complete tree with inherited objectives and valid affine trace mixtures.
#include "pivot_marked_tools.hpp"
#include "pivot_marked_engine.hpp"
#include <chrono>
#include <memory>
#include <random>
int main(int argc,char** argv){
    assert(argc==9||(argc>=11&&argc<=20));std::string dir=argv[1];
    Domain d(dir+"/input.txt");Packets p(dir+"/packets.txt",dir.substr(0,dir.find_last_of('/'))+"/tangent_table.txt",15);
    RationalTangents r;r.load(dir+"/physical_charges.txt",p);
    int budget=std::stoi(argv[2]),levels=std::stoi(argv[3]);std::mt19937_64 gen(std::stoull(argv[4]));
    int n=std::stoi(argv[5]);unsigned mask=std::stoul(argv[6]);bool mirrors=std::stoi(argv[7])!=0;
    assert(mask>0&&mask<16&&n>=0&&n<=40);
    std::ofstream report(std::string(argv[8])+".tsv"),samples(std::string(argv[8])+".boxes");samples<<std::setprecision(17);
    MarkedEngine engine(d,p,r,n,mirrors);
    if(argc>=11){engine.split_mode=std::stoi(argv[9]);engine.period=std::stoi(argv[10]);}
    if(argc>=12)engine.affine=std::stoi(argv[11])!=0;
    if(argc>=13)engine.efficient=std::stoi(argv[12])!=0;
    if(argc>=14)engine.contractions=std::stoi(argv[13])!=0;
    if(argc>=15)engine.linear_mode=std::stoi(argv[14]);
    std::unique_ptr<MarkedEnergy> cache;
    if(argc>=16){
        cache=std::make_unique<MarkedEnergy>(p,r,std::stod(argv[15]),argc>=17?std::stod(argv[16]):0.);
        cache->objective_mask=((mask&3)?1:0)|((mask&12)?2:0);
        engine.hull.energy=cache.get();
    }
    if(argc>=18)engine.hull.incremental=std::stoi(argv[17])!=0;
    std::unique_ptr<MarkedVertices> vertex;
    if(argc>=19 && std::stoi(argv[18])){vertex=std::make_unique<MarkedVertices>();engine.hull.vertex=vertex.get();}
    if(argc>=20)engine.bank_mode=std::stoi(argv[19]);
    std::vector<MarkedState> pop{{d.initial,mask}},open;
    long double size=1.;
    for(int level=0;level<=levels&&!pop.empty();level++){
        if(int(pop.size())>budget){std::shuffle(pop.begin(),pop.end(),gen);pop.resize(budget);}
        open.clear();auto start=std::chrono::steady_clock::now();std::array<int,8> counts{};
        auto c=engine.hull.calls,steps=engine.hull.rounds,checks=engine.hull.exact;
        for(auto& node:pop){
            int t=engine.resolve(node,level);counts[t]++;if(!t)open.push_back(std::move(node));
        }
        double wall=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        report<<level<<" "<<pop.size()<<" "<<open.size()<<" "<<std::setprecision(12)<<size<<" "<<wall;
        for(auto v:counts)report<<" "<<v;
        report<<" "<<engine.hull.calls-c<<" "<<engine.hull.rounds-steps<<" "<<engine.hull.exact-checks<<std::endl;
        if(level>=12&&level%4==0){
            for(int j=0;j<std::min(36,int(open.size()));j++){
                auto& node=open[j];samples<<level;
                for(auto x:node.box.l)samples<<" "<<x;
                for(auto x:node.box.h)samples<<" "<<x;
                samples<<" "<<node.need<<"\n";
            }
        }
        size*=2.L*open.size()/pop.size();
        pop.clear();
        for(auto& x:open){
            auto [l,h]=engine.branch(std::move(x),level);
            pop.push_back(std::move(l));pop.push_back(std::move(h));
        }
    }
}
