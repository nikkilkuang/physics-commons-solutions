// Stochastic size estimate for the common Gram and inverse Gram box comparison.
// This pilot uses ordinary binary64. A sampled level has no coverage implication.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <memory>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using Vec=std::array<double,5>;
using Mat=std::array<Vec,5>;
using Dual=std::array<Mat,2>;
using Coord=std::array<double,15>;
struct Support {std::array<double,2> intercept;std::array<Dual,2> tensor;};
#include "pivot_packet.hpp"

using Ten=std::array<double,10>;
struct Range {Ten low{},high{};};
struct Center {Dual tensor{};double limit;};
constexpr double sys=39./32, cap=11313./8000, area=151./128;
constexpr double safe=1.e-7;

Mat multiply(const Mat& a,const Mat& b){
    Mat z{};
    for(int i=0;i<5;i++)for(int k=0;k<5;k++)for(int j=0;j<5;j++)z[i][j]+=a[i][k]*b[k][j];
    return z;
}
double inner(const Mat& a,const Mat& b){
    double z=0;
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)z+=a[i][j]*b[i][j];
    return z;
}

struct Domain {
    std::array<int,10> sign{};
    std::array<std::array<int,2>,10> edges{};
    std::vector<std::array<int,11>> facets;
    std::vector<Center> centers;
    std::vector<Vec> probes;
    std::vector<std::array<int,6>> perms;
    explicit Domain(const std::string& filename){
        std::ifstream in(filename);
        for(auto& s:sign)in>>s;
        for(int i=0,k=0;i<5;i++)for(int j=i+1;j<5;j++)edges[k++]={i,j};
        int n;in>>n;facets.resize(n);
        for(auto& row:facets)for(auto& v:row)in>>v;
        in>>n;centers.resize(n);
        for(auto& c:centers){
            in>>c.limit;
            for(auto& a:c.tensor)for(int i=0;i<5;i++)for(int j=0;j<=i;j++){
                in>>a[i][j];a[j][i]=a[i][j];
            }
        }
        assert(in);
        for(int code=1;code<243;code++){
            int id=code;Vec v{};int first=0;
            for(auto& t:v){int x=id%3;id/=3;t=x==2?-1:x;if(!first && t)first=int(t);}
            if(first>0)probes.push_back(v);
        }
        std::array<int,5> p{0,1,2,3,4};
        do{
            int neg=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)neg+=p[j]<p[i];
            perms.push_back({p[0],p[1],p[2],p[3],p[4],neg%2?-1:1});
        }while(std::next_permutation(p.begin(),p.end()));
    }
    bool contract(Range& box)const{
        for(int it=0;it<4;it++){
            bool changed=false;
            for(auto& row:facets){
                double hi=row[0];
                for(int j=0;j<10;j++)hi+=row[j+1]*(row[j+1]>=0?box.high[j]:box.low[j]);
                if(hi< -safe)return false;
                for(int j=0;j<10;j++){
                    int a=row[j+1];if(!a)continue;
                    if(a>0){
                        double l=box.high[j]-(hi+safe)/a;
                        if(l>box.low[j]+1.e-12){box.low[j]=l;changed=true;}
                    }else{
                        double h=box.low[j]-(hi+safe)/a;
                        if(h<box.high[j]-1.e-12){box.high[j]=h;changed=true;}
                    }
                }
            }
            if(!changed)break;
        }
        return true;
    }
};

