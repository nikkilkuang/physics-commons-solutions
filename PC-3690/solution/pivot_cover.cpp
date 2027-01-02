// Comparison on a reduced rank-five physical pivot box. Numerical proposal traversal.
// Build with -O3 -std=c++17 -ffp-contract=off. PIVOT_CERTIFY checks every trace at all vertices.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <sstream>
#include <vector>

using Vec=std::array<double,5>;
using Mat=std::array<Vec,5>;
using Coord=std::array<double,15>;
using Dual=std::array<Mat,2>;
constexpr double small=1e-10;
constexpr double units=0x1p-44;
double marked_log(double x){
    assert(x>.49 && x<1.61);
    const double t=(x-1.)/(x+1.),a=t*t;
    double term=t,sum=t;
    for(int j=3;j<=41;j+=2){term*=a;sum+=term/j;}
    return 2.*sum;
}
double higher(double x){return std::nextafter(x,std::numeric_limits<double>::infinity());}
double lower(double x){return std::nextafter(x,-std::numeric_limits<double>::infinity());}
struct Cut {int mask; double lower;};
struct Probe {int kind; double floor; Vec v;};
struct Support {std::array<double,2> intercept;std::array<Dual,2> tensor;};
#include "pivot_packet.hpp"
#ifdef PIVOT_RATIONAL
#include "pivot_rational.hpp"
#endif
#ifdef PIVOT_MOVING
#include "pivot_recenter.hpp"
#endif
struct Box {Coord l{},h{};};
#ifdef PIVOT_AUX
#include "pivot_aux.hpp"
#endif
struct Domain {
    int shear;
    double center_limit=10.76;
#ifdef PIVOT_AUX
    AuxCenters aux;
#endif
    std::array<std::array<int,2>,10> axes{};
    std::vector<Cut> cuts;
    std::vector<Probe> kz,probes;
    std::vector<Dual> centers;
    std::vector<Support> supports;
    Box initial;
    explicit Domain(const std::string& file) {
        std::ifstream in(file);
        int nc,nk,np,ng,ns;
        std::string line;std::getline(in,line);std::istringstream head(line);
        head>>shear>>nc>>nk>>np>>ng>>ns;assert(head);
        double limit;if(head>>limit)center_limit=limit;
        assert(center_limit>10. && center_limit<=10.76000001);
        assert(in && shear<=10 && shear>0);
        for(int i=0;i<5+shear;i++)in>>initial.l[i];
        for(int i=0;i<5+shear;i++)in>>initial.h[i];
        for(int k=0;k<shear;k++)in>>axes[k][0]>>axes[k][1];
        cuts.resize(nc);for(auto& c:cuts)in>>c.mask>>c.lower;
        kz.resize(nk);for(auto& v:kz){in>>v.kind;for(auto& x:v.v)in>>x;}
        probes.resize(np);for(auto& v:probes){in>>v.kind>>v.floor;for(auto& x:v.v)in>>x;}
        auto read=[&in](Dual& T){for(auto& p:T)for(auto& row:p)for(auto& x:row)in>>x;};
        centers.resize(ng);for(auto& T:centers)read(T);
        supports.resize(ns);for(auto& s:supports){
            in>>s.intercept[0]>>s.intercept[1];
            for(auto& T:s.tensor)read(T);
        }
#ifdef PIVOT_AUX
        if(shear==10){
            std::string base=file.substr(0,file.find_last_of('/'));
            aux.load(base.substr(0,base.find_last_of('/'))+"/aux_centers.bin");
        }
#endif
        for(int i=0;i<5;i++)assert(initial.l[i]>=0x1p-12 && initial.h[i]<=0x1p12);
        for(int i=0;i<shear;i++)assert(initial.l[5+i]>=-.5 && initial.h[5+i]<=.5);
        assert(in);
    }
};

double product(const Coord& t) {double a=1;for(int i=0;i<5;i++)a*=t[i];return a;}

