// Positive corner enclosure in common normalized Gram coordinates.
// For any convex mixture G of the vertices G_j, set g=det(G)^(1/5).
struct CornerHull {
    std::vector<Dual> vertex;
    double rho=1.;
    bool available=false;
    void construct(const Frame& f){
        const auto& edges=f.domain.edges;
        vertex.reserve(1024);
        for(int mask=0;mask<1024;mask++){
            Mat v=f.a,c{},li{},j{};
            for(int k=0;k<10;k++){
                auto [a,b]=edges[k];
                v[a][b]=v[b][a]=v[a][b]+(mask&(1<<k)?1:-1)*f.radius[a][b];
            }
            double d=1.;
            for(int a=0;a<5;a++)for(int b=0;b<=a;b++){
                double t=v[a][b];
                for(int h=0;h<b;h++)t-=c[a][h]*c[b][h];
                if(a==b){if(t<1.e-6)return;d*=t;c[a][a]=std::sqrt(t);}
                else c[a][b]=t/c[b][b];
            }
            double q=std::pow(d,-.2);
            rho=std::max(rho,q/f.q*inner(f.inv,v)/5);
            for(int b=0;b<5;b++)for(int a=b;a<5;a++){
                double t=(b==a);for(int h=b;h<a;h++)t-=c[a][h]*li[h][b];
                li[a][b]=t/c[a][a];
            }
            for(int a=0;a<5;a++)for(int b=0;b<=a;b++){
                double t=0.;for(int h=a;h<5;h++)t+=li[h][a]*li[h][b];
                j[a][b]=j[b][a]=t/q;
                v[a][b]=v[b][a]=q*v[a][b];
            }
            vertex.push_back({v,j});
        }
        rho+=1.e-9;available=true;
    }
    bool below(const Dual& t,double limit) const{
        if(!available)return false;
        for(auto& pair:vertex){
            double a=inner(t[0],pair[0]),b=inner(t[1],pair[1]);
            if(std::max(a+b,a/rho+b*rho)>=limit-safe)return false;
        }
        return true;
    }
};

bool dual_frame_possible(const Frame& f){
    // Lower support for w'G^{-1}w from the variational formula at G=f.a.
    // The ternary list contains every member of the opposite successive basis.
    const std::array<double,5> maxlen{cap,53./32,111./64,111./64,16./9};
    std::array<std::array<Vec,5>,5> echelon{};
    std::array<int,5> ranks{};
    for(auto v:f.domain.probes){
        Vec x{};for(int i=0;i<5;i++)for(int j=0;j<5;j++)x[i]+=f.inv[i][j]*v[j];
        double lower0=0.,upper0=0.;
        for(int i=0;i<5;i++){
            lower0+=v[i]*x[i];
            for(int j=0;j<5;j++)upper0+=std::abs(x[i]*x[j])*f.radius[i][j];
        }
        double low=lower0*lower0/std::max(1.e-9,lower0+upper0)-safe;
        for(int k=0;k<5;k++){
            if(ranks[k]>k || low>maxlen[k]*f.qhi || (k==0&&low>49./25))continue;
            Vec row=v;
            for(int i=0;i<5;i++)if(std::abs(row[i])>1.e-8){
                if(echelon[k][i][i]){
                    double c=row[i];
                    for(int j=i;j<5;j++)row[j]-=c*echelon[k][i][j];
                }else{
                    double c=row[i];
                    for(int j=i;j<5;j++)echelon[k][i][j]=row[j]/c;
                    ranks[k]++;break;
                }
            }
        }
        if(ranks==std::array<int,5>{1,2,3,4,5})return true;
    }
    return false;
}
