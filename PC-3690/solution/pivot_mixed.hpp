// The linear program proposes nonnegative weights. A separate full-box trace
// comparison is required for every success, including its rounded coefficients.
constexpr int mix_rows=36, mix_dim=15;
struct MixRow {
    const Dual* T=nullptr;
    double threshold=0, constant=0, norm=1;
    Coord linear{};
};

void linear_proposal(const Frame& f,MixRow& r) {
    r.constant=-r.threshold;
    for(int s=0;s<2;s++)for(int i=0;i<5;i++){
        const Mat& T=(*r.T)[s]; Vec y{};
        double v=0;
        for(int j=0;j<5;j++){
            for(int k=0;k<5;k++)y[j]+=T[j][k]*f.n[s][i][k];
            v+=y[j]*f.n[s][i][j];
        }
        double middle=.5*(f.pl[s][i]+f.ph[s][i]);
        r.constant+=middle*v;
        r.linear[i]+=(s?-.5:.5)*(f.ph[s][i]-f.pl[s][i])*v;
        for(int k=0;k<f.domain.shear;k++){
            auto [p,q]=f.domain.axes[k];
            double der=0.;
            if(s==0 && i==p)der=2*y[q];
            if(s==1 && f.inv[q][i]!=0.){
                for(int j=0;j<5;j++)der+=y[j]*f.inv[j][p];
                der*= -2*f.inv[q][i];
            }
            r.linear[5+k]+=middle*der*f.rad[5+k];
        }
    }
    double l2=0.;for(double t:r.linear)l2+=t*t;
    r.norm=std::max(1.e-8,std::max(std::sqrt(l2),.25*std::abs(r.constant)));
}

void simplex_weights(const std::vector<MixRow>& rows,int dim,std::array<double,mix_rows>& weights) {
    // Maximize z at y in [0,1]^dim with z-2*a*y <= B+c-sum(a).
    const int m=rows.size()+dim,n=dim+1;
    double t[mix_rows+mix_dim+1][mix_dim+2]{},shift=1.;
    int base[mix_rows+mix_dim],non[mix_dim+1];
    for(size_t i=0;i<rows.size();i++){
        auto& r=rows[i];
        double rhs=r.constant;
        for(int j=0;j<dim;j++){rhs-=r.linear[j];t[i][j]=-2*r.linear[j]/r.norm;}
        t[i][dim]=1;t[i][n]=rhs/r.norm;
        shift=std::max(shift,1.-t[i][n]);
    }
    for(size_t i=0;i<rows.size();i++)t[i][n]+=shift;
    for(int j=0;j<dim;j++){int i=rows.size()+j;t[i][j]=t[i][n]=1.;}
    for(int i=0;i<m;i++)base[i]=n+i;
    for(int j=0;j<n;j++)non[j]=j;
    t[m][dim]=-1.;
    for(int it=0;it<80;it++){
        int s=-1,r=-1;double best=-1.e-9,rat=1.e100;
        for(int j=0;j<n;j++)if(t[m][j]<best){best=t[m][j];s=j;}
        if(s<0)break;
        for(int i=0;i<m;i++)if(t[i][s]>1.e-9){
            double v=t[i][n]/t[i][s];
            if(v<rat-1.e-10||(std::abs(v-rat)<=1.e-10&&(r<0||base[i]<base[r]))){rat=v;r=i;}
        }
        if(r<0)return;
        double inv=1./t[r][s];
        for(int i=0;i<=m;i++)if(i!=r){
            double v=t[i][s]*inv;
            if(v!=0.)for(int j=0;j<=n;j++)if(j!=s)t[i][j]-=t[r][j]*v;
            t[i][s]=-v;
        }
        for(int j=0;j<=n;j++)if(j!=s)t[r][j]*=inv;
        t[r][s]=inv;std::swap(base[r],non[s]);
    }
    for(int j=0;j<n;j++){
        int i=non[j]-n;
        if(i>=0 && i<(int)rows.size() && rows[i].T)
            weights[i]=std::max(0.,t[m][j])/rows[i].norm;
    }
}

struct MixBank {
    std::vector<Dual> vectors;
    explicit MixBank(const Domain& d){
        vectors.resize(d.probes.size());
        for(size_t k=0;k<vectors.size();k++){
            const auto& v=d.probes[k];
            for(int i=0;i<5;i++)for(int j=0;j<5;j++)vectors[k][v.kind][i][j]=v.v[i]*v.v[j];
        }
    }
};

void keep_closest(std::vector<std::pair<double,int>>& ranked,size_t n){
    size_t used=std::min(n,ranked.size());
    std::partial_sort(ranked.begin(),ranked.begin()+used,ranked.end());
    ranked.resize(used);
}

std::vector<MixRow> common_rows(const Frame& f,const MixBank& bank) {
    std::vector<MixRow> rows;rows.reserve(mix_rows);
    std::vector<std::pair<double,int>> choices;
    for(int i=0;i<(int)f.domain.centers.size();i++){
        double x=f.midpoint(f.domain.centers[i]);
        if(x<11.75)choices.push_back({x,i});
    }
    keep_closest(choices,9);
    for(auto [v,i]:choices)rows.push_back({&f.domain.centers[i],f.domain.center_limit-1.e-10});
    choices.clear();
    for(int i=0;i<(int)bank.vectors.size();i++){
        double r=f.domain.probes[i].floor;
        double q=f.midpoint(bank.vectors[i])/r;
        if(q<1.35)choices.push_back({q,i});
    }
    keep_closest(choices,17);
    for(auto [v,i]:choices)rows.push_back({&bank.vectors[i],f.domain.probes[i].floor});
    for(auto& r:rows)linear_proposal(f,r);
    for(int sg:{1,-1}){
        MixRow r;
        for(int i=0;i<5;i++){
            r.linear[i]=sg*.5*std::log(f.box.h[i]/f.box.l[i]);
            r.constant+=sg*.5*std::log(f.box.h[i]*f.box.l[i]);
        }
        double a=0.;for(double v:r.linear)a+=v*v;
        r.norm=std::max(1.e-8,std::sqrt(a));rows.push_back(r);
    }
    return rows;
}

bool mixed_comparison(const Frame& f,std::vector<MixRow>& rows){
    if(rows.size()<4)return false;
    assert(rows.size()<=mix_rows);
    std::array<double,mix_rows> weights{};
    simplex_weights(rows,5+f.domain.shear,weights);
    double high=*std::max_element(weights.begin(),weights.end());
    if(!(high>0. && std::isfinite(high)))return false;
    Dual T{};double threshold=0.,mass=1.,hr=1.;int used=0;
    for(size_t k=0;k<rows.size();k++)if(rows[k].T&&weights[k]>0.){
        double w=std::floor(0x1p24*(weights[k]/high))*0x1p-24;
        if(w==0)continue;
        used++;threshold+=w*rows[k].threshold;hr+=std::abs(w*rows[k].threshold);
        for(int s=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<5;j++){
            double value=w*(*rows[k].T)[s][i][j];
            T[s][i][j]+=value;mass+=std::abs(value);
        }
    }
    if(used<2)return false;
    for(int s=0;s<2;s++)for(int i=0;i<5;i++)T[s][i][i]+=0x1p-38*mass;
    return f.below(T,threshold-0x1p-38*hr);
}