bool product_cut(Box& b,int mask,double v,bool lower) {
    double u=1.;
    for(int i=0;i<5;i++)if(mask>>i&1)
        u=lower ? higher(u*b.h[i]) : ::lower(u*b.l[i]);
    if(lower?u<v:u>v)return false;
    for(int i=0;i<5;i++)if(mask>>i&1){
        if(lower)b.l[i]=std::max(b.l[i],::lower(::lower(v*b.h[i])/u));
        else b.h[i]=std::min(b.h[i],higher(higher(v*b.l[i])/u));
        if(b.l[i]>b.h[i])return false;
    }
    return true;
}

bool contract(const Domain& d,Box& b) {
    for(int j=0;j<3;j++){
        if(!product_cut(b,31,1,true)||!product_cut(b,31,1,false))return false;
        for(const auto& c:d.cuts){
            if(!product_cut(b,c.mask,c.lower,true)||!product_cut(b,31^c.mask,higher(1./c.lower),false))return false;
        }
        for(int k=0;k<d.shear;k++){
            auto [i,a]=d.axes[k];
            if(a!=i+1)continue;
#if defined(PIVOT_LEAST) && !defined(PIVOT_MARKED_FLAG)
            if(i==1)continue;
#endif
            double rr=std::max(std::abs(b.l[5+k]),std::abs(b.h[5+k]));
            double ratio=lower(1.-higher(rr*rr));
            b.l[a]=std::max(b.l[a],lower(b.l[i]*ratio));
            b.h[i]=std::min(b.h[i],higher(b.h[a]/ratio));
            if(b.h[a]<b.l[a]||b.h[i]<b.l[i])return false;
            if(b.l[5+k]>=0&&b.h[a]<b.l[i]){
                double bound=lower(std::sqrt(std::max(0.,lower(1.-higher(b.h[a]/b.l[i])))));
                b.l[5+k]=std::max(b.l[5+k],bound);
                if(b.h[5+k]<b.l[5+k])return false;
            }
        }
    }
    return true;
}

