// Comparison implied by exclusion of a global minimum inside a nonsplit reflection tube.
struct ReflectionPair {int u,v;};
struct PairChoice {double score;int u,v;double lambda;};
struct ReflectionBank {
    std::array<std::vector<Vec>,2> vec;
    std::vector<ReflectionPair> pairs;
    explicit ReflectionBank(const Domain& d){
        if(d.shear!=10)return;
        for(auto& x:d.probes)vec[x.kind].push_back(x.v);
        for(int i=0;i<(int)vec[0].size();i++)for(int j=0;j<(int)vec[1].size();j++){
            double t=0;for(int k=0;k<5;k++)t+=vec[0][i][k]*vec[1][j][k];
            if(std::abs(t)==2.)pairs.push_back({i,j});
        }
    }
    std::vector<PairChoice> sample(const Frame& f,int take)const{
        std::array<std::vector<double>,2> len;
        for(int s=0;s<2;s++){
            len[s].resize(vec[s].size());
            for(int i=0;i<(int)vec[s].size();i++){
                double v=0;const auto& x=vec[s][i];const auto& G=f.gram[s];
                for(int j=0;j<5;j++)if(x[j]){
                    double y=G[j][j]*x[j];
                    for(int k=0;k<j;k++)y+=2.*x[k]*G[j][k];
                    v+=x[j]*y;
                }
                len[s][i]=v;
            }
        }
        std::vector<PairChoice> selected;
        for(auto p:pairs){
            double x=len[0][p.u],y=len[1][p.v];
            if(x*y>4.95)continue;
            selected.push_back({x*y,p.u,p.v,std::round(std::sqrt(x/y)*1024.)/1024.});
        }
        int n=std::min(take,(int)selected.size());
        std::partial_sort(selected.begin(),selected.begin()+n,selected.end(),[](auto a,auto b){return a.score<b.score;});
        selected.resize(n);return selected;
    }
    double coefficients(const PairChoice& v,Dual& T)const{
        for(int s=0;s<2;s++){
            const auto& u=vec[s][s?v.v:v.u];
            for(int i=0;i<5;i++)for(int j=0;j<5;j++)T[s][i][j]=u[i]*u[j]*(s?v.lambda*v.lambda:1.);
        }
        // 4*(1+r^2/4+r^4/96) rounded down, with r=3/10.
        return lower(v.lambda*4.09033749999);
    }
};