struct Frame {
    const Domain& domain;
    Mat a{},radius{},inv{},chol{},absinv{},cost{},globalcost{};
    Dual metric{};Coord point{};
    double det=1,qlo=sys,qhi=cap,q=1,local=0;
    bool has_inverse=false,possible=true;
    Frame(const Domain& d,const Range& box):domain(d){
        Mat sm{},lg{};
        for(int i=0;i<5;i++)a[i][i]=sm[i][i]=lg[i][i]=1;
        for(int k=0;k<10;k++){
            auto [i,j]=d.edges[k];
            sm[i][j]=sm[j][i]=box.low[k]/2;lg[i][j]=lg[j][i]=box.high[k]/2;
            a[i][j]=a[j][i]=d.sign[k]*(lg[i][j]+sm[i][j])/2;
            radius[i][j]=radius[j][i]=(lg[i][j]-sm[i][j])/2;
            qlo=std::max(qlo,area/std::sqrt(1-sm[i][j]*sm[i][j])-safe);
        }
        double dl=0,dh=0;
        for(auto p:d.perms){
            double low=1,high=1;int sg=p[5];
            for(int i=0;i<5;i++){
                int j=p[i];low*=sm[i][j];high*=lg[i][j];
                if(a[i][j]<0)sg=-sg;
            }
            if(sg>0){dl+=low;dh+=high;}else{dl-=high;dh-=low;}
        }
        if(dl>0)qhi=std::min(qhi,std::pow(dl,-.2)+safe);
        if(dh<=0){possible=false;return;}
        qlo=std::max(qlo,std::pow(dh,-.2)-safe);
        if(qlo>qhi){possible=false;return;}
        for(int i=0;i<5;i++)for(int j=0;j<=i;j++){
            double x=a[i][j];
            for(int k=0;k<j;k++)x-=chol[i][k]*chol[j][k];
            if(i==j){
                if(x<1.e-7)return;
                det*=x;chol[i][i]=std::sqrt(x);
            }else chol[i][j]=x/chol[j][j];
        }
        has_inverse=true;
        Mat li{};
        for(int j=0;j<5;j++)for(int i=j;i<5;i++){
            double x=(i==j);for(int k=j;k<i;k++)x-=chol[i][k]*li[k][j];
            li[i][j]=x/chol[i][i];
        }
        q=std::pow(det,-.2);
        for(int i=0;i<5;i++)for(int j=0;j<5;j++){
            for(int k=std::max(i,j);k<5;k++)inv[i][j]+=li[k][i]*li[k][j];
            absinv[i][j]=std::abs(inv[i][j]);
            metric[0][i][j]=q*a[i][j];metric[1][i][j]=inv[i][j]/q;
        }
        for(int i=0;i<5;i++)point[i]=q*chol[i][i]*chol[i][i];
        for(int k=0;k<10;k++){auto [i,j]=d.edges[k];point[5+k]=chol[j][i]/chol[i][i];}
        Mat prod=multiply(absinv,radius);
        double eta=0;for(auto& v:prod)eta=std::max(eta,std::accumulate(v.begin(),v.end(),0.));
        // Similarity with the symmetric conjugate permits the infinity norm on the product.
        double lgspan=inner(absinv,radius);
        qlo=std::max(qlo,q*std::exp(-lgspan/5)-safe);
        if(eta<.995){
            local=1/(1-eta);
            cost=multiply(radius,multiply(absinv,radius));
            double v=0;for(int i=0;i<5;i++)for(int j=0;j<5;j++)v+=prod[i][j]*prod[j][i];
            qhi=std::min(qhi,q*std::exp((lgspan+v*local/2)/5)+safe);
        }
        // det(G)>=cap^-5 and tr(G)=5 imply lambda_min(G)>=det(G)/(5/4)^4.
        globalcost=multiply(radius,radius);
        possible=qlo<=qhi;
    }
    double upper(const Dual& t)const{
        Mat w=multiply(inv,multiply(t[1],inv));
        double ax=inner(t[0],a),by=inner(t[1],inv),r1=0,r2=0;
        for(int i=0;i<5;i++)for(int j=0;j<5;j++){
            r1+=std::abs(w[i][j])*cost[i][j];
            r2+=std::abs(w[i][j])*globalcost[i][j];
        }
        double rear=r2*13.89;
        if(local)rear=std::min(rear,r1*local);
        double hi=-1.e100;
        for(double scale:{qlo,qhi}){
            double z=scale*ax+(by+rear)/scale;
            for(int k=0;k<10;k++){
                auto [i,j]=domain.edges[k];
                z+=2*radius[i][j]*std::abs(scale*t[0][i][j]-w[i][j]/scale);
            }
            hi=std::max(hi,z);
        }
        return hi+safe;
    }
    double middle(const Dual& t)const{return inner(t[0],metric[0])+inner(t[1],metric[1]);}
};