#ifdef PIVOT_GEOM
#include "pivot_necessary.hpp"
#ifdef PIVOT_LEAST
#include "pivot_least.hpp"
#ifdef PIVOT_MARKED_FLAG
#include "pivot_marked_flag.hpp"
#endif
#ifdef PIVOT_WEDGE
#include "pivot_wedge.hpp"
#endif
#ifdef PIVOT_FRAMES
#include "pivot_frames.hpp"
#endif
#endif
#endif
#ifdef PIVOT_TRACE_OUTPUT
void record_trace(const Domain&, const Box&, const Dual&, double);
#endif
struct Frame {
    Coord mid{},rad{};
    Dual n{},dr{},nl{},gram{};
    Mat inv{};
    Vec ph[2]{},pl[2]{},pc[2]{};
    double corner[80][2][5]{};
    int vc=0;
    const Domain& domain;
    const Box& box;
    explicit Frame(const Domain& d,const Box& b):domain(d),box(b) {
        for(int j=0;j<d.shear+5;j++){mid[j]=(b.l[j]+b.h[j])*.5;rad[j]=higher(std::max(mid[j]-b.l[j],b.h[j]-mid[j]));}
        // Choose a point on the determinant surface inside the contracted pivot intervals.
        for(int i=4;i>=0;i--)
            mid[i]=std::clamp(mid[i]/product(mid),b.l[i],b.h[i]);
        for(int i=0;i<5;i++){
            pc[0][i]=mid[i];pc[1][i]=1./mid[i];pl[0][i]=b.l[i];pl[1][i]=1./b.h[i];
            ph[0][i]=b.h[i];ph[1][i]=1./b.l[i];
            n[0][i][i]=inv[i][i]=1.;
        }
        for(int k=0;k<d.shear;k++){
            auto [i,j]=d.axes[k];n[0][i][j]=mid[5+k];dr[0][i][j]=rad[5+k];
        }
        Mat w{},rem{};
        for(int dist=1;dist<5;dist++)for(int i=0;i+dist<5;i++){
            int j=i+dist;
            for(int k=i+1;k<=j;k++){
                double a=n[0][i][k],r=dr[0][i][k];
                inv[i][j]-=a*inv[k][j];
                w[i][j]+=std::abs(a)*w[k][j]+r*(std::abs(inv[k][j])+w[k][j]);
                rem[i][j]+=std::abs(a)*rem[k][j]+r*w[k][j];
            }
        }
        for(int i=0;i<5;i++)for(int j=0;j<5;j++){
            n[1][i][j]=inv[j][i];dr[1][i][j]=w[j][i];nl[1][i][j]=rem[j][i];
        }
        for(int s=0;s<2;s++)for(int a=0;a<5;a++)for(int i=0;i<5;i++)
            for(int j=0;j<=i;j++)
                gram[s][i][j]+=pc[s][a]*n[s][a][i]*n[s][a][j];
    }
    void vertices(const Box& b) {
        if(vc)return;
        for(int dep=0;dep<5;dep++)for(int mask=0;mask<16;mask++){
            double p=1.;int c=0;
            for(int i=0;i<5;i++)if(i!=dep){
                double t=(mask>>c++&1)?b.h[i]:b.l[i];
                corner[vc][0][i]=t;corner[vc][1][i]=1./t;p*=t;
            }
            double t=1./p;
            if(t*(1.+units)<b.l[dep] || t*(1.-units)>b.h[dep])continue;
            corner[vc][0][dep]=t;corner[vc][1][dep]=p;
            for(int i=0;i<5;i++)for(int side=0;side<2;side++)corner[vc][side][i]*=1.+units;
            vc++;
            if(vc==80)return;
        }
    }
    double midpoint(const Dual& T) const {
        double z=0;
        for(int s=0;s<2;s++)for(int i=0;i<5;i++){
            z+=T[s][i][i]*gram[s][i][i];
            for(int j=0;j<i;j++)z+=2*T[s][i][j]*gram[s][i][j];
        }
        return z;
    }
    bool direct(const Dual& T,double threshold,int* blocked_mask=nullptr,int* blocked_pivot=nullptr,const Coord* affine=nullptr) const {
        const int n=domain.shear;
        Vec sec[2];
        double guard[2]{};
        double pivot_shift[80]{},shift_guard=0.,highest_shift=0.;
        if(affine){
            assert(n==10);highest_shift=-1.e100;double mass=1.;
            for(double v:*affine)mass+=std::abs(v);
            shift_guard=0x1p-36*mass;
            for(int v=0;v<vc;v++){
                for(int i=0;i<5;i++)pivot_shift[v]+=(*affine)[i]*marked_log(corner[v][0][i]);
                highest_shift=std::max(highest_shift,pivot_shift[v]);
            }
        }
        for(int s=0;s<2;s++){
            double mass=1.;
            for(auto& row:T[s])for(double v:row)mass+=std::abs(v);
            guard[s]=0x1p-37*mass;
        }
        for(int mask=0;mask<(1<<n);mask++){
            Dual B{};
            double shear_shift=shift_guard;
            for(int i=0;i<5;i++)B[0][i][i]=B[1][i][i]=1.;
            for(int k=0;k<n;k++){
                auto [i,j]=domain.axes[k];
                B[0][i][j]=(mask>>k&1)?box.h[5+k]:box.l[5+k];
                if(affine)shear_shift+=(*affine)[5+k]*B[0][i][j];
            }
            for(int len=1;len<5;len++)for(int i=0;i+len<5;i++){
                int j=i+len;
                for(int h=i+1;h<=j;h++)B[1][j][i]-=B[0][i][h]*B[1][j][h];
            }
            double loose=0.;
            for(int s=0;s<2;s++)for(int i=0;i<5;i++){
                double z=0.;
                for(int j=0;j<5;j++)if(B[s][i][j]!=0.){
                    double y=T[s][j][j]*B[s][i][j];
                    for(int k=0;k<j;k++)y+=2.*T[s][j][k]*B[s][i][k];
                    z+=y*B[s][i][j];
                }
                sec[s][i]=std::max(0.,z+guard[s]);
                loose+=ph[s][i]*sec[s][i];
            }
            if(loose*(1.+units)+shear_shift+highest_shift<threshold)continue;
            for(int v=0;v<vc;v++){
                double z=0.;
                for(int s=0;s<2;s++)for(int i=0;i<5;i++)z+=corner[v][s][i]*sec[s][i];
                if(z*(1.+units)+shear_shift+pivot_shift[v]>=threshold){
                    if(blocked_mask)*blocked_mask=mask;
                    if(blocked_pivot)*blocked_pivot=v;
                    return false;
                }
            }
        }
        return true;
    }
    bool below(const Dual& T,double threshold) const {
#ifndef PIVOT_ALL_VERTICES
        if(upper(T)>=threshold-small)return false;
#endif
#if defined(PIVOT_CERTIFY) || defined(PIVOT_ALL_VERTICES)
        const bool accepted=direct(T,threshold);
#ifdef PIVOT_TRACE_OUTPUT
        if(accepted)record_trace(domain,box,T,threshold);
#endif
        return accepted;
#else
        return true;
#endif
    }
    double upper(const Dual& T) const {
        double a[2][5]{},dt[2][5][10]{},mass=1.;
        for(int s=0;s<2;s++)for(int i=0;i<5;i++){
            const auto& M=T[s];Vec y{};double err=0;
            for(int j=0;j<5;j++){
                for(int k=0;k<5;k++){
                    y[j]+=M[j][k]*n[s][i][k];
                    err+=std::abs(M[j][k])*dr[s][i][j]*dr[s][i][k];
                    mass+=std::abs(M[j][k])*(1.+std::abs(n[s][i][k])+dr[s][i][k])*
                          (1.+std::abs(n[s][i][j])+dr[s][i][j])*ph[s][i];
                }
                err+=2*std::abs(y[j])*nl[s][i][j];
            }
            for(int j=0;j<5;j++)a[s][i]+=y[j]*n[s][i][j];
            a[s][i]+=err;
            for(int k=0;k<domain.shear;k++){
                auto [p,q]=domain.axes[k];
                if(s==0){if(i==p)dt[s][i][k]=2*y[q];}
                else if(inv[q][i]!=0.){
                    double v=0.;for(int j=0;j<5;j++)v+=y[j]*inv[j][p];
                    dt[s][i][k]=-2*inv[q][i]*v;
                }
            }
        }
        double top=-1e100;
        for(int j=0;j<vc;j++){
            double val=0.;std::array<double,10>der{};
            for(int s=0;s<2;s++)for(int i=0;i<5;i++){
                double r=corner[j][s][i];val+=r*a[s][i];
                for(int k=0;k<domain.shear;k++)der[k]+=r*dt[s][i][k];
            }
            for(int k=0;k<domain.shear;k++)val+=std::abs(der[k])*rad[5+k];
            top=std::max(top,val);
        }
        return top+small*mass;
    }
};

