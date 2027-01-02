// For each short vector, contract each coordinate on which its length is below cap.
// Rank r requires the union of the allowed parity classes to span r dimensions.
bool short_box(const ShortVector& v,int side,double cap,Box& b)const{
    if(v.low>cap)return false;
    const Box& source=f.box;
    double cost[5]{},weight[5]{};
    for(int i=0;i<5;i++){
        weight[i]=side?lower(1./source.h[i]):source.l[i];
        cost[i]=lower(weight[i]*square(v.y[i]).l);
    }
    for(int i=0;i<5;i++){
        double room=cap;
        for(int j=0;j<5;j++)if(j!=i)room=higher(room-cost[j]);
        if(room<0.)return false;
        const double sq=square(v.y[i]).l;
        if(sq>0.){
            if(side){
                if(room==0.)return false;
                b.l[i]=std::max(b.l[i],lower(sq/room));
            }else b.h[i]=std::min(b.h[i],higher(room/sq));
            if(b.l[i]>b.h[i])return false;
        }
        const double limit=higher(std::sqrt(higher(room/weight[i])));
        if(highabs(v.y[i])<=limit)continue;
        int first=side?0:i+1,stop=side?i:5;
        Range terms[5]{};
        for(int j=first;j<stop;j++){
            int k=5+(side?slot[j][i]:slot[i][j]);
            Range h{source.l[k],source.h[k]};
            terms[j]=side?range_mul(h,v.y[j]):range_scale(v.z[j],h);
        }
        for(int j=first;j<stop;j++){
            Range m=side?v.y[j]:Range{double(v.z[j]),double(v.z[j])};
            if(lowabs(m)<1.e-8)continue;
            Range rhs=side?range_sub({double(v.z[i]),double(v.z[i])},{-limit,limit})
                          :range_sub({-limit,limit},{double(v.z[i]),double(v.z[i])});
            for(int k=first;k<stop;k++)if(k!=j)rhs=range_sub(rhs,terms[k]);
            int axis=5+(side?slot[j][i]:slot[i][j]);
            if(!update_range(b,axis,range_mul(rhs,{lower(1./m.h),higher(1./m.l)})))return false;
        }
    }
    return true;
}

struct ParityBasis {
    unsigned rows[5]{};
    int rank=0;
    void insert(unsigned v){
        for(int j=4;j>=0;j--)if((v>>j)&1){
            if(rows[j])v^=rows[j];
            else{rows[j]=v;rank++;return;}
        }
    }
};

void rank_axes(const std::vector<ShortVector>& vectors,int side,double cap,int rank){
    std::array<Box,32> union_box;
    unsigned present=0;
    for(const auto& v:vectors){
        unsigned parity=0;
        for(int j=0;j<5;j++)parity|=unsigned(std::abs(v.z[j])%2)<<j;
        if(!parity || v.low>cap)continue;
        Box b=f.box;
        if(!short_box(v,side,cap,b))continue;
        if(present>>parity&1u){
            for(int j=0;j<15;j++){
                union_box[parity].l[j]=std::min(union_box[parity].l[j],b.l[j]);
                union_box[parity].h[j]=std::max(union_box[parity].h[j],b.h[j]);
            }
        }else{present|=1u<<parity;union_box[parity]=b;}
    }
    for(int j=0;j<15;j++)for(int sign:{1,-1}){
        const double outer=sign>0?f.box.l[j]:-f.box.h[j];
        ParityBasis basis;
        std::array<std::pair<double,unsigned>,31> ends;
        int n=0;
        for(unsigned mask=1;mask<32;mask++)if(present>>mask&1u){
            const auto& b=union_box[mask];
            double e=sign>0?b.l[j]:-b.h[j];
            if(e<=outer)basis.insert(mask);
            else ends[n++]={e,mask};
            if(basis.rank>=rank)break;
        }
        if(basis.rank>=rank)continue;
        std::sort(ends.begin(),ends.begin()+n);
        for(int h=0;h<n;h++){
            basis.insert(ends[h].second);
            if(basis.rank>=rank){
                double x=sign*ends[h].first;
                Coord a{};a[j]=sign;
                constraint(a,sign*(j<5?log_value(x):x));
                break;
            }
        }
        if(basis.rank<rank){constraint({},1.);return;}
    }
}
