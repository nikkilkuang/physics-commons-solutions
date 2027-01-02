// Keep the small primal simplex basis while new shear vertices and energy supports arrive.
// Its output is used solely to propose a guarded nonnegative combination of the supplied rows.
struct IncrementalGame {
    static constexpr int M=HullGame::max_rows,N=HullGame::max_atoms,slack=N+2;
    std::array<std::array<double,N>,M> a;
    std::array<double,M> rhs{},center_value{};
    std::array<double,N> cost{};
    std::array<int,M> basic{};
    std::array<int,N> nonbasic{};
    int m=1,n=1,atoms=1;
    bool initialized=false;
    double shift=512.;
    IncrementalGame(){
        a[0][0]=0.;rhs[0]=1.;basic[0]=slack;nonbasic[0]=0;cost[0]=-1.;
    }
    void pivot(int i,int j){
        double inv=1./a[i][j];
        rhs[i]*=inv;
        for(int k=0;k<n;k++)if(k!=j)a[i][k]*=inv;
        for(int h=0;h<m;h++)if(h!=i){
            double f=a[h][j];
            if(std::abs(f)>1.e-21){
                rhs[h]-=f*rhs[i];
                for(int k=0;k<n;k++)if(k!=j)a[h][k]-=f*a[i][k];
            }
            a[h][j]=-f*inv;
        }
        double old=cost[j];
        for(int k=0;k<n;k++)if(k!=j)cost[k]-=old*a[i][k];
        cost[j]=-old*inv;a[i][j]=inv;
        std::swap(nonbasic[j],basic[i]);
    }
    bool primal(){
        for(int it=0;it<160;it++){
            int s=-1,r=-1;double best=-1.e-8,z=1.e100;
            for(int j=0;j<n;j++)if(cost[j]<best){best=cost[j];s=j;}
            if(s<0)return true;
            for(int i=0;i<m;i++)if(a[i][s]>1.e-9){
                double h=rhs[i]/a[i][s];
                if(h<z-1.e-9 || (std::abs(h-z)<=1.e-9&&(r<0||basic[i]<basic[r]))){r=i;z=h;}
            }
            if(r<0)return false;
            pivot(r,s);
        }
        return false;
    }
    bool dual(){
        for(int it=0;it<100;it++){
            int s=-1,r=-1;double bad=-1.e-8,z=1.e100;
            for(int i=0;i<m;i++)if(rhs[i]<bad){bad=rhs[i];r=i;}
            if(r<0)return true;
            for(int j=0;j<n;j++)if(a[r][j]<-1.e-9){
                double h=std::max(0.,cost[j])/(-a[r][j]);
                if(h<z-1.e-9||(std::abs(h-z)<=1.e-9&&(s<0||nonbasic[j]<nonbasic[s]))){s=j;z=h;}
            }
            if(s<0)return false;
            pivot(r,s);
        }
        return false;
    }
    void add_row(const HullRow& row,const std::vector<HullAtoms::Atom>& points){
        assert(m<M-1);
        center_value[m]=row.T.dot(points[0].x);
        std::array<double,N> coeff{};coeff[0]=1.;
        for(int i=1;i<atoms;i++)coeff[i]=(center_value[m]-row.T.dot(points[i].x))/row.norm;
        double r=shift+(center_value[m]-row.threshold)/row.norm;
        for(int j=0;j<n;j++)a[m][j]=nonbasic[j]<slack?coeff[nonbasic[j]]:0.;
        for(int i=0;i<m;i++)if(basic[i]<slack){
            double v=coeff[basic[i]];r-=v*rhs[i];
            for(int j=0;j<n;j++)a[m][j]-=v*a[i][j];
        }
        basic[m]=slack+m;rhs[m]=r;m++;
    }
    void add_vertex(const std::vector<HullRow>& rows,const HullVector& point){
        assert(n<N-1);
        std::array<double,M> col;col[0]=1.;
        for(int i=1;i<m;i++)col[i]=(center_value[i]-rows[i-1].T.dot(point))/rows[i-1].norm;
        for(int i=0;i<m;i++)a[i][n]=basic[i]>=slack?col[basic[i]-slack]:0.;
        cost[n]=0.;
        for(int j=0;j<n;j++)if(nonbasic[j]>=slack){
            const double v=col[nonbasic[j]-slack];cost[n]+=v*cost[j];
            for(int i=0;i<m;i++)a[i][n]+=v*a[i][j];
        }
        nonbasic[n]=atoms;n++;atoms++;
    }
    bool solve(const std::vector<HullRow>& rows,const std::vector<HullAtoms::Atom>& points,HullGame::Solution& out){
        MARKED_TIME("incremental_lp");
        assert(m-1<=int(rows.size())&&atoms<=int(points.size()));
        if(m<=int(rows.size())){
            for(int j=m-1;j<int(rows.size());j++)add_row(rows[j],points);
            if(initialized&&!dual())return false;
        }
        while(atoms<int(points.size()))add_vertex(rows,points[atoms].x);
        if(!primal())return false;
        initialized=true;double sum=0.;
        for(int i=0;i<m;i++)if(basic[i]>0&&basic[i]<slack){
            int v=basic[i];out.lambda[v]=std::max(0.,rhs[i]);sum+=out.lambda[v];
        }
        for(int j=0;j<n;j++)if(nonbasic[j]>slack){
            int i=nonbasic[j]-slack-1;out.weights[i]=std::max(0.,cost[j])/rows[i].norm;
        }
        out.lambda[0]=std::max(0.,1.-sum);sum+=out.lambda[0];
        if(!std::isfinite(sum)||sum<=0.)return false;
        for(int i=0;i<atoms;i++){
            out.lambda[i]/=sum;
            for(int j=0;j<45;j++)out.mixture.a[j]+=out.lambda[i]*points[i].x.a[j];
        }
        return true;
    }
};