double projected(const Frame& f,const Probe& test,int side,int start){
    double sum=0.,l1=1.,pbound=1.;
    for(double x:test.v)l1+=std::abs(x);
    for(int i=start;i<5;i++){
        double v=0.,r=0.;
        for(int j=0;j<5;j++){
            v+=f.n[side][i][j]*test.v[j];
            r+=f.dr[side][i][j]*std::abs(test.v[j]);
        }
        double q=std::abs(v)+r;
        sum+=f.ph[side][i]*q*q;pbound+=f.ph[side][i];
    }
    return sum+0x1p-36*(1.+sum+pbound*l1*l1);
}

#ifdef PIVOT_REFLECT
#include "pivot_reflections.hpp"
#ifdef PIVOT_NORMAL
#include "pivot_reflection_distance.hpp"
#endif
#endif

#ifdef PIVOT_MIX
#include "pivot_mixed.hpp"
#endif

struct Engine {
    const Domain& d;
#ifdef PIVOT_REFLECT
    ReflectionBank reflections;
#endif
#ifdef PIVOT_MIX
    MixBank mix;
    uint64_t mix_exits=0, mix_calls=0;
#endif
    const Packets* packets=nullptr;
    uint64_t made=0,retangent_closed=0;
    int depth_cap;
    uint64_t node_cap;
    int collect;
    std::ofstream sample;
    std::ostream* frontier=nullptr;
    int level_offset=0;
    std::vector<Box>* retained_boxes=nullptr;
    uint64_t nodes=0,leaf[8]{},half[2]{},total_open=0;int max_depth=0;
    uint64_t rng=123543;
    std::vector<Coord>pool;
    Engine(const Domain& chart,int depth,uint64_t cap,int size,const std::string& outfile):
        d(chart),
#ifdef PIVOT_REFLECT
        reflections(chart),
#endif
#ifdef PIVOT_MIX
        mix(chart),
#endif
        depth_cap(depth),node_cap(cap),collect(size),sample(outfile){}
    void open(const Frame& f,int t){
        leaf[t]++;total_open++;
        if(retained_boxes)retained_boxes->push_back(f.box);
        if(frontier){
            frontier->write(reinterpret_cast<const char*>(f.box.l.data()),(d.shear+5)*sizeof(double));
            frontier->write(reinterpret_cast<const char*>(f.box.h.data()),(d.shear+5)*sizeof(double));
            assert(*frontier);
        }
        if(pool.size()<(size_t)collect){pool.push_back(f.mid);return;}
        rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;
        uint64_t j=rng%total_open;
        if(j<(uint64_t)collect)pool[j]=f.mid;
    }
#ifdef PIVOT_MOVING
    MovingSupports moving;
#endif
#ifdef PIVOT_RATIONAL
    RationalTangents rational;
#endif
    void visit(Box b,int depth,int need,std::array<int,2> old,int center,const Support* last=nullptr,int inherited_aux=-1) {
        nodes++;max_depth=std::max(max_depth,depth);
        if(!contract(d,b)){leaf[1]++;return;}
#ifdef PIVOT_GEOM
        if((depth+level_offset)%4==0 && (!phase_steps(d,b) || !contract(d,b))){leaf[2]++;return;}
#endif
#ifdef PIVOT_LEAST
        if((depth+level_offset)%3==0 && (!least_steps(d,b) || !contract(d,b))){leaf[2]++;return;}
#endif
#ifdef PIVOT_MARKED_FLAG
        if((depth+level_offset)%3==0 && (!MarkedFlag(d,b).narrow() || !contract(d,b))){leaf[2]++;return;}
#endif
#ifdef PIVOT_WEDGE
        if(depth+level_offset>=4 && (depth+level_offset)%4==0 && (!WedgeSweep(b).possible(14,2) || !contract(d,b))){leaf[3]++;return;}
#endif
        Frame f(d,b);
        for(auto& v:d.kz){
            int i=v.kind;
            if(projected(f,v,0,i)<f.pl[0][i]-small){leaf[2]++;return;}
        }
        for(auto& v:d.probes){
            if(projected(f,v,v.kind,0)<v.floor-small){leaf[3]++;return;}
        }
#ifdef PIVOT_FRAMES
        if(depth+level_offset>=8 && (depth+level_offset)%3==0){
            PairedFrames pairs(d,b);
            if(pairs.exclude()){leaf[3]++;return;}
        }
#endif
#ifdef PIVOT_GEOM
#ifndef PIVOT_LEAST
        if(d.shear==10 && depth+level_offset>=24 && (depth+level_offset)%8==0){
            ShortLists p(d,b);
            if(!p.possible()){leaf[3]++;return;}
        }
#endif
#endif
        f.vertices(b);
        if(!f.vc){leaf[1]++;return;}
        auto dtest=[&](int i){return i>=0&&f.midpoint(d.centers[i])<d.center_limit+1.e-6&&f.below(d.centers[i],d.center_limit-small);};
        if(dtest(center)){leaf[4]++;return;}
#ifdef PIVOT_AUX
        AuxCenters::Neighbors aux_list;
        auto auxcheck=[&](int i){
            if(i<0)return false;
            const Dual& T=d.aux.rows[i].T;
            return f.midpoint(T)<10.760001&&f.below(T,10.76-small);
        };
        if(auxcheck(inherited_aux)){leaf[4]++;return;}
        if(d.shear==10 && depth+level_offset>=9 && ((depth+level_offset)%3==0 || depth==depth_cap)){
            aux_list=d.aux.query(f.mid,500);
            int closest=inherited_aux;
            double best=closest<0?1.e40:f.midpoint(d.aux.rows[closest].T);
            for(int h=0;h<aux_list.n;h++){
                int i=aux_list.ids[h];
                double val=f.midpoint(d.aux.rows[i].T);
                if(val<best){best=val;closest=i;}
            }
            if(closest!=inherited_aux&&auxcheck(closest)){leaf[4]++;return;}
            inherited_aux=closest;
        }
#endif
#ifdef PIVOT_REFLECT
        std::vector<std::pair<Dual,double>> mirror;
        if(d.shear==10 && depth+level_offset>=12 && ((depth+level_offset)%2==0 || depth==depth_cap)){
#ifdef PIVOT_NORMAL
            auto candidates=reflections.sample(f,32);
            if(NormalDistance(reflections,f).best(candidates)<.09033749999){leaf[4]++;return;}
#endif
            auto picks=reflections.sample(f,8);mirror.reserve(picks.size());
            for(auto p:picks){
                Dual t{};double cap=reflections.coefficients(p,t);
                if(f.midpoint(t)<cap+.36){
                    if(f.below(t,cap)){leaf[4]++;return;}
                    mirror.emplace_back(t,cap);
                }
            }
        }
#endif
        auto carry=[&](const Support& s,int k){
            return f.midpoint(s.tensor[k])<s.intercept[k]+1.e-6&&
                   f.below(s.tensor[k],s.intercept[k]-small);
        };
        if(last)for(int k=0;k<2;k++)if((need>>k&1)&&carry(*last,k)){need^=1<<k;half[k]++;}
        if(!need){leaf[5]++;retangent_closed++;return;}
        auto etest=[&](int i,int k){
            return i>=0&&f.midpoint(d.supports[i].tensor[k])<d.supports[i].intercept[k]+1.e-6&&
                   f.below(d.supports[i].tensor[k],d.supports[i].intercept[k]-small);
        };
        for(int k=0;k<2;k++)if((need>>k&1)&&etest(old[k],k)){need^=1<<k;half[k]++;}
        if(!need){leaf[5]++;return;}
        double near=1e100;int nearest=-1;
        for(int i=0;i<(int)d.centers.size();i++){
            double v=f.midpoint(d.centers[i]);if(v<near){near=v;nearest=i;}
        }
        if(nearest!=center&&dtest(nearest)){leaf[4]++;return;}
        center=nearest;
        std::array<double,2>gap{{-1e100,-1e100}};
        for(int k=0;k<2;k++)if(need>>k&1){
            int first=-1,second=-1;double ng=-1e100;
            for(int i=0;i<(int)d.supports.size();i++){
                double v=d.supports[i].intercept[k]-f.midpoint(d.supports[i].tensor[k]);
                if(v>gap[k]){ng=gap[k];second=first;gap[k]=v;first=i;}
                else if(v>ng){second=i;ng=v;}
            }
            bool pass=first!=old[k]&&etest(first,k);
            if(!pass&&second!=old[k]&&etest(second,k)){pass=true;first=second;}
            old[k]=first;
            if(pass){need^=1<<k;half[k]++;}
        }
        if(!need){leaf[5]++;return;}
        Support fresh;
        if(packets && depth+level_offset>=9 && ((depth+level_offset)%4==1 || depth==depth_cap)){
#ifdef PIVOT_RATIONAL
            fresh=rational.make(*packets,f.mid,f.gram);made++;
#elif defined(PIVOT_MOVING)
            fresh=moving.make(*packets,f.mid,f.gram);made++;
#else
            fresh=packets->tangent(f.mid,f.gram);made++;
#endif
            for(int k=0;k<2;k++)if((need>>k&1)&&carry(fresh,k)){need^=1<<k;half[k]++;}
            if(!need){leaf[5]++;retangent_closed++;return;}
#ifdef PIVOT_MIX
            if(depth+level_offset>=9){
                auto tests=common_rows(f,mix);
#ifdef PIVOT_AUX
                if(d.shear==10){
                    if(aux_list.n==0)aux_list=d.aux.query(f.mid,280);
                    std::vector<std::pair<double,int>> group;
                    for(int k=0;k<aux_list.n;k++)group.push_back({f.midpoint(d.aux.rows[aux_list.ids[k]].T),aux_list.ids[k]});
                    keep_closest(group,3);
                    for(auto [score,i]:group)if(score<11.8 && tests.size()<mix_rows-4){
                        tests.push_back({&d.aux.rows[i].T,10.76-small});linear_proposal(f,tests.back());
                    }
                }
#endif
#ifdef PIVOT_REFLECT
                for(auto& p:mirror)if(tests.size()<mix_rows-3){
                    tests.push_back({&p.first,p.second});linear_proposal(f,tests.back());
                }
#endif
                const size_t plain=tests.size();
                for(int k=0;k<2;k++)if(need>>k&1){
                    tests.push_back({&fresh.tensor[k],fresh.intercept[k]});
                    linear_proposal(f,tests.back());
                    if(last){
                        tests.push_back({&last->tensor[k],last->intercept[k]});
                        linear_proposal(f,tests.back());
                    }
                    if(old[k]>=0){
                        const auto& p=d.supports[old[k]];
                        tests.push_back({&p.tensor[k],p.intercept[k]});linear_proposal(f,tests.back());
                    }
                    mix_calls++;
                    if(mixed_comparison(f,tests)){need^=1<<k;half[k]++;mix_exits++;}
                    tests.resize(plain);
                }
                if(!need){leaf[5]++;return;}
            }
#endif
            last=&fresh;
        }
        if(depth>=depth_cap){open(f,6);return;}
        if(nodes>=node_cap){open(f,7);return;}
        // Select a shear or one of four independent pivots. The fifth follows by determinant.
        int split=-1;double width=-1.;
        for(int j=0;j<5+d.shear;j++)if(j!=4){
            double v=b.h[j]-b.l[j];
            if(j<4)v*=1.35/std::sqrt(b.h[j]*b.l[j]);
            if(v>width){width=v;split=j;}
        }
        assert(split>=0&&width>1.e-13);
        Box child=b;double mid=(b.l[split]+b.h[split])/2;
        child.h[split]=mid;b.l[split]=mid;
        visit(child,depth+1,need,old,center,last,inherited_aux);visit(b,depth+1,need,old,center,last,inherited_aux);
    }
    void finish(){
        sample<<std::setprecision(17);
        for(auto& r:pool){for(int j=0;j<5+d.shear;j++)sample<<(j?" ":"")<<r[j];sample<<"\n";}
#ifdef PIVOT_MIX
        std::cerr<<"mixed "<<mix_exits<<" "<<mix_calls<<"\n";
#endif
        std::cerr<<"nodes "<<nodes<<" maxdepth "<<max_depth<<" terminals";
        for(auto k:leaf)std::cerr<<" "<<k;
        std::cerr<<" objectives "<<half[0]<<" "<<half[1]<<" open "<<total_open<<" tangents "<<made<<" dynamic_closed "<<retangent_closed<<"\n";
    }
};

int main(int argc,char**argv) {
    assert(argc==6||argc==8);
    Domain d(argv[1]);
    Engine engine(d,std::stoi(argv[2]),std::stoull(argv[3]),std::stoi(argv[4]),argv[5]);
    if(argc==8){
        Packets p(argv[6],argv[7],d.shear+5);engine.packets=&p;
        engine.visit(d.initial,0,3,{{-1,-1}},-1);
    }else engine.visit(d.initial,0,3,{{-1,-1}},-1);
    engine.finish();
    return 0;
}