#ifdef WELL_HULL
#include "well_gram_hull.hpp"
#endif
struct Node {
    Range box; unsigned need=15;
    std::shared_ptr<std::array<Support,2>> last;
};
struct Engine {
    const Domain& d;Packets& forward;Packets& reverse;
    std::array<uint64_t,7> terminal{};
    bool visit(Node& n,int level){
        if(!d.contract(n.box)){terminal[0]++;return false;}
        Frame f(d,n.box);
        if(!f.possible){terminal[1]++;return false;}
        if(!f.has_inverse)return true;
#ifdef WELL_HULL
        if(!dual_frame_possible(f)){terminal[6]++;return false;}
        CornerHull hull;bool attempted=false;
#endif
        auto below=[&](const Dual& t,double limit){
            if(f.upper(t)<limit)return true;
#ifdef WELL_HULL
            if(level>=12){
                if(!attempted){hull.construct(f);attempted=true;}
                return hull.below(t,limit);
            }
#endif
            return false;
        };
        for(const auto& v:d.probes){
            double y=0;
            for(int i=0;i<5;i++)for(int j=0;j<5;j++)y+=v[i]*f.metric[1][i][j]*v[j];
            if(y>sys+.12)continue;
            Dual t{};for(int i=0;i<5;i++)for(int j=0;j<5;j++)t[1][i][j]=v[i]*v[j];
            if(below(t,sys)){terminal[2]++;return false;}
        }
        double best=1.e100;int closest=-1;
        for(int i=0;i<int(d.centers.size());i++){
            auto& c=d.centers[i];double x=f.middle(c.tensor)-c.limit;
            if(x<best){best=x;closest=i;}
        }
        if(best<.03 && below(d.centers[closest].tensor,d.centers[closest].limit)){terminal[3]++;return false;}
        auto test=[&](const std::array<Support,2>& supports){
            for(int s=0;s<2;s++)for(int k=0;k<2;k++){
                if(!(n.need&(1u<<(2*s+k))))continue;
                const auto& row=supports[s];double bound=row.intercept[k];
                if(f.middle(row.tensor[k])<bound+.03 && below(row.tensor[k],bound))n.need^=1u<<(2*s+k);
            }
        };
        if(n.last)test(*n.last);
        if(!n.need){terminal[4]++;return false;}
        if(level>=5 && level%3==2){
            auto supp=std::make_shared<std::array<Support,2>>();
            if(n.need&3)(*supp)[0]=forward.tangent(f.point,f.metric);
            if(n.need&12)(*supp)[1]=reverse.tangent(f.point,f.metric);
            n.last=supp;test(*supp);
        }
        if(!n.need){terminal[5]++;return false;}
        return true;
    }
};
int main(int argc,char** argv){
    assert(argc==7);
    std::string folder=argv[1],base=folder.substr(0,folder.find_last_of('/'));
    Domain d(folder+"/shape.txt");
    Packets forward(folder+"/packets.txt",base+"/tangent_table.txt",15);
    Packets reverse(folder+"/packets.txt",base+"/reverse_table.txt",15);
    int budget=std::stoi(argv[2]),levels=std::stoi(argv[3]);std::mt19937_64 rng(std::stoull(argv[4]));
    Engine engine{d,forward,reverse};
    Node root;root.box.high.fill(1);
    std::vector<Node> pop{root},children;
    std::ofstream out(argv[5]),points(argv[6]);out<<std::setprecision(14);points<<std::setprecision(17);
    long double estimate=1.;
    for(int l=0;l<=levels && !pop.empty();l++){
        if(int(pop.size())>budget){std::shuffle(pop.begin(),pop.end(),rng);pop.resize(budget);}
        children.clear();int remain=0,ns=0;engine.terminal.fill(0);
        for(auto& n:pop){
            if(!engine.visit(n,l))continue;
            remain++;int ix=0;double best=-1.;
            for(int j=0;j<10;j++)if(n.box.high[j]-n.box.low[j]>best){best=n.box.high[j]-n.box.low[j];ix=j;}
            if(l%8==0 && ns++<20){points<<l<<" "<<n.need;for(int j=0;j<10;j++)points<<" "<<(n.box.low[j]+n.box.high[j])/2;points<<"\n";}
            assert(best>1.e-12);double m=(n.box.low[ix]+n.box.high[ix])*.5;
            children.push_back(n);children.back().box.high[ix]=m;
            children.push_back(n);children.back().box.low[ix]=m;
        }
        out<<l<<" "<<pop.size()<<" "<<remain<<" "<<estimate;
        for(auto t:engine.terminal)out<<" "<<t;
        out<<std::endl;
        estimate*=2.L*remain/pop.size();pop.swap(children);
    }
}
