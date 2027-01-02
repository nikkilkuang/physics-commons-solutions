// Experimental moving binary compression. Used only by the population profiler.
struct MovingCharge {
    int slot, weight;
    double scale;
    using Counts=std::array<int,15>;
    Counts xx{},yy{},xy{};
};
struct MovingSupports {
    std::vector<std::vector<MovingCharge>> charges;
    void load(const std::string& file,const Packets& fixed){
        size_t total;double c[2];std::ifstream in(file);in>>total>>c[0]>>c[1];assert(in);
        charges.resize(fixed.bank.size());size_t count=0;
        for(size_t i=0;i<fixed.bank.size();i++){
            auto& a=charges[i];a.resize(fixed.bank[i].rows.size());
            for(size_t j=0;j<a.size();j++){
                auto& z=a[j];int den;std::array<int,5>x,y;
                in>>z.slot>>den;
                for(auto& q:x){in>>q;assert(std::abs(q)<256);}
                for(auto& q:y){in>>q;assert(std::abs(q)<256);}
                const auto& row=fixed.bank[i].rows[j];
                assert(in && row.slot==z.slot && den>0);count++;
                z.weight=int(row.weight);z.scale=c[z.slot%2]/den;
                for(int h=0,t=0;h<5;h++)for(int k=0;k<=h;k++,t++){
                    z.xx[t]=x[h]*x[k];z.yy[t]=y[h]*y[k];z.xy[t]=x[h]*y[k]+y[h]*x[k];
                }
            }
        }
        assert(count==total);
    }
    Support make(const Packets& fixed,const Coord& mid,const Dual& G)const{
        const auto& bank=charges[fixed.closest(mid)];const auto& tab=fixed.table;
        const int stride=tab.cap*tab.grid+1;
        std::array<std::array<double,15>,2> M{};
        double intercept[2]{},T[2][2][15]{};
        for(int s=0;s<2;s++)for(int a=0,t=0;a<5;a++)for(int h=0;h<=a;h++,t++)
            M[s][t]=G[s][a][h]*(a==h?1:2);
        for(const auto& z:bank){
            int s=z.slot%2;
            double u=0.,v=0.,w=0.,q;
            for(int k=0;k<15;k++)u+=M[s][k]*z.xx[k];
            if(z.slot>=2){
                for(int k=0;k<15;k++){v+=M[s][k]*z.yy[k];w+=M[s][k]*z.xy[k];}
                w*=.5;q=z.scale*z.scale*(u*v-w*w);
            }else q=z.scale*u;
            assert(q>0.);
            if(q>tab.cap+1.)continue;
            int n=std::max(z.slot>=2?tab.grid/2:tab.grid,int(std::round(tab.grid*q)));
            if(n>=stride)continue;
            const auto& ab=tab.values[z.slot*stride+n];double A[15];
            if(z.slot<2){for(int k=0;k<15;k++)A[k]=z.scale*z.xx[k];}
            else{
                double wt=z.scale/std::sqrt(u*v-w*w);
                for(int k=0;k<15;k++)A[k]=wt*(v*z.xx[k]+u*z.yy[k]-w*z.xy[k]);
            }
            for(int o=0;o<2;o++){
                double alpha=double(ab[o][0])*z.weight,beta=double(ab[o][1])*z.weight;
                intercept[o]+=alpha;
                for(int k=0;k<15;k++)T[o][s][k]+=beta*A[k];
            }
        }
        Support ret{};
        for(int o=0;o<2;o++){
            ret.intercept[o]=fixed.base[o]+intercept[o]/tab.weight_unit-1.e-8;
            for(int s=0;s<2;s++)for(int a=0,t=0;a<5;a++)for(int b=0;b<=a;b++,t++)
                ret.tensor[o][s][a][b]=ret.tensor[o][s][b][a]=T[o][s][t]/tab.weight_unit+(a==b?1.e-8:0.);
        }
        return ret;
    }
};
