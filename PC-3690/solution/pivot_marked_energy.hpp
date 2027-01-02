// Retangent a finite set of positive kernels in the physical least-plane coordinates.
// Each binary shape is a proposed determinant-one quadratic upper bound on twice the area.
struct MarkedEnergy {
    struct Row {
        std::array<double,16> xx{},yy{},xy{};
        int slot,weight,den;
        double maximum;
    };
    struct Record {
        std::array<double,30> gram;
        Support z;
    };
    const Packets& p;
    std::vector<std::vector<Row>> templates;
    std::array<std::vector<Record>,2> cache;
    int objective_mask=3,capacity=96;
    int next[2]{};
    uint64_t calls=0,retangents=0;
    double tolerance;
    std::array<double,2> metric_scale{{1.,1.}};
#ifdef PIVOT_MARKED_POOL
#include "pivot_marked_pool.hpp"
#endif
    static constexpr double eps=1.e-9;
    MarkedEnergy(const Packets& p,const RationalTangents& r,double area,double delta,const Domain* fixed=nullptr):
            p(p),templates(r.lists.size()),tolerance(delta){
        for(int s=0;s<2;s++){
            if(fixed)metric_scale[s]=r.scale[s];
            else assert(r.scale[s]>=1.&&r.scale[s]<1.+1.e-12);
        }
        for(size_t i=0;i<r.lists.size();i++){
            const auto& x=p.bank[i].anchor;
            Mat n{},inverse{};for(int j=0;j<5;j++)n[j][j]=inverse[j][j]=1.;
            if(fixed){
                for(int k=0;k<fixed->shear;k++)n[fixed->axes[k][0]][fixed->axes[k][1]]=x[5+k];
            }else{
                for(int j=0,k=5;j<5;j++)for(int h=j+1;h<5;h++,k++)n[j][h]=x[k];
            }
            for(int j=3;j>=0;j--)for(int h=j+1;h<5;h++)
                for(int k=j+1;k<=h;k++)inverse[j][h]-=n[j][k]*inverse[k][h];
            double g[2][16]{};
            for(int j=0,k=0;j<5;j++)for(int h=0;h<=j;h++,k++)for(int l=0;l<5;l++){
                g[0][k]+=(j==h?1.:2.)*n[l][h]*x[l]*n[l][j];
                g[1][k]+=(j==h?1.:2.)*inverse[h][l]*inverse[j][l]/x[l];
            }
            for(auto& a:r.lists[i]){
                int s=a.slot%2;double u=0.,v=0.,c=0.;
                for(int k=0;k<15;k++){u+=g[s][k]*a.xx[k];v+=g[s][k]*a.yy[k];c+=g[s][k]*a.xy[k]*.5;}
                double at=a.slot<2?u:std::sqrt(std::max(0.,u*v-c*c))/a.den;
                if(metric_scale[s]*at>(a.slot<2?2.*area:area))continue;
                Row z{};z.slot=a.slot;z.weight=a.weight;z.den=a.den;z.maximum=a.maximum;
                for(int k=0;k<15;k++){z.xx[k]=a.xx[k];z.yy[k]=a.yy[k];z.xy[k]=a.xy[k];}
                templates[i].push_back(z);
            }
            assert(templates[i].size()<10000);
        }
        for(auto& v:cache)v.reserve(capacity);
#ifdef PIVOT_MARKED_POOL
        assert(!fixed);prepare_pool(r,area);
#endif
    }
    Support make(int id,const std::array<double,30>& gram,bool rev)const{
        MARKED_TIME("energy_calculation");
        const auto& tab=p.table;const int stride=tab.cap*tab.grid+1;
        double g[2][16]{},acc[2][2][16]{},mass[2][2]{};
        int64_t offset[2]{};
        for(int s=0;s<2;s++)for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++)
            g[s][k]=gram[15*s+k]*(i==j?1.:2.);
        for(const auto& a:templates[id]){
            int s=a.slot%2;double x=0.,v=0.,w=0.;
            for(int k=0;k<15;k++)x+=g[s][k]*a.xx[k];
            double l=1.,t=0.,vcoef=0.;
            if(a.slot>=2){
                for(int k=0;k<15;k++){v+=g[s][k]*a.yy[k];w+=g[s][k]*a.xy[k];}
                w*=.5;double d=x*v-w*w;
                if(!(v>0.&&d>0.))continue;
                x=(metric_scale[s]*metric_scale[s])*d/(double(a.den)*a.den);
                if(x>tab.cap+1.)continue;
                // The rounded binary64 t and l themselves specify a legal shear and scale.
                t=std::clamp(-w/v,-8.,8.);
                l=std::clamp(v/std::sqrt(d),1./32.,32.);
                vcoef=l*t*t+1./l;
            }else x*=metric_scale[s];
            if(x>tab.cap+1.)continue;
            int k=std::max(a.slot<2?tab.grid:tab.grid/2,int(std::round(x*tab.grid)));
            if(k>=stride)continue;
            const auto& e=tab.values[(a.slot^int(rev))*stride+k];
            for(int o=0;o<2;o++)if((objective_mask>>o)&1){
                const int64_t alpha=e[o][0]*a.weight;
                assert(offset[o]<(1LL<<52)-alpha);offset[o]+=alpha;
                double b=(double(e[o][1])*a.weight/tab.weight_unit)/a.den*metric_scale[s];
                double a0=b*l,a1=a0*t,a2=b*vcoef;
                mass[o][s]+=a.maximum*(std::abs(a0)+std::abs(a1)+std::abs(a2));
                if(a.slot<2){
                    for(int j=0;j<15;j++)acc[o][s][j]+=a0*a.xx[j];
                }else{
                    for(int j=0;j<15;j++)
                        acc[o][s][j]+=(a0*a.xx[j]+a1*a.xy[j])+a2*a.yy[j];
                }
            }
        }
        Support z{};
        for(int o=0;o<2;o++){
            z.intercept[o]=p.base[o]+double(offset[o])/tab.weight_unit-eps;
            assert(std::abs(z.intercept[o])<1.e5);
            for(int s=0;s<2;s++){
                // Covers ten thousand accumulated rows, entrywise, then all five row entries.
                double bump=0x1p-33*(1.+mass[o][s]);assert(bump<.05);
                for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++)
                    z.tensor[o][s][i][j]=z.tensor[o][s][j][i]=acc[o][s][k]+(i==j?bump:0.);
            }
        }
        return z;
    }
    Support get(const Coord& mid,const Dual& g,bool rev,bool force=false){
        MARKED_TIME("energy_lookup");
        calls++;
        std::array<double,30> z{};
        for(int s=0,k=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,k++)z[k]=g[s][i][j];
        auto& records=cache[rev];double nearest=tolerance*tolerance;int pick=-1;
        for(int i=0;i<int(records.size());i++){
            double d=0.;for(int k=0;k<30;k++){double v=records[i].gram[k]-z[k];d+=v*v;}
            if(d<nearest){nearest=d;pick=i;}
        }
        if(pick>=0&&!force)return records[pick].z;
#ifdef PIVOT_MARKED_POOL
        int id=select_crop(z,force);
#else
        int id=p.closest(mid);
#endif
        retangents++;Record entry{z,make(id,z,rev)};
        if(int(records.size())<capacity)records.push_back(entry);
        else{records[next[rev]]=entry;next[rev]=(next[rev]+1)%capacity;}
        return entry.z;
    }
};
