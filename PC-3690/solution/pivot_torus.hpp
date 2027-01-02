// Experimental necessary phase ranges in the marked least-plane chart.
using Triple = std::array<int,3>;
using PhaseCoeffs = std::array<Triple,2>;

struct BlockPhases {
    const Domain& d;
    Box& box;
    int raw[2][3]{}, idx[5][5]{};
    std::array<std::array<Range,3>,3> tri{};
    Range h;
    Range piv[5];
    static constexpr double guard=2.e-9;

    BlockPhases(const Domain& domain,Box& b):d(domain),box(b) {
        assert(d.shear==10);
        for(int k=0;k<10;k++)idx[d.axes[k][0]][d.axes[k][1]]=5+k;
        h=at(idx[0][1]);
        for(int i=0;i<2;i++)for(int j=0;j<3;j++)raw[i][j]=idx[i][2+j];
        for(int i=0;i<5;i++)piv[i]=at(i);
        for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)tri[i][j]=at(idx[2+i][2+j]);
    }
    Range at(int i)const{return {box.l[i],box.h[i]};}
    static Range interval(double a){return {a,a};}
    static Range inverse(Range g){assert(g.l*g.h>0.);return {lower(1./g.h),higher(1./g.l)};}
    static PhaseCoeffs add(const PhaseCoeffs& a,int m,const PhaseCoeffs& b,int n){
        PhaseCoeffs c{};
        for(int i=0;i<2;i++)for(int j=0;j<3;j++)c[i][j]=m*a[i][j]+n*b[i][j];
        return c;
    }
    static std::array<Range,3> apply(const Triple& v,const std::array<std::array<Range,3>,3>& N){
        std::array<Range,3> z{};
        for(int i=0;i<3;i++){
            z[i]=interval(v[i]);
            for(int j=i+1;j<3;j++)if(v[j])z[i]=range_add(z[i],range_scale(v[j],N[i][j]));
        }
        return z;
    }
    Range form(const Triple& a,const Triple& b)const {
        auto x=apply(a,tri),y=apply(b,tri);Range value{};
        for(int j=0;j<3;j++)value=range_add(value,range_mul(piv[j+2],a==b?square(x[j]):range_mul(x[j],y[j])));
        return value;
    }
    double adj_upper(const Triple& v)const{
        std::array<Range,3> z{};
        for(int i=0;i<3;i++){
            z[i]=interval(v[i]);
            for(int j=0;j<i;j++)z[i]=range_sub(z[i],range_mul(tri[j][i],z[j]));
        }
        double upper=0.;
        for(int j=0;j<3;j++){
            const double other=higher(piv[2+(j+1)%3].h*piv[2+(j+2)%3].h);
            upper=higher(upper+higher(other*square(z[j]).h));
        }
        return upper;
    }
    // Sum c_(ik)*X_(ik), where the raw triangular entries are
    // Y_0 = X_0 + h X_1 and Y_1 = X_1.
    Range linear(const PhaseCoeffs& c)const {
        Range t{};
        for(int j=0;j<3;j++){
            if(c[0][j])t=range_add(t,range_scale(c[0][j],at(raw[0][j])));
            Range a=range_sub(interval(c[1][j]),range_scale(c[0][j],h));
            if(c[0][j]||c[1][j])t=range_add(t,range_mul(a,at(raw[1][j])));
        }
        return t;
    }
    bool tighten(const PhaseCoeffs& c,Range goal){
        Range terms[6]{},coef[6]{};
        for(int j=0;j<3;j++){
            coef[j]=interval(c[0][j]);
            coef[3+j]=range_sub(interval(c[1][j]),range_scale(c[0][j],h));
        }
        for(int i=0;i<6;i++)terms[i]=range_mul(coef[i],at(raw[i/3][i%3]));
        for(int i=0;i<6;i++)if(coef[i].l>0.||coef[i].h<0.){
            Range other{};
            for(int k=0;k<6;k++)if(k!=i)other=range_add(other,terms[k]);
            if(!update_range(box,raw[i/3][i%3],range_mul(range_sub(goal,other),inverse(coef[i]))))return false;
        }
        return true;
    }
    static bool window(Range arg,double c,double rad,Range& allowed) {
        const double first=std::ceil(lower(lower(arg.l-c)-rad));
        const double last=std::floor(higher(higher(arg.h-c)+rad));
        if(first>last)return false;
        allowed={std::max(arg.l,lower(lower(first+c)-rad)),std::min(arg.h,higher(higher(last+c)+rad))};
        return allowed.l<=allowed.h;
    }
    struct Disk {
        int U[2][2]={{1,0},{0,1}};
        double a,b,c,det,o[2]{},rad2=0.;
        Disk(Range aa,Range ab,Range bb){
            const double center=(ab.l+ab.h)/2;
            const double e=std::max(ab.h-center,center-ab.l)+guard;
            const double base[3]={aa.h+e,center,bb.h+e};
            for(int it=0;it<14;it++){
                auto gram=[&](int i,int j){
                    return base[0]*U[0][i]*U[0][j]+base[1]*(U[1][i]*U[0][j]+U[0][i]*U[1][j])+base[2]*U[1][i]*U[1][j];};
                a=gram(0,0);b=gram(1,1);c=gram(0,1);
                if(a>b+1.e-12){
                    for(auto& row:U)std::swap(row[0],row[1]);
                    continue;
                }
                int k=int(std::round(c/a));
                if(k&&std::abs(c)>a/2+1.e-12){
                    for(auto& row:U)row[1]-=k*row[0];
                    continue;
                }
                if(c<0.){
                    for(auto& row:U)row[1]=-row[1];
                    c=-c;
                }
                det=a*b-c*c;
                assert(det>.01&&a<512.&&b<512.);
                o[0]=b*(a-c)/(2*det);
                o[1]=a*(b-c)/(2*det);
                rad2=a*b*(a+b-2*c)/(4*det)+guard;
                return;
            }
            assert(false);
        }
    };
    bool disk_constraint(const Disk& g,const PhaseCoeffs& w,const PhaseCoeffs& v,double need){
        if(need<=0.)return true;
        double margin=g.rad2-need+guard;
        if(margin<0.)return false;
        int det=g.U[0][0]*g.U[1][1]-g.U[1][0]*g.U[0][1];assert(std::abs(det)==1);
        auto w0=add(w,det*g.U[1][1],v,-det*g.U[0][1]);
        auto w1=add(w,-det*g.U[1][0],v,det*g.U[0][0]);
        std::array<PhaseCoeffs,4> directions;
        directions[0]=w0;directions[1]=w1;directions[2]=add(w0,1,w1,1);directions[3]=add(w0,1,w1,-1);
        double centers[4]={g.o[0],g.o[1],g.o[0]+g.o[1],g.o[0]-g.o[1]};
        double var[4]={g.b,g.a,g.a+g.b-2*g.c,g.a+g.b+2*g.c};
        bool remains[2]={true,true},used[4]={};
        Range bands[2][4];
        for(int j=0;j<4;j++){
            double radius=std::sqrt(margin*var[j]/g.det)+guard;
            if(radius>=.5)continue;
            const auto q=linear(directions[j]);used[j]=true;
            for(int s=0;s<2;s++)if(remains[s])
                remains[s]=window(q,(s?-1.:1.)*centers[j],radius,bands[s][j]);
            if(!remains[0]&&!remains[1])return false;
        }
        for(int j=0;j<4;j++)if(used[j]){
            Range z=remains[0]?bands[0][j]:bands[1][j];
            if(remains[0]&&remains[1]){
                z.l=std::min(z.l,bands[1][j].l);z.h=std::max(z.h,bands[1][j].h);
            }
            if(!tighten(directions[j],z))return false;
        }
        return true;
    }
    bool possible(){
        const double floor=79./64.;
        Range b01=range_mul(piv[0],h);
        Range b11=range_add(piv[1],range_mul(piv[0],square(h)));
        Disk horizontal(piv[0],b01,b11);
        for(int code=1;code<27;code++){
            Triple u{{code/9-1,(code/3)%3-1,code%3-1}};
            int pos=-1;
            for(int j=0;j<3;j++)if(u[j]){pos=j;break;}
            if(pos<0||u[pos]<0)continue;
            // Primal lifts have a joint binary phase modulo the plane basis.
            double need=floor-form(u,u).h-guard;
            PhaseCoeffs l{},r{};l[0]=u;r[1]=u;
            if(!disk_constraint(horizontal,l,r,need))return false;
            const double adj=adj_upper(u);
            const int i=(pos+1)%3,j=(pos+2)%3;
            Triple e{},f{};
            // u cross e_i and u cross e_j for a positive cyclic order.
            e[pos]=-u[j];e[j]=1;f[pos]=u[i];f[i]=-1;
            Disk normal(form(e,e),form(e,f),form(f,f));
            for(auto v:{std::array<int,2>{1,0},{0,1},{1,1},{1,-1}}){
                Range v1=range_sub(interval(v[1]),range_scale(v[0],h));
                double bin=higher(higher(double(v[0]*v[0])/piv[0].l)+higher(square(v1).h/piv[1].l));
                const double req=1.-higher(adj*bin)-guard;
                if(req<=0.)continue;
                PhaseCoeffs z0{},z1{};
                for(int k=0;k<2;k++){
                    z0[k][i]=v[k];z0[k][pos]=-u[i]*v[k];
                    z1[k][j]=v[k];z1[k][pos]=-u[j]*v[k];
                }
                if(!disk_constraint(normal,z0,z1,req))return false;
            }
        }
        return true;
    }
};
