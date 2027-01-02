// Necessary simultaneous successive bases in the marked least-plane chart.
using IVec = std::array<int,5>;

struct BasisRow {
    IVec z;
    double low;
    int parity;
};

struct BinarySpan {
    std::array<int,5> row{};
    int rank=0;
    bool insert(int x) {
        for(int j=4;j>=0;j--)if((x>>j)&1){
            if(row[j])x^=row[j];
            else {row[j]=x;++rank;return true;}
        }
        return false;
    }
};

struct PairedFrames {
    const Domain& d;
    const Box& b;
    ShortLists list;
    std::vector<BasisRow> rows[2];
    // The experimental traversal can use a stronger proved floor by changing its argument.
    double floor;
    int attempts=0;
    int reason=0;
    int bad_side=-1;
    std::array<int,10> bad_plane{};
    double bad_ratio=0.;
    static constexpr int budget=3000;
    double cap[5]={higher(11313./8000.),53./32.,111./64.,111./64.,higher(16./9.)};

    PairedFrames(const Domain& d,const Box& b,double floor=39./32.):d(d),b(b),list(d,b),floor(floor){}

    static int dot(const IVec& u,const IVec& v) {
        int s=0;
        for(int i=0;i<5;i++)s+=u[i]*v[i];
        return s;
    }
    static int parity(const IVec& u) {
        int r=0;
        for(int i=0;i<5;i++) r|=(std::abs(u[i])%2)<<i;
        return r;
    }
    static bool rank_ok(const std::vector<BasisRow>& side,const double* caps) {
        BinarySpan span;std::size_t k=0;
        for(int i=0;i<5;i++){
            while(k<side.size()&&side[k].low<=caps[i]) span.insert(side[k++].parity);
            if(span.rank<i+1)return false;
        }
        return true;
    }
    static long long det(const std::array<IVec,5>& basis) {
        // Laplace minors of the first k rows indexed by their column mask.
        std::array<long long,32> minor{};minor[0]=1;
        for(int m=1;m<32;m++){
            int r=__builtin_popcount(static_cast<unsigned>(m))-1;
            int sign=1;
            for(int j=4;j>=0;j--)if((m>>j)&1){
                minor[m]+=sign*basis[r][j]*minor[m^(1<<j)];
                sign=-sign;
            }
        }
        return minor[31];
    }
    bool choose(int s,int first,int depth,BinarySpan span,std::array<IVec,5>& basis,
                const std::vector<BasisRow>& opposite,bool reversing) {
        if(++attempts>=budget)return true;
        if(depth==5){
            if(std::abs(det(basis))!=1)return false;
            if(reversing)return true;
            std::array<IVec,5> dual{};
            return choose(1-s,0,0,{},dual,opposite,true);
        }
        const auto& candidates=reversing?opposite:rows[s];
        for(int j=first;j+5-depth<=int(candidates.size());j++){
            const auto& v=candidates[j];
            if(v.low>cap[depth])break;
            BinarySpan next=span;
            if(!next.insert(v.parity))continue;
            basis[depth]=v.z;
            if(reversing){
                if(choose(s,j+1,depth+1,next,basis,opposite,true))return true;
            }else{
                std::vector<BasisRow> compatible;
                for(const auto& w:opposite) if(std::abs(dot(v.z,w.z))<=1)compatible.push_back(w);
                if(rank_ok(compatible,cap)&&choose(s,j+1,depth+1,next,basis,compatible,false))return true;
            }
        }
        return false;
    }
    double length_upper(const ShortVector& v,int s)const {
        double h=0;
        for(int i=0;i<5;i++)h=higher(h+higher(list.hi[s][i]*square(v.y[i]).h));
        return h;
    }
    bool short_plane(int s) {
        // Exterior coordinates divided by the variable marked squared area p0*p1.
        // Covolumes on the dual side use det(diag(p))=1 to cancel repeated factors.
        double ratio[5][5]{};
        for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
            double r=1.;
            for(int k=0;k<5;k++){
                const int count=(s?int(k!=i&&k!=j):int(k==i||k==j))-int(k<2);
                if(count>0)r=higher(r*b.h[k]);
                else if(count<0)r=higher(r/b.l[k]);
            }
            ratio[i][j]=r;
        }
        auto& cand=list.vectors[s];
        for(std::size_t a=0;a<cand.size();a++)for(std::size_t c=0;c<a;c++){
            const auto& u=cand[a];const auto& w=cand[c];
            bool independent=false;
            double h=0.;
            for(int i=0;i<5&&h<1.;i++)for(int j=i+1;j<5&&h<1.;j++){
                if(u.z[i]*w.z[j]!=u.z[j]*w.z[i])independent=true;
                Range r=range_sub(range_mul(u.y[i],w.y[j]),range_mul(u.y[j],w.y[i]));
                h=higher(h+higher(ratio[i][j]*square(r).h));
            }
            if(h<1.&&independent){
                bad_side=s;bad_ratio=h;
                int k=0;
                for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)bad_plane[k++]=u.z[i]*w.z[j]-u.z[j]*w.z[i];
                return true;
            }
        }
        return false;
    }
    int exclude(){
        for(int s=0;s<2;s++){
            ShortVector v;
            list.enumerate(s,0,v,0.,cap[4]);
            for(const auto& w:list.vectors[s]){
                if(length_upper(w,s)<floor)return reason=1;
                int p=parity(w.z);
                if(p)rows[s].push_back({w.z,w.low,p});
            }
            std::sort(rows[s].begin(),rows[s].end(),[](const auto& x,const auto& y){return x.low<y.low;});
            if(!rank_ok(rows[s],cap))return reason=2;
            if(short_plane(s))return reason=3;
        }
        if(lower(std::max(floor,rows[0][0].low)*std::max(floor,rows[1][0].low))>=higher(49./25.))return reason=4;
        int s=rows[0].size()>rows[1].size();
        std::array<IVec,5> basis{};
        if(!choose(s,0,0,{},basis,rows[1-s],false))return reason=5;
        return 0;
    }
};
