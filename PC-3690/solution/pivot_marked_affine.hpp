// Necessary affine strips during the marked rank-five comparison.
struct MarkedCut {Coord a{};double b=0.;};
struct MarkedGap {Coord a{};double left=0.,right=0.,score=0.;};
struct MarkedAffine {
    using Triple=std::array<int,3>;
    struct Linear {double mid=0.,error=0.;std::array<double,10> c{};};
    const Frame& f;
    double area,q;
    int slot[5][5]{};
    Coord mid{},rad{};
    std::vector<std::pair<double,HullRow>> pending;
    std::vector<MarkedGap>* gaps=nullptr;
    static constexpr double eps=1.e-8;
    MarkedAffine(const Frame& f,double area,double q):f(f),area(area),q(q){
        for(int i=0;i<10;i++)slot[f.domain.axes[i][0]][f.domain.axes[i][1]]=i;
        for(int j=0;j<15;j++){
            double l=f.box.l[j],h=f.box.h[j];
            if(j<5){l=marked_log(l);h=marked_log(h);}
            mid[j]=(l+h)/2;rad[j]=(h-l)/2+1.e-13;
        }
    }
    static double log_value(double x){
        int e=0;
        while(x<.75){x*=2.;e--;}
        while(x>1.5){x*=.5;e++;}
        assert(std::abs(e)<16);
        return marked_log(x)+e*.69314718055994530942;
    }
    Linear constant(double a)const{Linear z;z.mid=a;return z;}
    Linear sum(Linear a,const Linear& b,double scalar=1.)const{
        a.mid+=scalar*b.mid;a.error+=std::abs(scalar)*b.error+1.e-12;
        for(int j=0;j<10;j++)a.c[j]+=scalar*b.c[j];
        return a;
    }
    double spread(const Linear& x)const{
        double z=x.error+1.e-12;
        for(int j=0;j<10;j++)z+=std::abs(x.c[j])*rad[5+j];
        return z+1.e-12;
    }
    Linear times(int shear,const Linear& x)const{
        Linear z;double m=mid[5+shear];
        z.mid=m*x.mid;z.error=std::abs(m)*x.error+rad[5+shear]*spread(x)+1.e-11;
        for(int j=0;j<10;j++)z.c[j]=m*x.c[j];
        z.c[shear]+=x.mid;return z;
    }
    double squares(const Linear& x)const{
        double v=std::abs(x.mid)+spread(x)+1.e-12;return v*v+1.e-11;
    }
    void constraint(const Coord& a,double threshold){
        HullVector t;double at=-threshold,variation=0.,gross=1.+std::abs(threshold);
        for(int i=0;i<15;i++){
            t.a[30+i]=a[i];at+=a[i]*mid[i];variation+=std::abs(a[i])*rad[i];
            gross+=std::abs(a[i]);
        }
        double bound=threshold-eps*gross;
        if(at-variation>1.e-8)return;
        double norm=std::max(.025,variation);
        double quality=(at-variation)/norm;
        pending.push_back({quality,{t,bound,norm,3}});
    }
    void corridor(const Linear& x,double low,double high){
        if(low<eps&&high>.5-eps)return;
        low=std::max(0.,low-eps);high=std::min(.5+eps,high+eps);
        double e=spread(x),l=x.mid-e,h=x.mid+e,left=1.e10,right=-1.e10;
        std::vector<std::pair<double,double>> arcs;
        if(low<=high)for(int k=int(std::floor(l))-1;k<=int(std::ceil(h))+1;k++){
            for(int sign:{1,-1}){
                double lower=std::max(l,k+(sign<0?-high:low)-eps);
                double upper=std::min(h,k+(sign<0?-low:high)+eps);
                if(lower<=upper){
                    left=std::min(left,lower);right=std::max(right,upper);
                    if(gaps)arcs.emplace_back(lower,upper);
                }
            }
        }
        if(left>right){constraint({},1.);return;}
        if(gaps && arcs.size()>1){
            std::sort(arcs.begin(),arcs.end());double last=arcs.front().second;
            Coord a{};double offset=x.mid;
            for(int j=0;j<10;j++){a[5+j]=x.c[j];offset-=x.c[j]*mid[5+j];}
            for(size_t j=1;j<arcs.size();j++){
                double L=last+x.error-offset+1.e-7,R=arcs[j].first-x.error-offset-1.e-7;
                double span=std::max(.03,h-l);
                if(R-L>.025*span)gaps->push_back({a,L,R,(R-L)/span});
                last=std::max(last,arcs[j].second);
            }
        }
        for(int sign:{1,-1}){
            if(sign==1?left<=l+eps:right>=h-eps)continue;
            Coord coeff{};double off=sign*x.mid;
            for(int j=0;j<10;j++){
                coeff[5+j]=sign*x.c[j];off-=coeff[5+j]*mid[5+j];
            }
            constraint(coeff,(sign==1?left:-right)-x.error-off);
        }
    }
    void projected(bool dual,int i,const std::array<int,5>& v){
        int first=dual?0:i+1,past=dual?i:5;
        Linear z[5]{},phase;
        double total=0.;
        for(int j=first;j<past;j++){
            z[j]=constant(v[j]);
            if(dual){
                for(int h=0;h<j;h++)z[j]=sum(z[j],times(slot[h][j],z[h]),-1.);
                total+=squares(z[j])/f.box.l[j];
                phase=sum(phase,times(slot[j][i],z[j]));
            }else{
                for(int h=j+1;h<5;h++)if(v[h])z[j]=sum(z[j],times(slot[j][h],constant(v[h])));
                total+=squares(z[j])*f.box.h[j];
                if(v[j])phase=sum(phase,times(slot[i][j],constant(v[j])));
            }
        }
        double goal;
        if(!dual)goal=i==0?q:f.box.l[i];
        else if(i==4)goal=q;
        else if(i==3)goal=std::max(1./(f.box.h[2]*f.box.h[3]),area*area*f.box.l[4]);
        else goal=1./f.box.h[i];
        const double own=dual?1./f.box.l[i]:f.box.h[i];
        double d=(goal-total)/own-eps;
        if(d>0.)corridor(phase,std::sqrt(d)-eps,.5);
    }
    void plane_phases(){
        Triple vectors[13];int n=0;
        for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)for(int c=-1;c<=1;c++)
            if((a?a:(b?b:c))==1)vectors[n++]={a,b,c};
        const int u[4][2]={{1,0},{0,1},{1,1},{1,-1}};
        double d[4][13]{},h[4][13]{};Linear phase[4][13];
        for(int k=0;k<13;k++){
            auto v=vectors[k];double m=0.;Linear y[2]{};
            for(int a=0;a<3;a++){
                Linear z=constant(v[a]);
                for(int j=a+1;j<3;j++)if(v[j])z=sum(z,times(slot[2+a][2+j],constant(v[j])));
                m+=f.box.h[2+a]*squares(z);
                for(int j=0;j<2;j++)if(v[a])y[j]=sum(y[j],times(slot[j][2+a],constant(v[a])));
            }
            Linear second=sum(times(slot[0][1],y[1]),y[0],-1.);
            for(int j=0;j<4;j++){
                Linear bin=sum(constant(u[j][0]),times(slot[0][1],constant(u[j][1])));
                double ratio=squares(bin)/f.box.l[1]+u[j][1]*u[j][1]/f.box.l[0];
                d[j][k]=std::max(0.,std::sqrt(std::max(0.,1.-ratio*m-eps))-eps);
                phase[j][k]=sum(sum(constant(0),y[1],u[j][0]),second,u[j][1]);
            }
            h[0][k]=1.-d[1][k]-std::max(d[2][k],d[3][k])+eps;
            h[1][k]=1.-d[0][k]-std::max(d[2][k],d[3][k])+eps;
            h[2][k]=h[3][k]=1.-d[0][k]-d[1][k]+eps;
        }
        for(int a=0;a<13;a++)for(int b=a+1;b<13;b++)for(int c=b+1;c<13;c++){
            bool relation=false;
            for(int t:{1,-1})for(int w:{1,-1}){
                bool zero=true;for(int j=0;j<3;j++)zero&=vectors[a][j]+t*vectors[b][j]+w*vectors[c][j]==0;
                relation|=zero;
            }
            if(relation)for(int j=0;j<4;j++){
                h[j][a]=std::min(h[j][a],1.-d[j][b]-d[j][c]+eps);
                h[j][b]=std::min(h[j][b],1.-d[j][a]-d[j][c]+eps);
                h[j][c]=std::min(h[j][c],1.-d[j][a]-d[j][b]+eps);
            }
        }
        for(int j=0;j<4;j++)for(int k=0;k<13;k++)corridor(phase[j][k],d[j][k],h[j][k]);
    }
    struct VectorLimit {
        int parity;
        double lower,upper,negative;
        Coord coeff{};
    };
    VectorLimit vector_limit(const ShortVector& z,int side)const{
        VectorLimit out{};out.lower=z.low;
        for(int i=0;i<5;i++)out.parity|=(std::abs(z.z[i])%2)<<i;
        Linear y[5]{};
        for(int i=0;i<5;i++){
            y[i]=constant(z.z[i]);
            if(side){
                for(int j=0;j<i;j++)y[i]=sum(y[i],times(slot[j][i],y[j]),-1.);
            }else for(int j=i+1;j<5;j++)if(z.z[j])y[i]=sum(y[i],times(slot[i][j],constant(z.z[j])));
            double w=std::sqrt(f.box.l[i]*f.box.h[i]);if(side)w=1./w;
            double b=std::round(256*w*y[i].mid)/256.;
            double invhi=side?f.box.h[i]:1./f.box.l[i],sign=side?1.:-1.;
            out.negative+=b*b*(1./w+.5*invhi*rad[i]*rad[i])-2*b*y[i].mid+2*std::abs(b)*y[i].error;
            out.coeff[i]+=sign*b*b/w;
            for(int j=0;j<10;j++)out.coeff[5+j]-=2*b*y[i].c[j];
            out.upper+=(side?1./f.box.l[i]:f.box.h[i])*square(z.y[i]).h;
        }
        out.negative+=1.e-7*(1.+std::abs(out.negative));
        out.upper=std::ceil(1024*(out.upper+1.e-8))/1024.;
        return out;
    }
    static const std::vector<std::pair<uint32_t,int>>& spaces(){
        static const auto list=[](){
            std::vector<std::pair<uint32_t,int>> all{{1u,0}};std::set<uint32_t> seen{1u};
            for(size_t j=0;j<all.size();j++){
                auto [mask,rank]=all[j];if(rank>=4)continue;
                for(int k=1;k<32;k++)if(!(mask>>k&1u)){
                    uint32_t m=mask;
                    for(int i=0;i<32;i++)if((mask>>i)&1u)m|=1u<<(i^k);
                    if(seen.insert(m).second)all.push_back({m,rank+1});
                }
            }
            assert(all.size()==373);return all;
        }();
        return list;
    }
