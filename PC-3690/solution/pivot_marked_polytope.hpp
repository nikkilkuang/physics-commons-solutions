// Affine upper bounds for the paired traces over one marked comparison box.
// The LP proposes nonnegative combinations. Only their guarded interval bounds are used.
struct MarkedLinearSystem {
    struct Row {Coord a{}; double b=0.;};
    const Frame& f;
    Coord low{}, high{}, center{}, logr{};
    std::vector<Row> rows;
    static constexpr int vars=15;
    explicit MarkedLinearSystem(const Frame& f):f(f){
        for(int j=0;j<vars;j++){
            if(j<5){
                low[j]=MarkedAffine::log_value(f.box.l[j])-1.e-12;
                high[j]=MarkedAffine::log_value(f.box.h[j])+1.e-12;
                center[j]=MarkedAffine::log_value(f.mid[j]);
                logr[j]=std::max(center[j]-low[j],high[j]-center[j])+1.e-12;
            }else{low[j]=f.box.l[j];high[j]=f.box.h[j];center[j]=f.mid[j];}
        }
        for(int sign:{1,-1}){
            Coord v{};for(int j=0;j<5;j++)v[j]=sign;add(v,-1.e-10);
        }
    }
    void add(const Coord& a,double bound){
        // Transform a.x >= bound to an inequality on the unit box.
        Row row;double base=bound,span=0.,least=0.,gross=1.+std::abs(bound);
        for(int j=0;j<vars;j++){
            base-=a[j]*low[j];row.a[j]=a[j]*(high[j]-low[j]);
            least+=std::min(0.,row.a[j]);span+=std::abs(row.a[j]);gross+=std::abs(a[j]);
        }
        base-=1.e-10*gross;
        if(least>=base+1.e-10)return;
        double norm=std::max(.025,span);row.b=base/norm-1.e-10;
        for(double& v:row.a)v/=norm;
        rows.push_back(row);
    }
    void trace(const Dual& T,const Coord& affine,double threshold){
        double value=0.,remainder=0.,gross=1.+std::abs(threshold);
        Coord slope=affine;
        for(int s=0;s<2;s++)for(int i=0;i<5;i++){
            const auto& n=f.n[s][i];const auto& r=f.dr[s][i];const auto& rem=f.nl[s][i];
            Vec y{};double quadratic=0.,second=0.,first=0.,nl=0.;
            for(int j=0;j<5;j++){
                for(int k=0;k<5;k++){
                    y[j]+=T[s][j][k]*n[k];
                    second+=std::abs(T[s][j][k])*r[j]*r[k];
                    gross+=std::abs(T[s][j][k]);
                }
                quadratic+=y[j]*n[j]; first+=std::abs(y[j])*r[j]; nl+=std::abs(y[j])*rem[j];
            }
            const double p=f.pc[s][i],u=f.ph[s][i];
            double dp=std::max(u-p,p-f.pl[s][i]);
            value+=p*quadratic;
            slope[i]+=(s?-p:p)*quadratic;
            remainder+=.5*u*logr[i]*logr[i]*std::max(0.,quadratic)
                +2*dp*first+u*(second+2*nl);
            for(int k=0;k<f.domain.shear;k++){
                auto [h,j]=f.domain.axes[k];
                if(!s){if(h==i)slope[5+k]+=2*p*y[j];}
                else if(f.inv[j][i]!=0.){
                    double sum=0.;for(int l=0;l<5;l++)sum+=y[l]*f.inv[l][h];
                    slope[5+k]-=2*p*f.inv[j][i]*sum;
                }
            }
        }
        double b=threshold-value-remainder-1.e-9*gross;
        for(int i=0;i<vars;i++)b+=(slope[i]-affine[i])*center[i];
        add(slope,b);
    }
    void trace(const HullRow& row){
        Coord aff{};bool physical=false;
        for(int j=0;j<30;j++)if(row.T.a[j]!=0.)physical=true;
        for(int j=0;j<15;j++)aff[j]=row.T.a[30+j];
        if(physical)trace(row.T.matrices(true),aff,row.threshold);
        else add(aff,row.threshold);
    }

