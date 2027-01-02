// Tangents at a pair of independent positive matrices for numerical hull trials.
#define PIVOT_RATIONAL
#define PIVOT_AUX
#define main pivot_unused_main
#include "pivot_cover.cpp"
#undef main
#include <memory>

static std::unique_ptr<Domain> trial_domain;
static std::unique_ptr<Packets> trial_packets;
static RationalTangents trial_tangents;

extern "C" void setup_trial(const char* path){
    std::string dir=path;
    trial_domain=std::make_unique<Domain>(dir+"/input.txt");
    trial_packets=std::make_unique<Packets>(dir+"/packets.txt",dir.substr(0,dir.find_last_of('/'))+"/tangent_table.txt",15);
    trial_tangents.load(dir+"/physical_charges.txt",*trial_packets);
}
extern "C" void tangent_trial(const double* z,const double* grams,int reciprocal,double* result){
    Coord center;
    std::copy(z,z+15,center.begin());
    Dual g;
    for(int s=0,k=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,k++)
        g[s][i][j]=g[s][j][i]=grams[k];
    auto t=trial_tangents.make(*trial_packets,center,g,reciprocal!=0);
    for(int o=0;o<2;o++){
        int k=31*o;
        result[k++]=t.intercept[o];
        for(auto& m:t.tensor[o])for(int i=0;i<5;i++)for(int j=0;j<=i;j++)
            result[k++]=(i==j?1.:2.)*m[i][j];
    }
}
extern "C" int center_trial(const double* z,double* t){
    Coord coord;
    std::copy(z,z+15,coord.begin());
    auto pick=trial_domain->aux.query(coord,1200);
    int k=0;
    for(int j=0;j<pick.n;j++)
        for(auto& m:trial_domain->aux.rows[pick.ids[j]].T)
            for(int i=0;i<5;i++)for(int h=0;h<=i;h++)t[k++]=(h==i?1.:2.)*m[i][h];
    return pick.n;
}
