// Exhaustive, restartable closed-box comparison for a marked candidate minimizer.
#include "pivot_marked_tools.hpp"
#include "pivot_marked_engine.hpp"
#include <chrono>
#include <memory>

struct MarkedTree {
    MarkedEngine& engine;
    int maxdepth;
    uint64_t limit;
    std::ostream& front;
    std::array<uint64_t,9> tally{};
    uint64_t nodes=0,retained=0;
    int deepest=0;
    void visit(MarkedState state,int level,int relative){
        nodes++;deepest=std::max(deepest,level);
        int why=engine.resolve(state,level);
        if(why){tally[why]++;return;}
        if(relative>=maxdepth || nodes>=limit){
            ++retained;tally[8]++;
            front.write(reinterpret_cast<const char*>(&level),sizeof(level));
            for(auto* c:{&state.box.l,&state.box.h})
                front.write(reinterpret_cast<const char*>(c->data()),15*sizeof(double));
            assert(front);return;
        }
        auto [l,h]=engine.branch(std::move(state),level);
        visit(std::move(l),level+1,relative+1);visit(std::move(h),level+1,relative+1);
    }
};

int main(int argc,char** argv){
    assert(argc>=17&&argc<=20);
    std::string dir=argv[1];Domain d(dir+"/input.txt");
    std::string table_path=dir.substr(0,dir.find_last_of('/'))+"/tangent_table.txt";
#ifdef PIVOT_CONVEX_HEAT
    table_path=dir+"/../../marked_tree/convex_heat/"+PIVOT_HEAT_FILE+"/table.txt";
#endif
    Packets p(dir+"/packets.txt",table_path,15);
#ifdef PIVOT_CONVEX_HEAT
    std::istringstream pinned(convex_heat_table);
    int grid,limit,weight_unit,matrix_unit;
    pinned>>grid>>limit>>weight_unit>>matrix_unit;
    assert(grid==p.table.grid && limit==p.table.cap && weight_unit==p.table.weight_unit &&
           matrix_unit==p.table.matrix_unit);
    for(const auto& cell:p.table.values)for(const auto& pair:cell)for(int64_t value:pair){
        int64_t expected;
        pinned>>expected;
        assert(pinned && value==expected);
    }
    p.base={convex_heat_base[0],convex_heat_base[1]};
#endif
    RationalTangents r;r.load(dir+"/physical_charges.txt",p);
    auto cap=std::stoull(argv[6]);int depth=std::stoi(argv[5]);
    unsigned mask=std::stoul(argv[8]);int rounds=std::stoi(argv[9]);
    assert(mask>0&&mask<16&&rounds>=0&&rounds<=40);
    MarkedEngine engine(d,p,r,rounds,std::stoi(argv[10])!=0);
    engine.split_mode=std::stoi(argv[11]);engine.period=std::stoi(argv[12]);
    engine.affine=true;engine.efficient=true;engine.contractions=std::stoi(argv[13])!=0;
    engine.linear_mode=std::stoi(argv[14]);
    if(argc>=18)engine.hull.incremental=std::stoi(argv[17])!=0;
    double area=std::stod(argv[15]),tol=std::stod(argv[16]);
    std::unique_ptr<MarkedEnergy> cache;
    if(area>0.){
        cache=std::make_unique<MarkedEnergy>(p,r,area,tol);
        cache->objective_mask=((mask&3)?1:0)|((mask&12)?2:0);engine.hull.energy=cache.get();
    }
    std::unique_ptr<MarkedVertices> vertex;
    if(argc>=19 && std::stoi(argv[18])){vertex=std::make_unique<MarkedVertices>();engine.hull.vertex=vertex.get();}
    if(argc>=20)engine.bank_mode=std::stoi(argv[19]);
    std::string name=argv[7],src=argv[2];
    std::ofstream front(name+".bin",std::ios::binary),report(name+".tsv");
    int first=std::stoi(argv[3]),stop=std::stoi(argv[4]);
    std::ifstream input;assert(first>=0&&stop>first);
    if(src=="ROOT"){assert(first==0&&stop==1);}
    else{input.open(src,std::ios::binary);input.seekg(int64_t(first)*(4+30*8));assert(input);}
    uint64_t offset=0;
    for(int j=first;j<stop;j++){
        MarkedState z{d.initial,mask};int level=0;
        if(src!="ROOT"){
            input.read(reinterpret_cast<char*>(&level),4);
            for(auto* c:{&z.box.l,&z.box.h})input.read(reinterpret_cast<char*>(c->data()),15*8);
            assert(input&&level>=0&&level<=200);
        }
        MarkedTree tree{engine,depth,cap,front};tree.visit(std::move(z),level,0);
        uint64_t leaves=0;for(auto v:tree.tally)leaves+=v;
        assert(tree.nodes==2*leaves-1);
        report<<j<<" "<<tree.nodes<<" "<<level<<" "<<tree.deepest<<" "<<offset<<" "<<offset+tree.retained;
        for(auto v:tree.tally)report<<" "<<v;
        report<<std::endl;assert(report);offset+=tree.retained;
    }
    std::cout<<"parents "<<stop-first<<" frontier "<<offset<<" hull_calls "<<engine.hull.calls
             <<" rounds "<<engine.hull.rounds<<" vertex_checks "<<engine.hull.exact;
    if(cache)std::cout<<" energy_requests "<<cache->calls<<" supports "<<cache->retangents;
    if(vertex)std::cout<<" vertex_groups "<<vertex->groups<<" built "<<vertex->built;
    if(engine.bank_mode)std::cout<<" bank_tests "<<engine.bank_tests<<" bank_pass "<<engine.bank_success;
    std::cout<<std::endl;
#ifdef MARKED_TIMING
    for(auto& [key,v]:MarkedClock::times)std::cout<<key<<" "<<v.first<<" "<<v.second<<"\n";
#endif
}
