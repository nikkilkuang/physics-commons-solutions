#include "pivot_marked_polytope.hpp"

// A search for any remaining global-minimum competitor in either marked orientation.
struct MarkedState {
    Box box;
    unsigned need;
    std::array<HullCert,4> inherited{};
    std::vector<MarkedCut> cuts;
};
struct MarkedEngine {
    const Domain& d;
    const MarkedRows geometry;
    const Packets& p;
    const RationalTangents& r;
    MarkedHull hull;
    int iterations;
    int period=3,split_mode=0;
    bool affine=false;
    bool efficient=false;
    bool contractions=false;
    int linear_mode=0;
    int bank_mode=0;
    struct GlobalCert {Dual matrix;std::array<double,30> flat;double cutoff,area,length,wa,wq,norm;bool geometric;};
    std::array<std::vector<GlobalCert>,4> certificates;
    std::array<int,4> position{};
    uint64_t bank_tests=0,bank_success=0;
    void record(int index,const HullCert& c){
        if(!bank_mode || !c.valid || c.box_energy)return;
        double norm=1.;for(auto& side:c.T)for(auto& row:side)for(double v:row)norm+=std::abs(v);
        // Remove the local affine cuts. All other rows are globally necessary,
        // with the vector and area lower thresholds restored on a later box.
        double gross=1.+std::abs(c.cutoff)+std::abs(c.local_intercept)+norm;
        std::array<double,30> flat{};
        for(int s=0,k=0;s<2;s++)for(int j=0;j<5;j++)for(int i=0;i<=j;i++,k++)
            flat[k]=(i==j?1.:2.)*c.T[s][j][i];
        GlobalCert q{c.T,flat,c.cutoff-c.local_intercept-1.e-8*gross,c.area,c.length,c.area_weight,c.length_weight,norm,c.geometry};
        auto& bank=certificates[index];int capacity=bank_mode>=2?192:80;
        if(int(bank.size())<capacity)bank.push_back(q);
        else{bank[position[index]]=q;position[index]=(position[index]+1)%capacity;}
    }
    bool replay_bank(const Frame& f,int k,double area,double length,bool& geom){
        MARKED_TIME("certificate_bank");
        std::array<double,30> metric{};
        for(int s=0,n=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,n++)metric[n]=f.gram[s][i][j];
        struct Pick {const GlobalCert* q=nullptr;double score=0.,c=0.;};
        std::array<Pick,6> best{};int n=0;
        for(auto& cert:certificates[k]){
            double c=cert.cutoff-cert.wa*std::max(0.,cert.area-area)-cert.wq*std::max(0.,cert.length-length);
            c-=1.e-9*(1.+std::abs(c)+cert.wa+cert.wq);
            double value=0.;for(int i=0;i<30;i++)value+=cert.flat[i]*metric[i];
            double score=(c-value)/cert.norm;if(score<=0.)continue;
            if(n==6&&score<=best[5].score)continue;
            int j=std::min(n,5);
            while(j>0 && score>best[j-1].score){best[j]=best[j-1];j--;}
            best[j]={&cert,score,c};n=std::min(6,n+1);
        }
        int count=bank_mode>=2?5:2;
        for(int j=0;j<std::min(n,count);j++){
            const auto& b=best[j];bank_tests++;
            if(hull.check(f,b.q->matrix,b.c)){
                bank_success++;geom=b.q->geometric;return true;
            }
        }
        return false;
    }
    bool mirrors;
    std::array<uint64_t,9> exits{};
    MarkedEngine(const Domain& d,const Packets& p,const RationalTangents& r,int n,bool mirror):
        d(d),geometry(d),p(p),r(r),hull(p,r),iterations(n),mirrors(mirror){}
    int resolve(MarkedState& x,int level){
        MARKED_TIME("resolve");
        auto& b=x.box;
        if(!contract(d,b))return 1;
        if(!x.cuts.empty()){
            Frame f(d,b);MarkedAffine ranges(f,0.,0.);
            for(const auto& c:x.cuts)ranges.constraint(c.a,c.b);
            if(!ranges.narrow(b)||!contract(d,b))return 2;
        }
        if(level%3==0&&(!phase_steps(d,b)||!least_steps(d,b)||!MarkedFlag(d,b).narrow()||!contract(d,b)))
            return 2;
        if(level>=4&&level%4==0&&(!WedgeSweep(b).possible(12,2)||!contract(d,b)))return 2;
        if(contractions&&level>=8&&level%3==0){
            MARKED_TIME("rank_contraction");
            Frame frame(d,b);
            double area=std::max(151./128.,lower(std::sqrt(lower(b.l[0]*b.l[1]))));
            MarkedAffine ranges(frame,area,(x.need&3)?79./64.:159./128.);
            ranges.prepare(true);if(!ranges.narrow(b)||!contract(d,b))return 2;
        }
        Frame f(d,b);
        double q=(x.need&3)?79./64.:159./128.;
        double area2=std::max((151./128.)*(151./128.),lower(b.l[0]*b.l[1]));
        q=std::max(q,lower(lower(4.*lower(area2*area2))/9.));
        for(const auto& v:d.kz)if(projected(f,v,0,v.kind)<f.pl[0][v.kind]-small)return 2;
        for(const auto& v:d.probes)if(projected(f,v,v.kind,0)<q-small)return 3;
        f.vertices(b);if(f.vc==0)return 1;
        if(hull.vertex)hull.vertex->reset(f);
        for(int k=0;k<4;k++)if((x.need>>k&1)&&x.inherited[k].valid){
            const auto& c=x.inherited[k];
            double mid=f.midpoint(c.T);
            if(c.affine_used)for(int j=0;j<15;j++)mid+=c.affine[j]*(j<5?std::log(f.mid[j]):f.mid[j]);
            if(mid<c.cutoff&&hull.check(f,c.T,c.cutoff,nullptr,nullptr,c.affine_used?&c.affine:nullptr)){
                if(c.geometry)return 4;
                x.need^=1u<<k;
            }
        }
        if(bank_mode && level>=10){
            double area=std::max(151./128.,lower(std::sqrt(lower(b.l[0]*b.l[1]))));bool geometric=false;
            for(int k=0;k<4;k++)if((x.need>>k&1)&&replay_bank(f,k,area,q,geometric)){
                if(geometric)return 4;
                x.need^=1u<<k;
            }
        }
        if(!x.need)return 5;
        if(level<6)return 0;
        const Dual* nearest=nullptr;double mind=1.e100;
        for(auto& t:d.centers){double v=f.midpoint(t);if(v<mind){mind=v;nearest=&t;}}
        auto picked=d.aux.query(f.mid,340);
        for(int j=0;j<picked.n;j++){
            const auto& t=d.aux.rows[picked.ids[j]].T;
            double v=f.midpoint(t);if(v<mind){mind=v;nearest=&t;}
        }
        if(nearest&&mind<10.76&&hull.check(f,*nearest,10.76-small))return 4;
        if(level>=12&&mirrors&&level%2==0){
            for(auto pair:geometry.reflect.sample(f,5)){
                Dual t{};double th=geometry.reflect.coefficients(pair,t);
                if(f.midpoint(t)<th&&hull.check(f,t,th))return 4;
            }
        }
        if(level<10||(period>=3&&level%period==period-1))return 0;
        Support first[2]{};
        for(int side=0;side<2;side++){
            if(!(x.need&(5u<<side)))continue;
#ifdef PIVOT_MARKED_POOL
            if(level>=44 && level%4==0 && hull.energy)
                first[side]=hull.energy->get(f.mid,f.gram,side,true);
            else
#endif
                first[side]=hull.at(f.mid,f.gram,side);
            const auto& s=first[side];
            for(int o=0;o<2;o++){
                int k=2*o+side;
                if((x.need>>k&1)&&f.midpoint(s.tensor[o])<s.intercept[o]&&hull.check(f,s.tensor[o],s.intercept[o]-small))
                    x.need^=1u<<k;
            }
        }
        if(!x.need)return 5;
        if(iterations==0||level<12||level%period!=0)return 0;
#ifdef PIVOT_STATIONARY_SHIFT
        hull.displacements.reset(f);
#endif
        auto rows=geometry.make(f,q,mirrors,affine);
        for(const auto& cut:x.cuts){
            HullVector v{};for(int i=0;i<15;i++)v.a[30+i]=cut.a[i];
            rows.push_back({v,cut.b,std::max(.07,.08*std::abs(cut.b)),3});
        }
        Box possible{};bool has_box=false;
        for(int k=0;k<4;k++)if(x.need>>k&1){
            bool closed=hull.find(f,rows,k/2,k%2,iterations,x.inherited[k],efficient,&first[k%2]);
            record(k,x.inherited[k]);
            if(closed){
                if(x.inherited[k].geometry)return 4;
                x.need^=1u<<k;
                continue;
            }
            if(linear_mode){
                MARKED_TIME("affine_system");
                MarkedLinearSystem sys(f);
                for(auto& row:rows)sys.trace(row);
                const auto& s=first[k%2];
                sys.trace(s.tensor[k/2],{},s.intercept[k/2]-small);
#ifdef PIVOT_STATIONARY_SHIFT
                HullRow shift{};
                if(hull.displacements.propose(f.gram,s.tensor[k/2],s.intercept[k/2]-small,k/2,shift))
                    sys.trace(shift);
#endif
                const auto& c=x.inherited[k];
                if(c.valid)sys.trace(c.T,c.affine,c.cutoff);
                Box narrowed=b;
                if(!sys.narrow(narrowed,linear_mode)){x.need^=1u<<k;continue;}
                if(!has_box){possible=narrowed;has_box=true;}
                else for(int j=0;j<15;j++){
                    possible.l[j]=std::min(possible.l[j],narrowed.l[j]);
                    possible.h[j]=std::max(possible.h[j],narrowed.h[j]);
                }
            }
        }
        if(has_box)b=possible;
        return x.need?0:6;
    }
    int axis(const MarkedState& state)const{
        const Box& b=state.box;
        int split=-1;double width=-1.;
        for(int j=0;j<15;j++)if(j!=4||split_mode){
            double v=b.h[j]-b.l[j];if(j<5)v/=std::sqrt(b.h[j]*b.l[j]);
            double multiplier=0.;
            for(int k=0;k<4;k++)if((state.need>>k&1)&&state.inherited[k].valid){
                const auto& c=state.inherited[k];
                double rate=c.curvature[j];
                if(split_mode==2)rate+=1.5*c.slope[j];
                if(split_mode>=3)rate=.18+.45*rate+2.*c.slope[j];
                multiplier=std::max(multiplier,rate);
            }
            if(!split_mode||!multiplier)v*=j<5?1.35:1.;
            else v*=.06+multiplier;
            if(v>width){width=v;split=j;}
        }
        assert(split>=0&&width>0.);return split;
    }
    std::pair<MarkedState,MarkedState> branch(MarkedState state,int level){
        MARKED_TIME("branch");
        int fallback=axis(state);
        if(split_mode>=4 && level>=3 && state.cuts.size()<14){
            const auto& b=state.box;Frame f(d,b);
            double area=std::max(151./128.,lower(std::sqrt(lower(b.l[0]*b.l[1]))));
            MarkedAffine aff(f,area,(state.need&3)?79./64.:159./128.);
            std::vector<MarkedGap> gaps;aff.gaps=&gaps;aff.prepare(false);
            double best=split_mode==4?.27:.13;const MarkedGap* chosen=nullptr;
            for(auto& gap:gaps){
                double mid=0.,e=0.;
                for(int i=0;i<15;i++){mid+=gap.a[i]*aff.mid[i];e+=std::abs(gap.a[i])*aff.rad[i];}
                double l=mid-e,h=mid+e;
                for(const auto& c:state.cuts){
                    double ab=0.,aa=1.e-20;
                    for(int i=0;i<15;i++){double v=c.a[i]*aff.rad[i];ab+=v*gap.a[i]*aff.rad[i];aa+=v*v;}
                    double w=ab/aa,base=w*c.b,err=0.;
                    for(int i=0;i<15;i++){double v=gap.a[i]-w*c.a[i];base+=v*aff.mid[i];err+=std::abs(v)*aff.rad[i];}
                    if(w>0.)l=std::max(l,base-err-1.e-8);else h=std::min(h,base+err+1.e-8);
                }
                if(l>=gap.left-1.e-6 || h<=gap.right+1.e-6)continue;
                double balance=std::min(gap.left-l,h-gap.right)/std::max(1.e-8,h-l);
                double score=gap.score*(.8+balance);
                if(score>best){best=score;chosen=&gap;}
            }
            if(chosen){
                MarkedState left=state;
                MarkedCut cut{chosen->a,chosen->right};state.cuts.push_back(cut);
                for(auto& a:cut.a)a=-a;cut.b=-chosen->left;left.cuts.push_back(cut);
                return {std::move(left),std::move(state)};
            }
        }
        auto [l,h]=children(state.box,fallback);
        MarkedState left=state;left.box=l;state.box=h;return {std::move(left),std::move(state)};
    }
    static std::pair<Box,Box> children(const Box& b,int dim){
        Box l=b,h=b;double m=(b.l[dim]+b.h[dim])*.5;
        assert(b.l[dim]<m&&m<b.h[dim]);l.h[dim]=m;h.l[dim]=m;return {l,h};
    }
};
