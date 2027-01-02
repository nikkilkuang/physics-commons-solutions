// Candidate mixtures of necessary trace inequalities in the marked least-plane chart.
// A simplex answer proposes a mixture. Only Frame::direct can certify the resulting trace.
struct HullVector {
    std::array<double,45> a{};
    static HullVector of(const Dual& g,bool coefficient){
        HullVector z;
        for(int s=0,k=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,k++)
            z.a[k]=g[s][i][j]*(coefficient&&i!=j?2.:1.);
        return z;
    }
    Dual matrices(bool coefficient)const{
        Dual g{};
        for(int s=0,k=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,k++)
            g[s][i][j]=g[s][j][i]=a[k]*(coefficient&&i!=j?.5:1.);
        return g;
    }
    double dot(const HullVector& b)const {
        double z=0.;for(int i=0;i<45;i++)z+=a[i]*b.a[i];return z;
    }
};
struct HullRow {
    HullVector T;
    double threshold;
    double norm;
    int floor_type=0;
};
#include "pivot_marked_affine.hpp"
#ifdef PIVOT_STATIONARY_SHIFT
#include "pivot_stationary_shift.hpp"
#endif
struct HullPlaneBank {
    struct Plane {std::array<int,5> u{},v{};std::array<double,15> uu{},vv{},uv{};};
    std::vector<Plane> planes;
    HullPlaneBank(){
        std::vector<std::array<int,5>> vectors;
        for(int n=0;n<243;n++){
            std::array<int,5> u{};int sign=0,t=n;
            for(auto& x:u){x=t%3-1;t/=3;if(!sign)sign=x;}
            if(sign==1)vectors.push_back(u);
        }
        std::set<std::array<int,10>> seen;
        for(auto u:vectors)for(auto v:vectors){
            std::array<int,10> w{};int sign=0,sum=0,gcd=0;
            for(int i=0,k=0;i<5;i++)for(int j=i+1;j<5;j++,k++){
                w[k]=u[i]*v[j]-u[j]*v[i];sum+=w[k]*w[k];gcd=std::gcd(gcd,std::abs(w[k]));
                if(!sign)sign=w[k];
            }
            if(gcd!=1||sum>6)continue;
            if(sign<0)for(auto& x:w)x=-x;
            if(!seen.insert(w).second)continue;
            Plane p;p.u=u;p.v=v;
            for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++){
                p.uu[k]=u[i]*u[j]*(i==j?1:2);
                p.vv[k]=v[i]*v[j]*(i==j?1:2);
                p.uv[k]=(u[i]*v[j]+v[i]*u[j])*(i==j?.5:1.);
            }
            planes.push_back(p);
        }
    }
};
struct MarkedRows {
    const Domain& d;
    const ReflectionBank reflect;
    const HullPlaneBank plane_bank;
    MarkedRows(const Domain& d):d(d),reflect(d){}
    static void append(std::vector<HullRow>& list,const Dual& t,double minimum,int floor_type=0){
        list.push_back({HullVector::of(t,true),minimum,std::max(.07,.08*minimum),floor_type});
    }
    std::vector<HullRow> make(const Frame& f,double length,bool use_mirrors=true,bool use_affine=false)const{
        MARKED_TIME("geometry_rows");
        std::vector<HullRow> rows;rows.reserve(120);
        auto center=d.aux.query(f.mid,480);
        std::vector<std::pair<double,const Dual*>> near;
        for(const auto& t:d.centers)near.push_back({f.midpoint(t),&t});
        for(int j=0;j<center.n;j++){const Dual& t=d.aux.rows[center.ids[j]].T;near.push_back({f.midpoint(t),&t});}
        int n=std::min(14,int(near.size()));
        std::partial_sort(near.begin(),near.begin()+n,near.end(),[](auto a,auto b){return a.first<b.first;});
        for(int j=0;j<n;j++)append(rows,*near[j].second,10.76-small);
        auto gram=HullVector::of(f.gram,false);
        const auto& b=f.box;
        double area=std::max(151./128.,lower(std::sqrt(lower(b.l[0]*b.l[1]))));
        const double a2=lower(area*area);
        length=std::max(length,lower(lower(4.*lower(a2*a2))/9.));
        for(int s=0;s<2;s++){
            std::vector<std::pair<double,int>> candidates;
            for(int i=0;i<int(reflect.vec[s].size());i++){
                const Vec& v=reflect.vec[s][i];double value=0.;
                for(int j=0,k=15*s;j<5;j++)for(int h=0;h<=j;h++,k++)value+=v[j]*v[h]*(j==h?1.:2.)*gram.a[k];
                candidates.push_back({value,i});
            }
            keep_closest(candidates,14);
            for(auto [score,i]:candidates){
                Dual t{};const Vec& v=reflect.vec[s][i];
                for(int j=0;j<5;j++)for(int h=0;h<5;h++)t[s][j][h]=v[j]*v[h];
                append(rows,t,length,1);
            }
            candidates.clear();
            std::vector<std::array<double,2>> proposal(plane_bank.planes.size());
            for(int i=0;i<int(plane_bank.planes.size());i++){
                const auto& p=plane_bank.planes[i];double u=0.,v=0.,w=0.;
                for(int k=0;k<15;k++){double x=gram.a[15*s+k];u+=p.uu[k]*x;v+=p.vv[k]*x;w+=p.uv[k]*x;}
                double area=std::sqrt(std::max(1.e-9,u*v-w*w));
                candidates.push_back({area,i});proposal[i]={-w/v,v/area};
            }
            keep_closest(candidates,18);
            for(auto [score,i]:candidates){
                const auto& p=plane_bank.planes[i];
                // Choose a dyadic unit-area change of the binary basis and an
                // upper dyadic reciprocal. Integer-sized factors keep every entry exact.
                double h=std::clamp(std::round(128.*proposal[i][0]),-512.,512.)/128.;
                int a=std::clamp(int(std::round(128.*proposal[i][1])),16,1024);
                double coeff=double(a)/256.;
                double recip=double((64*(1<<20)+a-1)/a)/(1<<20);
                Dual t{};
                for(int j=0;j<5;j++)for(int k=0;k<5;k++)
                    t[s][j][k]=coeff*(p.u[j]+h*p.v[j])*(p.u[k]+h*p.v[k])+recip*p.v[j]*p.v[k];
                append(rows,t,area,2);
            }
        }
        if(use_mirrors)for(auto p:reflect.sample(f,18)){
            Dual t{};double cap=reflect.coefficients(p,t);append(rows,t,cap);
        }
        if(use_affine)MarkedAffine(f,area,length).extend(rows);
        return rows;
    }
};

