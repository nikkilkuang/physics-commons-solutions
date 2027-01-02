// Certify a complete chart or a consecutive range of previously retained boxes.
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
#include <sstream>

int main(int argc,char** argv) {
    assert(argc==11);
    // chart, packets, table, input or ROOT, first, stop, depth, per-root cap, output prefix, sample count
    Domain domain(argv[1]);
    Packets packets(argv[2],argv[3],5+domain.shear);
    std::string source=argv[4],out=argv[9];
    uint64_t first=std::stoull(argv[5]),stop=std::stoull(argv[6]);
    assert(first<stop);
    const int depth=std::stoi(argv[7]);
    const uint64_t cap=std::stoull(argv[8]);
    std::ifstream input;
    assert(sizeof(double)==8&&std::numeric_limits<double>::is_iec559);
    size_t stride=2*(5+domain.shear)*sizeof(double);
    if(source!="ROOT"){
        input.open(source,std::ios::binary|std::ios::ate);
        assert(input && size_t(input.tellg())%stride==0 && stop<=size_t(input.tellg())/stride);
        input.seekg(first*stride);
    }else assert(first==0 && stop==1);
    std::ofstream frontier(out+".bin",std::ios::binary);
    std::ofstream report(out+".txt");
    Engine engine(domain,depth,cap,std::stoi(argv[10]),out+".samples");
    engine.packets=&packets;engine.frontier=&frontier;
#ifdef PIVOT_RATIONAL
    std::string folder=argv[2];folder=folder.substr(0,folder.find_last_of('/'));
    std::string file=folder+"/physical_charges.txt";
    if(!std::ifstream(file))file=folder.substr(0,folder.find_last_of('/'))+"/physical_charges.txt";
    engine.rational.load(file,packets);
#endif
#ifdef PIVOT_RESUME
    // Re-evaluate a resumed rectangle immediately with the new charge template.
    if(source!="ROOT")engine.level_offset=9;
#endif
    for(uint64_t k=first;k<stop;k++){
        Box box=domain.initial;
        if(source!="ROOT"){
            input.read(reinterpret_cast<char*>(box.l.data()),stride/2);
            input.read(reinterpret_cast<char*>(box.h.data()),stride/2);
            assert(input);
            for(int j=0;j<5+domain.shear;j++)assert(box.l[j]>=domain.initial.l[j]&&box.h[j]<=domain.initial.h[j]&&box.l[j]<=box.h[j]);
        }
        uint64_t left=engine.nodes,prior=engine.total_open,oldleaves[8];
        for(int i=0;i<8;i++)oldleaves[i]=engine.leaf[i];
        engine.node_cap=left+cap;
        engine.visit(box,0,3,{{-1,-1}},-1);
        uint64_t count=engine.nodes-left;
        report<<k<<" "<<count<<" "<<prior<<" "<<engine.total_open;
        uint64_t sum=0;
        for(int i=0;i<8;i++){auto d=engine.leaf[i]-oldleaves[i];report<<" "<<d;sum+=d;}
        assert(count==2*sum-1);
        report<<std::endl;
    }
    frontier.flush();assert(frontier && size_t(frontier.tellp())==stride*engine.total_open);
    engine.finish();
}
