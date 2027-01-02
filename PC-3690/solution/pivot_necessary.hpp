// Reduction and short-plane necessities on these rank-five physical charts.
struct Range {double l,h;};
Range range_add(Range a,Range b){return {lower(a.l+b.l),higher(a.h+b.h)};}
Range range_scale(double a,Range b){
    if(a>=0.)return {lower(a*b.l),higher(a*b.h)};
    return {lower(a*b.h),higher(a*b.l)};
}
Range range_mul(Range a,Range b){
    double t[4]={a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};
    return {lower(*std::min_element(t,t+4)),higher(*std::max_element(t,t+4))};
}
double highabs(Range a){return std::max(std::abs(a.l),std::abs(a.h));}
double lowabs(Range a){return std::max(0.,std::max(a.l,-a.h));}

bool phase_steps(const Domain& d,Box& b){
    std::array<std::array<int,5>,5> index;
    for(auto& row:index)row.fill(-1);
    for(int k=0;k<d.shear;k++)index[d.axes[k][0]][d.axes[k][1]]=k+5;
    for(const Probe& p:d.kz){
        int i=p.kind;
        if(p.v[i]!=0.)continue;
        double other=0.;
        for(int j=i+1;j<5;j++){
            Range z{p.v[j],p.v[j]};
            for(int k=j+1;k<5;k++){
                int t=index[j][k];
                if(t>=0&&p.v[k]!=0.)z=range_add(z,range_scale(p.v[k],{b.l[t],b.h[t]}));
            }
            double u=highabs(z);
            other=higher(other+higher(b.h[j]*higher(u*u)));
        }
        if(other>=b.l[i])continue;
        double sq=lower(1.-higher(other/b.l[i]));
        double dist=std::max(0.,lower(std::sqrt(std::max(0.,sq))));
        if(dist>.5)return false;
        Range v{},terms[5]{};
        for(int j=i+1;j<5;j++){
            int t=index[i][j];
            if(t>=0&&p.v[j]!=0.){
                terms[j]=range_scale(p.v[j],{b.l[t],b.h[t]});
                v=range_add(v,terms[j]);
            }
        }
        const double first=std::ceil(lower(lower(v.l-1.)+dist));
        const double last=std::floor(higher(v.h-dist));
        if(first>last)return false;
        double L=std::max(v.l,lower(first+dist)),H=std::min(v.h,higher(higher(last+1.)-dist));
        if(L>H)return false;
        for(int j=i+1;j<5;j++){
            int t=index[i][j];
            if(t<0||p.v[j]==0.)continue;
            Range rest{};
            for(int k=i+1;k<5;k++)if(k!=j)rest=range_add(rest,terms[k]);
            // The generator uses only minus one and plus one as nonzero coefficients.
            assert(std::abs(p.v[j])==1.);
            Range z=range_scale(p.v[j],{lower(L-rest.h),higher(H-rest.l)});
            b.l[t]=std::max(b.l[t],z.l);b.h[t]=std::min(b.h[t],z.h);
            if(b.l[t]>b.h[t])return false;
        }
    }
    return true;
}

struct ShortVector {
    std::array<int,5> z{};
    std::array<Range,5> y{};
    double low=0.;
};
struct ShortLists {
    const Box& b;
    std::array<std::array<Range,5>,5> N{};
    Vec hi[2]{},lo[2]{};
    std::vector<ShortVector> vectors[2];
    // In the full chart the normalized matrix has no centering or scale.
    ShortLists(const Domain& d,const Box& b):b(b){
        assert(d.shear==10);
        for(int k=0;k<10;k++){auto [i,j]=d.axes[k];N[i][j]={b.l[5+k],b.h[5+k]};}
        for(int i=0;i<5;i++){
            hi[0][i]=b.h[i];lo[0][i]=b.l[i];
            hi[1][i]=higher(1./b.l[i]);lo[1][i]=lower(1./b.h[i]);
        }
    }
    void enumerate(int s,int level,ShortVector& v,double sum,double cap=1.71+1.e-10){
        if(level==5){
            for(int x:v.z)if(x!=0){if(x>0){v.low=sum;vectors[s].push_back(v);}break;}
            return;
        }
        int i=s?level:4-level;
        Range delta{};
        if(s){
            for(int j=0;j<i;j++)
                delta=range_add(delta,range_scale(-1.,range_mul(N[j][i],v.y[j])));
        }else{
            for(int j=i+1;j<5;j++)delta=range_add(delta,range_scale(v.z[j],N[i][j]));
        }
        double span=higher(std::sqrt(higher(higher(cap-sum)/lo[s][i])));
        int first=int(std::ceil(lower(-delta.h-span))),last=int(std::floor(higher(-delta.l+span)));
        assert(first>=-64&&last<=64);
        for(int z=first;z<=last;z++){
            v.z[i]=z;v.y[i]=range_add({double(z),double(z)},delta);
            double m=lowabs(v.y[i]);
            double next=lower(sum+lower(lo[s][i]*lower(m*m)));
            if(next<=cap)enumerate(s,level+1,v,next,cap);
        }
    }
    bool possible(){
        const double amin=151./128.,amax=higher(327./250.);
        double plane_low=amin*amin,plane_high=higher(amax*amax);
        bool small_plane=false,small_dual=false;
        for(int s=0;s<2;s++){
            ShortVector v;enumerate(s,0,v,0.);
            double cap=std::min(higher(11313./8000.),higher(higher(49./25.)/b.l[0]));
            for(auto& entry:vectors[s])if(s==1&&entry.low<=cap)small_dual=true;
            for(size_t i=0;i<vectors[s].size();i++)for(size_t j=0;j<i;j++){
                auto &u=vectors[s][i],&w=vectors[s][j];
                if(small_plane && std::min(u.low,w.low)>1.37)continue;
                double qlo=0.,qhi=0.;
                bool independent=false;
                for(int l=0;l<5;l++)for(int k=0;k<l;k++){
                    if(u.z[k]*w.z[l]!=u.z[l]*w.z[k])independent=true;
                    Range p=range_add(range_mul(u.y[k],w.y[l]),range_scale(-1.,range_mul(u.y[l],w.y[k])));
                    double a=lowabs(p),c=highabs(p);
                    qlo=lower(qlo+lower(lower(lo[s][k]*lo[s][l])*lower(a*a)));
                    qhi=higher(qhi+higher(higher(hi[s][k]*hi[s][l])*higher(c*c)));
                }
                if(!independent)continue;
                if(qhi<plane_low)return false;
                if(qlo<=plane_high)small_plane=true;
            }
        }
        return small_plane&&small_dual;
    }
};