    struct Tableau {
        static constexpr int N=vars+1, M=300;
        std::array<std::array<double,N+1>,M+2> a;
        int basic[M+1],nonbasic[N],m;
        Tableau(const std::vector<Row>& rows,double& shift){
            int nr=rows.size();m=nr+vars;assert(m+2<M);
            shift=1.;for(const auto& r:rows)shift=std::max(shift,r.b+1.);
            for(int i=0;i<m;i++){
                a[i].fill(0.);basic[i]=N+i;
                if(i<nr){
                    for(int j=0;j<vars;j++)a[i][j]=-rows[i].a[j];
                    a[i][vars]=1.;a[i][N]=shift-rows[i].b;
                }else{a[i][i-nr]=1.;a[i][N]=1.;}
            }
            for(int j=0;j<N;j++)nonbasic[j]=j;
        }
        void objective(int id,int sign){
            a[m].fill(0.);
            for(int j=0;j<N;j++)if(nonbasic[j]==id)a[m][j]=-sign;
            for(int i=0;i<m;i++)if(basic[i]==id)
                for(int j=0;j<=N;j++)a[m][j]+=sign*a[i][j];
        }
        bool optimize(){
            for(int step=0;step<140;step++){
                int col=-1,row=-1;double best=-1.e-9,ratio=1.e90;
                for(int j=0;j<N;j++)if(a[m][j]<best){best=a[m][j];col=j;}
                if(col<0)return true;
                for(int i=0;i<m;i++)if(a[i][col]>1.e-9){
                    double r=a[i][N]/a[i][col];
                    if(r<ratio-1.e-10 || (std::abs(r-ratio)<=1.e-10 && (row<0||basic[i]<basic[row]))){ratio=r;row=i;}
                }
                if(row<0)return false;
                double inv=1./a[row][col];
                for(int i=0;i<=m;i++)if(i!=row){
                    double f=a[i][col]*inv;
                    if(std::abs(f)>1.e-22)for(int j=0;j<=N;j++)if(j!=col)a[i][j]-=f*a[row][j];
                    a[i][col]=-f;
                }
                for(int j=0;j<=N;j++)if(j!=col)a[row][j]*=inv;
                a[row][col]=inv;std::swap(basic[row],nonbasic[col]);
            }
            return false;
        }
        bool fix(double shift){
            for(int i=0;i<m;i++)if(basic[i]==vars){
                if(a[i][N]<shift-1.e-8)return false;
                a[m]=a[i];a[m][N]=std::max(0.,a[i][N]-shift);
                basic[m]=N+m;m++;return true;
            }
            return false;
        }
    };
    bool contract_row(const Row& r,Coord& l,Coord& h)const{
        double hi=0.,mass=1.+std::abs(r.b);
        for(int j=0;j<vars;j++){hi+=r.a[j]*(r.a[j]>0?h[j]:l[j]);mass+=std::abs(r.a[j]);}
        double slack=hi-r.b+1.e-9*mass;
        if(slack<0.)return false;
        for(int j=0;j<vars;j++){
            if(r.a[j]>1.e-9)l[j]=std::max(l[j],h[j]-slack/r.a[j]-1.e-9);
            if(r.a[j]<-1.e-9)h[j]=std::min(h[j],l[j]-slack/r.a[j]+1.e-9);
            if(l[j]>h[j])return false;
        }
        return true;
    }
    bool combine(const Tableau& tab,Coord& l,Coord& h)const{
        Row total;double peak=0.,gross=1.;
        for(int j=0;j<Tableau::N;j++){
            int r=tab.nonbasic[j]-Tableau::N;
            if(r>=0 && r<int(rows.size()))peak=std::max(peak,tab.a[tab.m][j]);
        }
        if(!(peak>0.&&std::isfinite(peak)))return true;
        for(int j=0;j<Tableau::N;j++){
            int r=tab.nonbasic[j]-Tableau::N;if(r<0||r>=int(rows.size()))continue;
            double w=std::floor(0x1p20*std::max(0.,tab.a[tab.m][j])/peak)*0x1p-20;
            total.b+=w*rows[r].b;gross+=w*std::abs(rows[r].b);
            for(int i=0;i<vars;i++){total.a[i]+=w*rows[r].a[i];gross+=w*std::abs(rows[r].a[i]);}
        }
        total.b-=1.e-9*gross;
        return contract_row(total,l,h);
    }
    bool narrow(Box& b,int mode)const{
        MARKED_TIME("affine_lp");
        Coord l{},h;h.fill(1.);
        for(int pass=0;pass<2;pass++)for(auto& r:rows)if(!contract_row(r,l,h))return false;
        if(mode>1 && !rows.empty()){
            double shift;Tableau t(rows,shift);
            t.objective(vars,1);
            if(t.optimize()){
                if(!combine(t,l,h))return false;
                if(t.fix(shift)){
                    for(int j=0;j<vars;j++)for(int sign:{1,-1}){
                        if((sign==1?h[j]:1.-l[j])<.25)continue;
                        t.objective(j,sign);
                        if(t.optimize()&&!combine(t,l,h))return false;
                    }
                }
            }
        }
        for(int j=0;j<vars;j++){
            double a=low[j]+(high[j]-low[j])*l[j]-1.e-10;
            double z=low[j]+(high[j]-low[j])*h[j]+1.e-10;
            if(j<5){a=exp_value(a)-1.e-10;z=exp_value(z)+1.e-10;}
            b.l[j]=std::max(b.l[j],a);b.h[j]=std::min(b.h[j],z);
            if(b.l[j]>b.h[j])return false;
        }
        return true;
    }
    static double exp_value(double x){
        constexpr double ln2=.69314718055994530942;
        int e=int(std::round(x/ln2));assert(std::abs(e)<16);
        return std::ldexp(MarkedAffine::exp_approx(x-e*ln2),e);
    }
};