#ifdef PIVOT_RANK_AXES
#include "pivot_marked_rank_axes.hpp"
#endif
    void short_ranks(){
        ShortLists list(f.domain,f.box);
        const double caps[4]={higher(11313./8000.),53./32.,111./64.,higher(16./9.)};
        const int ranks[4]={1,2,4,5};
        for(int s=0;s<2;s++){
            ShortVector v;list.enumerate(s,0,v,0.,caps[3]);
            std::vector<VectorLimit> bounds;
            for(auto& z:list.vectors[s]){auto a=vector_limit(z,s);if(a.parity)bounds.push_back(a);}
            for(int k=0;k<4;k++){
                double cap=caps[k];
#ifdef PIVOT_RANK_AXES
                rank_axes(list.vectors[s],s,cap,ranks[k]);
#endif
                struct Count {unsigned parity;double value;Coord coeff{};};
                std::vector<Count> terms;
                for(auto& a:bounds)if(a.lower<=cap){
                    Count t{unsigned(a.parity),1.};
                    if(a.upper>cap+1./128.){
                        double val=(a.upper+a.negative)/(a.upper-cap);
                        if(val<1.){
                            t.value=val+1.e-7;
                            for(int i=0;i<15;i++)t.coeff[i]=a.coeff[i]/(a.upper-cap);
                        }
                    }
                    terms.push_back(t);
                }
                for(auto [mask,rank]:spaces())if(rank<ranks[k]){
                    double sum=0.;int contributors=0;
                    for(auto& t:terms)if(!(mask>>t.parity&1u)){sum+=t.value;contributors++;}
                    if(sum>ranks[k]-rank+.48)continue;
                    if(contributors<ranks[k]-rank){constraint({},1.);return;}
                    Coord c{};
                    for(auto& t:terms)if(!(mask>>t.parity&1u))
                        for(int i=0;i<15;i++)c[i]+=t.coeff[i];
                    double b=ranks[k]-rank-sum;
                    for(int i=0;i<15;i++)b+=c[i]*mid[i];
                    constraint(c,b);
                }
            }
        }
    }
    void prepare(bool rank_tests){
        for(const auto& cut:f.domain.cuts){
            Coord a{};for(int j=0;j<5;j++)if(cut.mask>>j&1)a[j]=1.;
            constraint(a,log_value(cut.lower));
        }
        for(int i=0;i<4;i++){
            int k=slot[i][i+1];double l=f.box.l[5+k],h=f.box.h[5+k];
            // The midpoint Taylor bound avoids dividing by a narrow logarithmic difference.
            double m=(l+h)*.5,der=-2*m/(1.-m*m);
            Coord a{};a[i+1]=1;a[i]=-1;a[5+k]=-der;
            // |(log(1-x^2))''| <= 40/9 < 4.45 on [-1/2,1/2].
            constraint(a,marked_log(1.-m*m)-der*m-.557*(h-l)*(h-l));
        }
        for(int depth=1,num=3;depth<5;depth++,num*=3)for(int code=0;code<num;code++){
            std::array<int,5> a{},b{};int n=code,sign=0;
            for(int j=0;j<depth;j++){int c=n%3-1;n/=3;a[5-depth+j]=b[j]=c;if(!sign)sign=c;}
            if(sign==1){projected(false,4-depth,a);projected(true,depth,b);}
        }
        plane_phases();
        if(rank_tests)short_ranks();
    }
    void add(std::vector<HullRow>& rows){
        size_t take=std::min(size_t(108),pending.size());
        std::partial_sort(pending.begin(),pending.begin()+take,pending.end(),[](const auto& a,const auto& b){return a.first<b.first;});
        for(size_t j=0;j<take;j++)rows.push_back(pending[j].second);
    }
    void extend(std::vector<HullRow>& rows){
        prepare(false);add(rows);
    }
    static double exp_approx(double x){
        assert(x>-.8 && x<.65);
        double s=1.,t=1.;
        for(int j=1;j<=22;j++){t*=x/j;s+=t;}
        return s;
    }
    bool narrow(Box& b)const{
        Coord lo=b.l,hi=b.h;
        for(int i=0;i<5;i++){lo[i]=marked_log(lo[i])-1.e-11;hi[i]=marked_log(hi[i])+1.e-11;}
        for(int pass=0;pass<2;pass++)for(auto& v:pending){
            const auto& row=v.second;double sum=0.,gross=1.+std::abs(row.threshold);
            for(int j=0;j<15;j++){
                double a=row.T.a[30+j];sum+=a*(a>0?hi[j]:lo[j]);gross+=std::abs(a);
            }
            double slack=sum-row.threshold+1.e-10*gross;
            if(slack<0.)return false;
            for(int j=0;j<15;j++){
                double a=row.T.a[30+j];
                if(a>1.e-8)lo[j]=std::max(lo[j],hi[j]-slack/a-1.e-10);
                if(a< -1.e-8)hi[j]=std::min(hi[j],lo[j]-slack/a+1.e-10);
                if(lo[j]>hi[j])return false;
            }
        }
        for(int j=0;j<15;j++){
            if(j<5){b.l[j]=std::max(b.l[j],exp_approx(lo[j])-1.e-10);b.h[j]=std::min(b.h[j],exp_approx(hi[j])+1.e-10);}
            else{b.l[j]=std::max(b.l[j],lo[j]);b.h[j]=std::min(b.h[j],hi[j]);}
            if(b.l[j]>b.h[j])return false;
        }
        return true;
    }
};
