// A paired trace comparison in the scalar plus quaternary fixed locus.
#include "pivot_marked_tools.hpp"
#include "pivot_marked_polytope.hpp"

struct FixedTree {
    const Domain& domain;
    const MixBank vectors;
    MarkedHull hull;
    std::ostream& frontier;
    int max_depth, rounds, linear_mode, deepest=0;
    uint64_t cap,nodes=0,open=0,leaf[8]{},halves[2]{};
    using Certificates=std::array<HullCert,2>;
    FixedTree(const Domain& d,const Packets& p,const RationalTangents& r,std::ostream& stream,
              int depth,int iterations,int mode):
        domain(d),vectors(d),hull(p,r),frontier(stream),max_depth(depth),rounds(iterations),linear_mode(mode){}

    std::vector<HullRow> geometry(const Frame& f)const{
        std::vector<HullRow> rows;
        std::vector<std::pair<double,int>> choices;
        for(int i=0;i<int(domain.centers.size());i++)choices.push_back({f.midpoint(domain.centers[i]),i});
        keep_closest(choices,18);
        for(auto [value,i]:choices)MarkedRows::append(rows,domain.centers[i],domain.center_limit-small);
        choices.clear();
        for(int i=0;i<int(vectors.vectors.size());i++){
            double score=f.midpoint(vectors.vectors[i])/domain.probes[i].floor;
            choices.push_back({score,i});
        }
        keep_closest(choices,32);
        for(auto [value,i]:choices)MarkedRows::append(rows,vectors.vectors[i],domain.probes[i].floor);
        return rows;
    }

    int resolve(Box& b,int level,int& need,Certificates& saved){
        if(!contract(domain,b))return 1;
        if(level%3==0&&(!phase_steps(domain,b)||!contract(domain,b)))return 2;
        Frame f(domain,b);
        for(const auto& v:domain.kz)
            if(projected(f,v,0,v.kind)<f.pl[0][v.kind]-small)return 2;
        for(const auto& v:domain.probes)
            if(projected(f,v,v.kind,0)<v.floor-small)return 3;
        f.vertices(b);
        if(!f.vc)return 1;
        for(int k=0;k<2;k++)if((need>>k&1)&&saved[k].valid){
            auto& c=saved[k];
            if(f.midpoint(c.T)<c.cutoff && hull.check(f,c.T,c.cutoff)){
                if(c.geometry)return 4;
                need^=1<<k;halves[k]++;
            }
        }
        if(!need)return 5;
        const auto rows=geometry(f);
        for(auto& row:rows){
            Dual t=row.T.matrices(true);
            if(f.midpoint(t)<row.threshold&&hull.check(f,t,row.threshold))return 4;
        }
        Support s=hull.at(f.mid,f.gram,false);
        for(int k=0;k<2;k++)if(need>>k&1){
            if(f.midpoint(s.tensor[k])<s.intercept[k]&&hull.check(f,s.tensor[k],s.intercept[k]-small)){
                need^=1<<k;halves[k]++;
            }
        }
        if(!need)return 5;
        if(level%2!=0)return 0;
        bool kept=false;Box merged{};
        for(int k=0;k<2;k++)if(need>>k&1){
            auto& c=saved[k];
            if(hull.find(f,rows,k,false,rounds,c,true,&s)){
                if(c.geometry)return 4;
                need^=1<<k;halves[k]++;continue;
            }
            Box local=b;
            if(linear_mode){
                MarkedLinearSystem sys(f);
                for(auto& row:rows)sys.trace(row);
                sys.trace(s.tensor[k],{},s.intercept[k]-small);
                if(c.valid)sys.trace(c.T,{},c.cutoff);
                for(const auto& cut:domain.cuts){
                    Coord a{};
                    for(int j=0;j<5;j++)if(cut.mask>>j&1)a[j]=1.;
                    sys.add(a,MarkedAffine::log_value(cut.lower)-1.e-10);
                }
                if(!sys.narrow(local,linear_mode)){need^=1<<k;halves[k]++;continue;}
            }
            if(!kept){merged=local;kept=true;}
            else for(int j=0;j<domain.shear+5;j++){
                merged.l[j]=std::min(merged.l[j],local.l[j]);
                merged.h[j]=std::max(merged.h[j],local.h[j]);
            }
        }
        if(kept)b=merged;
        return need?0:5;
    }
    int axis(const Box& box,int mask,const Certificates& saved)const{
        int split=-1;double best=-1.;
        for(int j=0;j<5+domain.shear;j++){
            double width=box.h[j]-box.l[j];
            if(j<5)width/=std::sqrt(box.h[j]*box.l[j]);
            double weight=0.;
            for(int k=0;k<2;k++)if((mask>>k&1)&&saved[k].valid)
                weight=std::max(weight,.22+.45*saved[k].curvature[j]+2.*saved[k].slope[j]);
            width*=weight?weight:(j<5?1.35:1.);
            if(width>best){best=width;split=j;}
        }
        assert(split>=0&&best>0.);return split;
    }
    void visit(Box b,int level,int need,Certificates saved){
        nodes++;deepest=std::max(deepest,level);
        int result=resolve(b,level,need,saved);
        if(result){leaf[result]++;return;}
        if(level>=max_depth||nodes>=cap){
            open++;leaf[level>=max_depth?6:7]++;
            for(auto* t:{&b.l,&b.h})
                frontier.write(reinterpret_cast<const char*>(t->data()),(5+domain.shear)*8);
            assert(frontier);return;
        }
        int j=axis(b,need,saved);
        double mid=(b.l[j]+b.h[j])/2;
        assert(b.l[j]<mid&&mid<b.h[j]);
        Box child=b;child.h[j]=mid;b.l[j]=mid;
        visit(child,level+1,need,saved);visit(b,level+1,need,saved);
    }
};