struct HullAtoms {
    const Frame& f;
    struct Atom {int mask,vertex;HullVector x;};
    std::vector<Atom> used;
    struct Shear {Dual N{};};
    std::array<int,1024> ids{};
    std::vector<Shear> bank;
    std::array<Coord,80> logs{};
    explicit HullAtoms(const Frame& f):f(f){
        ids.fill(-1);bank.reserve(80);
        used.push_back({-1,-1,HullVector::of(f.gram,false)});
        for(int j=0;j<15;j++)used[0].x.a[30+j]=j<5?std::log(f.mid[j]):f.mid[j];
        for(int v=0;v<f.vc;v++)for(int j=0;j<5;j++)logs[v][j]=std::log(f.corner[v][0][j]);
    }
    const Dual& basis(int mask){
        if(ids[mask]>=0)return bank[ids[mask]].N;
        ids[mask]=bank.size();bank.emplace_back();Dual& a=bank.back().N;
        for(int i=0;i<5;i++)a[0][i][i]=a[1][i][i]=1.;
        for(int k=0;k<f.domain.shear;k++){
            auto [i,j]=f.domain.axes[k];a[0][i][j]=(mask>>k&1)?f.box.h[5+k]:f.box.l[5+k];
        }
        for(int len=1;len<5;len++)for(int i=0;i+len<5;i++){
            int j=i+len;for(int h=i+1;h<=j;h++)a[1][j][i]-=a[0][i][h]*a[1][j][h];
        }
        return a;
    }
    Atom create(int mask,int vertex){
        auto& a=basis(mask);Atom out{mask,vertex,{}};
        for(int s=0,k=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<=i;j++,k++)
            for(int h=0;h<5;h++)out.x.a[k]+=f.corner[vertex][s][h]*a[s][h][i]*a[s][h][j];
        for(int j=0;j<5;j++)out.x.a[30+j]=logs[vertex][j];
        for(int j=0;j<f.domain.shear;j++)out.x.a[35+j]=(mask>>j&1)?f.box.h[5+j]:f.box.l[5+j];
        return out;
    }
    std::pair<double,int> best_pivot(const HullVector& t,int mask){
        auto& a=basis(mask);double v[10]{};
        for(int s=0;s<2;s++)for(int h=0;h<5;h++){
            const auto& row=a[s][h];
            for(int i=0,k=15*s;i<5;i++)for(int j=0;j<=i;j++,k++)v[5*s+h]+=t.a[k]*row[j]*row[i];
        }
        double best=-1.e100;int found=-1;
        double shear=0.;
        for(int j=0;j<f.domain.shear;j++)shear+=t.a[35+j]*((mask>>j&1)?f.box.h[5+j]:f.box.l[5+j]);
        for(int j=0;j<f.vc;j++){
            double y=shear;for(int s=0;s<2;s++)for(int i=0;i<5;i++)y+=f.corner[j][s][i]*v[5*s+i];
            for(int i=0;i<5;i++)y+=t.a[30+i]*logs[j][i];
            if(y>best){best=y;found=j;}
        }
        return {best,found};
    }
    std::pair<int,int> propose(const HullVector& t){
        MARKED_TIME("propose_atom");
        double high=-1.e100;int mask=0,pivot=0;
        int full=(1<<f.domain.shear)-1;
        for(int k:{0,full,341&full,682&full,used.back().mask}){
            if(k<0)continue;
            auto [v,p]=best_pivot(t,k);if(v>high){high=v;mask=k;pivot=p;}
        }
        for(int pass=0;pass<3;pass++){
            int old=mask;
            for(int j=0;j<f.domain.shear;j++){
                int m=mask^(1<<j);auto [v,p]=best_pivot(t,m);
                if(v>high){high=v;mask=m;pivot=p;}
            }
            if(mask==old)break;
        }
        return {mask,pivot};
    }
};

