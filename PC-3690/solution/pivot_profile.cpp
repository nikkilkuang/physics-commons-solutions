// Stratified stochastic estimate of the size of the unrestricted comparison tree.
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
#include <random>

int main(int argc,char** argv){
    assert(argc==9);
    Domain d(argv[1]);Packets packets(argv[2],argv[3],d.shear+5);
    int budget=std::stoi(argv[4]),levels=std::stoi(argv[5]);std::mt19937_64 rng(std::stoull(argv[6]));
    std::ofstream report(argv[7]),sample(argv[8]);sample<<std::setprecision(17);
#ifdef PIVOT_SAVE_BOXES
    std::ofstream full_sample(std::string(argv[8])+".boxes");full_sample<<std::setprecision(17);
#endif
    Engine engine(d,0,10000000000000ULL,0,"/dev/null");
    engine.packets=&packets;
#ifdef PIVOT_RATIONAL
    std::string physical=argv[2];engine.rational.load(physical.substr(0,physical.find_last_of('/'))+"/physical_charges.txt",packets);
#endif
#ifdef PIVOT_MOVING
    std::string source=argv[2];
    engine.moving.load(source.substr(0,source.find_last_of('/'))+"/physical_charges.txt",packets);
#endif
    std::vector<Box> pop{d.initial},open;
    engine.retained_boxes=&open;
    long double estimate=1.;
    for(int lev=0;lev<=levels && !pop.empty();lev++){
        engine.level_offset=lev;open.clear();
        if((int)pop.size()>budget){std::shuffle(pop.begin(),pop.end(),rng);pop.resize(budget);}
        uint64_t last[8];for(int g=0;g<8;g++)last[g]=engine.leaf[g];
        for(auto b:pop)engine.visit(b,0,3,{{-1,-1}},-1);
        report<<lev<<" "<<pop.size()<<" "<<open.size()<<" "<<std::setprecision(14)<<estimate;
        for(int g=0;g<8;g++)report<<" "<<engine.leaf[g]-last[g];
        report<<std::endl;
        if((lev>=24 && lev%8==0)||lev==levels){
            std::shuffle(open.begin(),open.end(),rng);
            for(int i=0;i<std::min(36,(int)open.size());i++){
                Frame f(d,open[i]);sample<<lev;
                for(int k=0;k<5+d.shear;k++)sample<<" "<<f.mid[k];
                sample<<"\n";
#ifdef PIVOT_SAVE_BOXES
                full_sample<<lev;
                for(int j=0;j<5+d.shear;j++)full_sample<<" "<<open[i].l[j];
                for(int j=0;j<5+d.shear;j++)full_sample<<" "<<open[i].h[j];
                full_sample<<"\n";
#endif
            }
        }
        estimate*=2.L*open.size()/pop.size();
        pop.clear();pop.reserve(2*open.size());
        for(auto b:open){
            int split=-1;double width=-1.;
            for(int j=0;j<5+d.shear;j++)if(j!=4){
                double v=b.h[j]-b.l[j];if(j<4)v*=1.35/std::sqrt(b.h[j]*b.l[j]);
                if(v>width){width=v;split=j;}
            }
            assert(split>=0 && width>0.);
            Box left=b;double mid=(b.l[split]+b.h[split])*.5;
            left.h[split]=mid;b.l[split]=mid;
            pop.push_back(left);pop.push_back(b);
        }
    }
    return 0;
}
