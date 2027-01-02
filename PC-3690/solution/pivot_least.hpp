// Necessary inequalities for a globally least plane spanning the first two columns.
// All quantities in this file refer to one rank-five determinant-one physical chart.
Range positive_product(Range a,Range b){return {lower(a.l*b.l),higher(a.h*b.h)};}
Range square(Range a){
    double t=lowabs(a),u=highabs(a);return {lower(t*t),higher(u*u)};
}
Range range_sub(Range a,Range b){return range_add(a,{-b.h,-b.l});}
Range circle_range(Range z){
    // Return the closed convex interval hull of distances to the nearest integer.
    double a=std::round(z.l),b=std::round(z.h);
    double l=a==b&&((z.l>=a)||(z.h<=a))?std::min(std::abs(z.l-a),std::abs(z.h-a)):0.;
    double h=a==b?std::max(std::abs(z.l-a),std::abs(z.h-b)):.5;
    return {std::max(0.,lower(l)),std::min(.5,higher(h))};
}
bool push_circle(Range z,double floor,Range& good){
    if(floor>.5)return false;
    if(floor<=0){good=z;return true;}
    double first=std::ceil(lower(lower(z.l-1.)+floor));
    double last=std::floor(higher(z.h-floor));
    if(first>last)return false;
    good={std::max(z.l,lower(first+floor)),std::min(z.h,higher(higher(last+1.)-floor))};
    return good.l<=good.h;
}
bool update_range(Box& b,int j,Range r){
    b.l[j]=std::max(b.l[j],r.l);b.h[j]=std::min(b.h[j],r.h);return b.l[j]<=b.h[j];
}
bool least_steps(const Domain& d,Box& b){
    assert(d.shear==10);
    const double a=39./32., alow=151./128.,ahigh=higher(327./250.);
    if(!product_cut(b,3,alow*alow,true)||!product_cut(b,3,higher(ahigh*ahigh),false))return false;
    Range g[5];for(int i=0;i<5;i++)g[i]={b.l[i],b.h[i]};
    Range area=positive_product(g[0],g[1]);
    area.l=std::max(area.l,alow*alow);area.h=std::min(area.h,higher(ahigh*ahigh));
    if(area.l>area.h)return false;
    int idx[5][5]{};
    for(int k=0;k<10;k++)idx[d.axes[k][0]][d.axes[k][1]]=5+k;
    auto R=[&](int k){return Range{b.l[k],b.h[k]};};
    Range h=R(idx[0][1]);
    Range xi[3]={R(idx[2][3]),R(idx[2][4]),R(idx[3][4])};
    // M is the physical three-dimensional quotient. m(v) is at least one by plane duality.
    std::array<std::array<int,3>,13> vv{};
    int nv=0;
    for(int j=-1;j<=1;j++)for(int k=-1;k<=1;k++)for(int l=-1;l<=1;l++){
        if((j!=0?j:(k!=0?k:l))!=1)continue;
        vv[nv++]={j,k,l};
    }
    assert(nv==13);
    for(auto v:vv){
        Range proj0=range_add({double(v[0]),double(v[0])},range_add(range_scale(v[1],xi[0]),range_scale(v[2],xi[1])));
        Range proj1=range_add({double(v[1]),double(v[1])},range_scale(v[2],xi[2]));
        double m=higher(higher(g[2].h*square(proj0).h)+higher(g[3].h*square(proj1).h));
        m=higher(m+higher(g[4].h*v[2]*v[2]));
        if(m<g[2].l)return false;
        Range z[2]{};
        for(int i=0;i<2;i++)for(int k=0;k<3;k++)if(v[k])z[i]=range_add(z[i],range_scale(v[k],R(idx[i][2+k])));
        // Treat each primitive (1,0),(0,1),(1,-1),(1,1) in the binary plane.
        // The phase is u0*Z1 - u1*(Z0 - h Z1), where Z0,Z1 are the raw rows of N.
        for(auto u: {std::array<int,2>{1,0},{0,1},{1,-1},{1,1}}){
            Range c=range_add({double(u[0]),double(u[0])},range_scale(u[1],h));
            double length=higher(higher(g[0].h*square(c).h)+higher(g[1].h*(u[1]*u[1])));
            double value=lower(1.-higher(higher(length*m)/area.l));
            if(value<=0.)continue;
            double fl=std::max(0.,lower(std::sqrt(value)));
            Range phase=range_sub(range_mul(c,z[1]),range_scale(u[1],z[0])),good;
            if(!push_circle(phase,fl,good))return false;
            // Any nonzero binary second coefficient has modulus one. Tighten individual raw entries.
            if(u[1]){
                Range res=range_scale(u[1],range_sub(range_mul(c,z[1]),good));
                for(int j=0;j<3;j++)if(v[j]){
                    Range rem{};
                    for(int k=0;k<3;k++)if(k!=j&&v[k])rem=range_add(rem,range_scale(v[k],R(idx[0][2+k])));
                    if(!update_range(b,idx[0][2+j],range_scale(v[j],range_sub(res,rem))))return false;
                }
            }else{
                for(int j=0;j<3;j++)if(v[j]){
                    Range rem{};
                    for(int k=0;k<3;k++)if(k!=j&&v[k])rem=range_add(rem,range_scale(v[k],R(idx[1][2+k])));
                    if(!update_range(b,idx[1][2+j],range_scale(v[j],range_sub(good,rem))))return false;
                }
            }
        }
        // All lifts (n,v) have squared norm >= a; choose each of the two nearest second lifts.
        if(m<a){
            int k0=static_cast<int>(std::floor(z[1].l-.5)),k1=static_cast<int>(std::ceil(z[1].h+.5));
            for(int k=k0;k<=k1;k++){
                Range t=range_sub(z[1],{double(k),double(k)});
                // The first binary row after the integral second lift loses h*k.
                Range y=range_sub(z[0],range_scale(k,h));
                double e=higher(higher(g[0].h*square(circle_range(y)).h)+higher(g[1].h*square(t).h));
                if(higher(m+e)<a)return false;
            }
        }
    }
    return true;
}