struct HullGame {
    static constexpr int max_rows=280,max_atoms=72;
    struct Solution {std::array<double,max_rows> weights{};std::array<double,max_atoms> lambda{};HullVector mixture;};
    // Maximize the least row slack on the simplex of the currently held atoms.
    static bool solve(const std::vector<HullRow>& rows,const std::vector<HullAtoms::Atom>& atoms,Solution& out){
        MARKED_TIME("hull_lp");
        const int n=atoms.size(),m=rows.size()+1;
        assert(n>0&&n<max_atoms&&m<max_rows);
        double t[max_rows][max_atoms+1];int base[max_rows],non[max_atoms];
        double shift=1.;
        for(int i=0;i<m-1;i++){
            const auto& r=rows[i];double div=1./r.norm;
            double zero=r.T.dot(atoms[0].x);
            for(int j=1;j<n;j++)t[i][j-1]=(zero-r.T.dot(atoms[j].x))*div;
            t[i][n-1]=1.;t[i][n]=(zero-r.threshold)*div;
            shift=std::max(shift,1.-t[i][n]);
        }
        for(int i=0;i<m-1;i++)t[i][n]+=shift;
        for(int j=0;j<n-1;j++)t[m-1][j]=1.;
        t[m-1][n-1]=0.;t[m-1][n]=1.;
        for(int j=0;j<=n;j++)t[m][j]=0.;
        t[m][n-1]=-1.;
        for(int i=0;i<m;i++)base[i]=n+i;
        for(int j=0;j<n;j++)non[j]=j;
        for(int it=0;it<180;it++){
            int s=-1,r=-1;double best=-1.e-8,ratio=1.e100;
            for(int j=0;j<n;j++)if(t[m][j]<best){best=t[m][j];s=j;}
            if(s<0)break;
            for(int i=0;i<m;i++)if(t[i][s]>1.e-9){
                double v=t[i][n]/t[i][s];
                if(v<ratio-1.e-10||(std::abs(v-ratio)<=1.e-10&&(r<0||base[i]<base[r]))){ratio=v;r=i;}
            }
            if(r<0)return false;
            double inv=1./t[r][s];
            for(int i=0;i<=m;i++)if(i!=r){
                double v=t[i][s]*inv;
                if(std::abs(v)>1.e-19)for(int j=0;j<=n;j++)if(j!=s)t[i][j]-=t[r][j]*v;
                t[i][s]=-v;
            }
            for(int j=0;j<=n;j++)if(j!=s)t[r][j]*=inv;
            t[r][s]=inv;std::swap(base[r],non[s]);
        }
        for(int j=0;j<n;j++){
            int i=non[j]-n;
            if(i>=0&&i<m-1)out.weights[i]=std::max(0.,t[m][j])/rows[i].norm;
        }
        std::array<double,max_atoms> lambda{};double sum=0.;
        for(int i=0;i<m;i++)if(base[i]<n-1){lambda[base[i]+1]=std::max(0.,t[i][n]);sum+=lambda[base[i]+1];}
        lambda[0]=std::max(0.,1.-sum);sum+=lambda[0];
        if(!(sum>0.&&std::isfinite(sum)))return false;
        for(int j=0;j<n;j++){
            out.lambda[j]=lambda[j]/sum;
            for(int h=0;h<45;h++)out.mixture.a[h]+=out.lambda[j]*atoms[j].x.a[h];
        }
        return true;
    }
    static bool combine(const std::vector<HullRow>& rows,const Solution& sol,Dual& matrix,Coord& linear,double& cutoff){
        double high=*std::max_element(sol.weights.begin(),sol.weights.end());
        if(!(high>0.&&std::isfinite(high)))return false;
        HullVector total;double intercept=0.,mass=1.,absolute=1.;
        for(int k=0;k<int(rows.size());k++)if(sol.weights[k]>0.){
            double w=std::floor(0x1p24*(sol.weights[k]/high))*0x1p-24;
            if(w==0.)continue;
            double term=w*rows[k].threshold;
            intercept+=term;absolute+=std::abs(term);
            for(int j=0;j<45;j++){
                double a=w*rows[k].T.a[j];total.a[j]+=a;mass+=std::abs(a);
            }
        }
        matrix=total.matrices(true);
        for(int j=0;j<15;j++)linear[j]=total.a[30+j];
        for(auto& s:matrix)for(int i=0;i<5;i++)s[i][i]+=0x1p-37*mass;
        cutoff=intercept-0x1p-36*(absolute+mass);
        return true;
    }
};
#include "pivot_marked_game.hpp"
struct HullCert {
    Dual T{};
    double cutoff=0.;
    bool valid=false,geometry=false;
    Coord curvature{},slope{};
    Coord affine{};
    bool affine_used=false;
    double area=0.,length=0.,area_weight=0.,length_weight=0.;
    bool local=false;
    double local_intercept=0.;
    bool box_energy=false;
    double threshold_at(double a,double q)const{
        double delta=area_weight*std::max(0.,area-a)+length_weight*std::max(0.,length-q);
        return cutoff-delta-0x1p-37*(1.+std::abs(cutoff)+delta+area_weight+length_weight);
    }
};
void hull_branch_rates(const Frame& f,const HullAtoms& atoms,const HullGame::Solution& sol,HullCert& cert){
    Coord mean{},sq{},var{};
    for(int a=0;a<int(atoms.used.size());a++)if(sol.lambda[a]>0.){
        const auto& z=atoms.used[a];
        for(int i=0;i<15;i++){
            double x=.5;
            if(z.mask>=0){
                if(i<5){
                    const double w=f.box.h[i]-f.box.l[i];
                    if(w>1.e-12)x=std::clamp((f.corner[z.vertex][0][i]-f.box.l[i])/w,0.,1.);
                }else x=(z.mask>>(i-5))&1;
            }
            mean[i]+=sol.lambda[a]*x;sq[i]+=sol.lambda[a]*x*x;
        }
    }
    for(int i=0;i<15;i++)var[i]=.25+3.*std::max(0.,sq[i]-mean[i]*mean[i]);
    double center=std::max(1.e-5,std::abs(f.midpoint(cert.T)));
    Vec grad[2][5]{};
    for(int s=0;s<2;s++)for(int i=0;i<5;i++)for(int j=0;j<5;j++)
        for(int k=0;k<5;k++)grad[s][i][j]+=cert.T[s][j][k]*f.n[s][i][k];
    for(int i=0;i<5;i++){
        double h=0.,delta=0.;
        for(int s=0;s<2;s++)for(int j=0;j<5;j++){
            double value=f.pc[s][i]*grad[s][i][j]*f.n[s][i][j];h+=value;delta+=(s?-1:1)*value;
        }
        cert.curvature[i]=std::sqrt(std::max(0.,h)*var[i]/center);
        cert.slope[i]=std::abs(delta)/center;
    }
    for(int k=0;k<f.domain.shear;k++){
        auto [i,j]=f.domain.axes[k];
        double a=f.pc[0][i]*cert.T[0][j][j],delta=2*f.pc[0][i]*grad[0][i][j];
        double u=0.,v=0.;
        for(int l=0;l<5;l++){
            double w=f.pc[1][l]*f.inv[j][l];
            u+=w*f.inv[j][l];
            for(int h=0;h<5;h++){
                v+=cert.T[1][l][h]*f.inv[l][i]*f.inv[h][i];
                delta-=2*w*grad[1][l][h]*f.inv[h][i];
            }
        }
        cert.curvature[5+k]=std::sqrt(std::max(0.,2*(a+u*v))*var[5+k]/center);
        cert.slope[5+k]=std::abs(delta)/center;
    }
}
#include "pivot_marked_energy.hpp"
#include "pivot_marked_vertices.hpp"
struct MarkedHull {
#ifdef PIVOT_STATIONARY_SHIFT
    MarkedDisplacement displacements;
#endif
    MarkedEnergy* energy=nullptr;
    bool incremental=false;
    MarkedVertices* vertex=nullptr;
    bool check(const Frame& f,const Dual& t,double c,int* m=nullptr,int* v=nullptr,const Coord* a=nullptr){
        return vertex?vertex->check(f,t,c,m,v,a):f.direct(t,c,m,v,a);
    }
    const Packets& packet;const RationalTangents& tangent;
    uint64_t calls=0,rounds=0,exact=0;
    MarkedHull(const Packets& p,const RationalTangents& t):packet(p),tangent(t){}
    Support at(const Coord& c,const Dual& g,bool rev){return energy?energy->get(c,g,rev):tangent.make(packet,c,g,rev);}
    bool find(const Frame& f,const std::vector<HullRow>& common,int obj,bool reversed,int limit,HullCert& result,
              bool efficient=false,const Support* initial=nullptr){
        MARKED_TIME("find_mixture");
        calls++;
        HullAtoms atoms(f);std::vector<HullRow> rows=common;
        HullVector g=atoms.used.front().x;
        IncrementalGame warm;bool want_energy=true;
        for(int it=0;it<limit;it++){
            rounds++;
            bool added=false;
            if(want_energy){
                auto z=it==0 && initial?*initial:at(f.mid,g.matrices(false),reversed);
                auto e=HullVector::of(z.tensor[obj],true);double intercept=z.intercept[obj]-small;
                added=it==0||intercept-e.dot(g)>1.e-6;
                if(added)rows.push_back({e,intercept,obj?.4:1.});
#ifdef PIVOT_STATIONARY_SHIFT
                HullRow displaced{};
                if(displacements.propose(g.matrices(false),z.tensor[obj],intercept,obj,displaced)
                   && (it==0 || displaced.threshold-displaced.T.dot(g)>1.e-6)){
                    rows.push_back(displaced);added=true;
                }
#endif
                if(!added && efficient)return false;
            }
            HullGame::Solution sol;
            if(incremental){if(!warm.solve(rows,atoms.used,sol))return false;}
            else if(!HullGame::solve(rows,atoms.used,sol))return false;
            Dual t;double cutoff;Coord affine{};
            if(!HullGame::combine(rows,sol,t,affine,cutoff))return false;
            auto flat=HullVector::of(t,true);
            bool affine_used=false;
            for(int j=0;j<15;j++){flat.a[30+j]=affine[j];if(affine[j]!=0.)affine_used=true;}
            bool geometry=true;
            for(int i=common.size();i<int(rows.size());i++)
                if(sol.weights[i]>0.)geometry=false;
            result={t,cutoff,true,geometry};
            result.affine=affine;result.affine_used=affine_used;
#ifdef PIVOT_STATIONARY_SHIFT
            for(size_t i=common.size();i<rows.size();i++)
                if(rows[i].floor_type==4&&sol.weights[i]>0.)result.box_energy=true;
#endif
            double peak=*std::max_element(sol.weights.begin(),sol.weights.end());
            for(int i=0;i<int(common.size());i++)if(sol.weights[i]>0.){
                double w=std::floor(0x1p24*(sol.weights[i]/peak))*0x1p-24;
                if(w==0.)continue;
                const auto& c=common[i];
                if(c.floor_type==1){result.length_weight+=w;result.length=c.threshold;}
                if(c.floor_type==2){result.area_weight+=w;result.area=c.threshold;}
                if(c.floor_type==3){result.local=true;result.local_intercept+=w*c.threshold;}
            }
            hull_branch_rates(f,atoms,sol,result);
            if(efficient){
                double slack=1.e10;
                for(auto& row:rows)slack=std::min(slack,(row.T.dot(sol.mixture)-row.threshold)/row.norm);
                if(slack> -1.e-6){
                    g=sol.mixture;want_energy=true;continue;
                }
                want_energy=false;
            }
            auto [mask,pivot]=atoms.propose(flat);
            auto fresh=atoms.create(mask,pivot);
            if(flat.dot(fresh.x)<cutoff+1.e-7){
                MARKED_TIME("direct_mixture");
                exact++;
                if(check(f,t,cutoff,&mask,&pivot,affine_used?&affine:nullptr))return true;
                fresh=atoms.create(mask,pivot);
            }
            bool seen=false;
            for(auto& a:atoms.used)if(a.mask==fresh.mask&&a.vertex==fresh.vertex){seen=true;break;}
            if(!seen)atoms.used.push_back(fresh);
            else if(!added)return false;
            g=sol.mixture;
        }
        return false;
    }
};
