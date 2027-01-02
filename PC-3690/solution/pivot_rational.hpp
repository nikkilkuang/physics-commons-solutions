// Rational positive reference forms for the area bound at a pivot-box midpoint.
struct RationalTangents {
    using Counts=std::array<int32_t,15>;
    struct Row {
        Counts xx{},yy{},xy{};
        int slot,weight,den,maximum=0;
    };
    std::vector<std::vector<Row>> lists;
    double scale[2]{};
    static constexpr int64_t unit=1LL<<20;
#ifdef PIVOT_RATIONAL_AUDIT
    mutable std::vector<int> selected_knots;
    mutable int64_t selected_reference[2][15]{};
#endif

    void load(const std::string& path,const Packets& p){
        std::ifstream in(path);size_t count=0,total=0;
        in>>total>>scale[0]>>scale[1];assert(in && scale[0]>0 && scale[1]>0);
        lists.resize(p.bank.size());
        for(size_t i=0;i<lists.size();i++){
            auto& rows=lists[i];rows.resize(p.bank[i].rows.size());
            for(size_t j=0;j<rows.size();j++){
                auto& r=rows[j];int x[5],y[5];in>>r.slot>>r.den;
                for(auto& a:x){in>>a;assert(std::abs(a)<256);}
                for(auto& a:y){in>>a;assert(std::abs(a)<256);}
                assert(in && r.slot==p.bank[i].rows[j].slot && r.den>=1 && r.den<65536);
                r.weight=p.bank[i].rows[j].weight;count++;
                for(int a=0,k=0;a<5;a++)for(int b=0;b<=a;b++,k++){
                    r.xx[k]=x[a]*x[b];r.yy[k]=y[a]*y[b];r.xy[k]=x[a]*y[b]+x[b]*y[a];
                    r.maximum=std::max({r.maximum,std::abs(r.xx[k]),std::abs(r.yy[k]),std::abs(r.xy[k])});
                }
            }
        }
        assert(count==total);
    }

    static void reference(const Mat& g,int64_t* K){
        // The floating Cholesky only proposes an integral, nonsingular triangular R.
        Mat c{};int rr[5][5]{};
        for(int i=0;i<5;i++)for(int j=0;j<=i;j++){
            double v=g[i][j];for(int k=0;k<j;k++)v-=c[i][k]*c[j][k];
            if(i==j){assert(v>0.);c[i][j]=std::sqrt(v);}else c[i][j]=v/c[j][j];
            rr[i][j]=int(std::round(c[i][j]*64.));assert(std::abs(rr[i][j])<32768);
            if(i==j)assert(rr[i][i]>0);
        }
        for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++){
            int64_t v=0;for(int n=0;n<=j;n++)v+=int64_t(rr[i][n])*rr[j][n];
            K[k]=(i==j?1:2)*v;
        }
    }

    Support make(const Packets& packets,const Coord& mid,const Dual& gram,bool reciprocal=false)const{
        const auto& rows=lists[packets.closest(mid)];const auto& tab=packets.table;
        const int stride=tab.cap*tab.grid+1;constexpr int64_t guard=1LL<<61;
        int64_t intercept[2]{},acc[2][2][15]{},mass[2][2]{},K[2][15]{},kabs[2]{};
        for(int s=0;s<2;s++){
            reference(gram[s],K[s]);for(auto q:K[s])kabs[s]=std::max(kabs[s],int64_t(std::abs(q)));
        }
#ifdef PIVOT_RATIONAL_AUDIT
        selected_knots.clear();
        for(int s=0;s<2;s++)std::copy(K[s],K[s]+15,selected_reference[s]);
#endif
        for(const auto& row:rows){
            const int s=row.slot%2;int64_t u=0,v=0,twice=0;
            assert((__int128)15*kabs[s]*row.maximum<guard);
            for(int j=0;j<15;j++)u+=K[s][j]*row.xx[j];
            assert(u>0);int64_t tensor[15],maximum=0;double div=1.,at;
            if(row.slot<2){
                assert(row.den==1);at=scale[s]*double(u)/4096.;
                for(int j=0;j<15;j++)tensor[j]=row.xx[j];
                maximum=row.maximum;
            }else{
                for(int j=0;j<15;j++){v+=K[s][j]*row.yy[j];twice+=K[s][j]*row.xy[j];}
                assert(v>0 && twice%2==0);const int64_t w=twice/2;
                const __int128 sq=(__int128)u*v-(__int128)w*w;assert(sq>0 && sq<guard);
                div=double(row.den)*std::sqrt(double(int64_t(sq)));
                at=(scale[s]/row.den)*(scale[s]/row.den)*double(int64_t(sq))/(4096.*4096.);
                assert((__int128)(u+v+std::abs(w))*row.maximum<guard);
                for(int j=0;j<15;j++){
                    tensor[j]=v*row.xx[j]+u*row.yy[j]-w*row.xy[j];
                    maximum=std::max(maximum,int64_t(std::abs(tensor[j])));
                }
            }
#ifdef PIVOT_RATIONAL_AUDIT
            selected_knots.push_back(-1);
#endif
            if(at>tab.cap+1.)continue;
            int k=std::max(row.slot<2?tab.grid:tab.grid/2,int(std::round(at*tab.grid)));
            if(k>=stride)continue;
#ifdef PIVOT_RATIONAL_AUDIT
            selected_knots.back()=k;
#endif
            const auto& ab=tab.values[(row.slot^int(reciprocal))*stride+k];
            for(int o=0;o<2;o++){
                int64_t alpha=ab[o][0]*row.weight;
                assert(intercept[o]<guard-alpha);intercept[o]+=alpha;
                double quotient=double(ab[o][1])*unit/div;
                assert(quotient<double(guard));
                int64_t b=row.slot<2?ab[o][1]*unit:int64_t(std::ceil(quotient*(1.+0x1p-44)));
                assert((__int128)b*row.weight*std::max(int64_t(1),maximum)+mass[o][s]<guard);
                b*=row.weight;mass[o][s]+=b*maximum;
                for(int j=0;j<15;j++)acc[o][s][j]+=b*tensor[j];
            }
        }
        Support result{};
        for(int o=0;o<2;o++){
            result.intercept[o]=packets.base[o]+double(intercept[o])/tab.weight_unit-1.e-9;
            assert(std::abs(result.intercept[o])<1.e5);
            for(int s=0;s<2;s++)for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++){
                double z=scale[s]*double(acc[o][s][k])/(double(unit)*tab.weight_unit);
                assert(std::abs(z)<1.e5);
                result.tensor[o][s][i][j]=result.tensor[o][s][j][i]=z+(i==j?1.e-9:0.);
            }
        }
        return result;
    }
};