int main(int argc,char** argv){
    assert(argc==11||argc==14);
    Domain d(argv[1]);assert(d.shear==6);
    Packets p(argv[2],argv[3],5+d.shear);
    std::string path=argv[2];path=path.substr(0,path.find_last_of('/'));
    std::string file=path+"/physical_charges.txt";
    if(!std::ifstream(file))file=path.substr(0,path.find_last_of('/'))+"/physical_charges.txt";
    RationalTangents rational;rational.load(file,p);
    double area=argc==14?std::stod(argv[13]):3.4;
    MarkedEnergy energy(p,rational,area,.09,&d);
    std::string source=argv[4],out=argv[9];
    std::ofstream front(out+".bin",std::ios::binary),report(out+".txt"),samples(out+".samples");
    int rounds=argc==14?std::stoi(argv[11]):26,linear=argc==14?std::stoi(argv[12]):2;
    FixedTree tree(d,p,rational,front,std::stoi(argv[7]),rounds,linear);
    if(area>0.)tree.hull.energy=&energy;
    tree.hull.incremental=true;
    size_t a=std::stoull(argv[5]),b=std::stoull(argv[6]),stride=16*(5+d.shear);
    const uint64_t limit=std::stoull(argv[8]);std::ifstream in;
    if(source=="ROOT"){assert(a==0&&b==1);}
    else{
        in.open(source,std::ios::binary|std::ios::ate);
        assert(a<b&&size_t(in.tellg())%stride==0&&b<=size_t(in.tellg())/stride);
        in.seekg(a*stride);
    }
    for(size_t i=a;i<b;i++){
        Box box=d.initial;
        if(source!="ROOT"){
            for(auto* c:{&box.l,&box.h})in.read(reinterpret_cast<char*>(c->data()),stride/2);
            assert(in);
        }
        uint64_t old[8];std::copy(tree.leaf,tree.leaf+8,old);
        uint64_t n=tree.nodes,v=tree.open;tree.cap=n+limit;
        tree.visit(box,0,3,{});
        report<<i<<" "<<tree.nodes-n<<" "<<v<<" "<<tree.open;
        uint64_t sum=0;for(int j=0;j<8;j++){sum+=tree.leaf[j]-old[j];report<<" "<<tree.leaf[j]-old[j];}
        assert(tree.nodes-n==2*sum-1);report<<std::endl;
    }
    front.flush();assert(front&&size_t(front.tellp())==stride*tree.open);
    std::cerr<<"nodes "<<tree.nodes<<" maxdepth "<<tree.deepest<<" terminals";
    for(auto n:tree.leaf)std::cerr<<" "<<n;
    std::cerr<<" objectives "<<tree.halves[0]<<" "<<tree.halves[1]<<" open "<<tree.open
             <<" tangents "<<energy.retangents<<" dynamic_closed 0\n";
}
