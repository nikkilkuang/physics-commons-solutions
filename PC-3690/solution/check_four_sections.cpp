// Exact fixed-point replay of the binary-plane boxes used for the two linked four-sections.
// Compile with g++ -O3 -std=c++17. Arguments give two outward input integers
// for the lower area and target distance, each in millionths.
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <vector>

using Z = int64_t;
using W = __int128_t;
constexpr Z unit=Z(1)<<32;
Z lower_div(W n,W d) {
    assert(d>0);
    W t=n/d-(n%d<0);
    assert(t>-(W(1)<<59) && t<(W(1)<<59));
    return Z(t);
}
Z upper_div(W n,W d) {return -lower_div(-n,d);}
Z root(W n) {
    assert(n>=0);
    Z r=Z(std::sqrt((long double)n));
    while(W(r)*r>n)--r;
    while(W(r+1)*(r+1)<=n)++r;
    return r;
}
struct I {
    Z l,h;
    I():l(0),h(0) {}
    I(Z left,Z right):l(left),h(right) {
        assert(left>-(Z(1)<<47) && left<(Z(1)<<47));
        assert(right>-(Z(1)<<47) && right<(Z(1)<<47));
    }
};
I integer(int a) {return {a*unit,a*unit};}
I rat(Z a,Z b) {return {lower_div(W(a)*unit,b),upper_div(W(a)*unit,b)};}
I operator+(I x,I y) {return {x.l+y.l,x.h+y.h};}
I operator-(I x,I y) {return {x.l-y.h,x.h-y.l};}
I operator*(I x,I y) {
    W a=W(x.l)*y.l,b=W(x.l)*y.h,c=W(x.h)*y.l,d=W(x.h)*y.h;
    return {lower_div(std::min({a,b,c,d}),unit),upper_div(std::max({a,b,c,d}),unit)};
}
I operator/(I x,I y) {
    assert(y.l>0);
    return x*I{lower_div(W(unit)*unit,y.h),upper_div(W(unit)*unit,y.l)};
}
I square(I a) {
    W l=W(a.l)*a.l,h=W(a.h)*a.h;
    return {a.l<=0 && a.h>=0?0:lower_div(std::min(l,h),unit),upper_div(std::max(l,h),unit)};
}
I sqroot(I a) {
    assert(a.h>=0);
    Z h=root(W(a.h)*unit);return {root(W(std::max(Z(0),a.l))*unit),h+(W(h)*h<W(a.h)*unit)};
}
bool shrink(I& a,I b) {
    a.l=std::max(a.l,b.l);a.h=std::min(a.h,b.h);return a.l<=a.h;
}
using Box=std::array<I,8>;
using Shear=std::array<I,4>;
const I half=rat(1,2),one=integer(1),zero=integer(0),peak=sqroot(rat(3,2)),kpeak=sqroot(rat(4,3));
I lower_area,radius;
const int row[4][2]={{1,0},{0,1},{1,1},{1,-1}};
I length(I k,I x,int a,int b) {
    return k*square(integer(a)+x*integer(b))+rat(b*b,1)/k;
}
int crop(Box& a) {
    I req=rat(3,4)*square(lower_area);
    for(int j=0;j<2;++j) {
        a[j].l=std::max(a[j].l,(req/a[1-j]).l);
        if(a[j].l>a[j].h)return 1;
        I slope=one-one/square(a[j]);I& x=a[j+2];
        if(slope.l>0)x.l=std::max(x.l,sqroot(slope).l);
        if(x.l>x.h)return 1;
        a[j].h=std::min(a[j].h,(one/sqroot(one-square(x))).h);
        if(a[j].l>a[j].h)return 1;
    }
    Z d[4][4];
    for(int j=0;j<4;++j)for(int k=0;k<4;++k){
        I u=length(a[0],a[2],row[j][0],row[j][1]),v=length(a[1],a[3],row[k][0],row[k][1]);
        I z=one-u*v/square(lower_area);
        d[j][k]=root(W(unit)*std::max(Z(0),z.l));
        if(2*d[j][k]>unit)return 2;
    }
    for(int j=0;j<4;++j){
        if(d[j][0]+d[j][1]+std::max(d[j][2],d[j][3])>unit)return 3;
        if(d[0][j]+d[1][j]+std::max(d[2][j],d[3][j])>unit)return 3;
    }
    for(int pass=0;pass<3;++pass)for(int k=0;k<4;++k)for(int j=0;j<4;++j){
        const Z dist=d[j][k];if(!dist)continue;
        I total=zero;int c[4];
        for(int t=0;t<4;++t) {
            c[t]=(t<2?-row[j][1]:row[j][0])*row[k][t%2];
            if(c[t])total=total+(c[t]>0?a[4+t]:zero-a[4+t]);
        }
        const Z m=upper_div(total.l+dist-unit,unit),n=lower_div(total.h-dist,unit);
        if(m>n)return 4;
        I clipped={std::max(total.l,m*unit+dist),std::min(total.h,(n+1)*unit-dist)};
        if(clipped.l>clipped.h)return 4;
        for(int t=0;t<4;++t)if(c[t]){
            I others=zero;
            for(int s=0;s<4;++s)if(s!=t && c[s])others=others+(c[s]>0?a[4+s]:zero-a[4+s]);
            I z=clipped-others;
            if(!shrink(a[4+t],c[t]>0?z:zero-z))return 4;
        }
    }
    return 0;
}
I trace2(I k,I x,I l,I y,const Shear& a) {
    // Right column of Delta times the inverse binary-frame shear in this 2+2 chart.
    I b=a[1]-y*a[0],d=a[3]-y*a[2];
    return (k*square(a[0]+x*a[2])+square(a[2])/k)/l
           +l*(k*square(b+x*d)+square(d)/k);
}
I shape(I k,I x) {
    return square(k-kpeak)/(k*kpeak)+(k*kpeak)*square(x-half);
}
int finish(const Box& a) {
    I areas={lower_area.l,peak.h};
    const I diff=square(areas-peak)/(areas*peak);
    const I base=integer(4)*diff+(integer(2)+diff)*(shape(a[0],a[2])+shape(a[1],a[3]));
    for(int sg:{1,-1}) {
        Shear z;
        for(int i=0;i<4;++i) {
            I y=a[4+i]-rat((i%2==0?1:-1)*sg,3);
            // Any integral translate is permissible here.
            Z m=lower_div(W(y.l)+y.h+unit,2*unit);
            z[i]=y-integer(int(m));
        }
        I s=trace2(a[0],a[2],kpeak,half,z)+trace2(kpeak,half,a[1],a[3],z);
        if((base+areas*peak*s).h<square(radius).l)return 5;
    }
    // Test projections of index one by exact squared exterior lengths. All
    // terms below are positive and the marked area is at least lower_area.
    for(int i=0;i<81;++i) {
        Shear z;int t=i;bool use=true;
        for(int j=0;j<4;++j) {
            z[j]=a[4+j]+integer(t%3-1);t/=3;
            if(z[j].l>unit || z[j].h< -unit){use=false;break;}
        }
        if(!use)continue;
        I minor=z[0]*z[3]-z[1]*z[2];
        I ratio=(one/square(lower_area)+trace2(a[0],a[2],a[1],a[3],z))/square(lower_area)+square(minor);
        if(ratio.h<unit)return 6;
    }
    return 0;
}
struct Cell {Box b;int depth;};
int main(int argc,char** argv) {
    assert(argc==3);
    lower_area=rat(std::atoll(argv[1]),1000000);radius=rat(std::atoll(argv[2]),1000000);
    std::vector<Cell> stack;
    Box domain={I{unit*7/8,kpeak.h},I{unit*7/8,kpeak.h},I{0,unit/2},I{0,unit/2},
                I{0,unit/2},I{-unit/2,unit/2},I{-unit/2,unit/2},I{-unit/2,unit/2}};
    assert((rat(3,4)*square(lower_area)/kpeak).l>domain[0].l);
    stack.push_back({domain,0});
    Z hits[7]={},nodes=0;int depth=0;
    const int weights[8]={25,26,16,17,16,15,14,15};
    while(!stack.empty()) {
        Cell cur=stack.back();stack.pop_back();++nodes;depth=std::max(depth,cur.depth);
        int k=crop(cur.b);if(!k)k=finish(cur.b);
        if(k){++hits[k];continue;}
        int j=0;Z w=-1;
        for(int h=0;h<8;++h) {
            Z z=weights[h]*(cur.b[h].h-cur.b[h].l);
            if(z>w){j=h;w=z;}
        }
        if(cur.depth>=125 || nodes>50000000 || cur.b[j].h-cur.b[j].l<2) {
            std::cerr<<"Open node after "<<nodes<<" visits at depth "<<cur.depth<<"\n";
            return 1;
        }
        Z mid=lower_div(W(cur.b[j].l)+cur.b[j].h,2);
        Cell v=cur;v.depth++;cur.depth++;
        v.b[j].l=mid;cur.b[j].h=mid;
        stack.push_back(cur);stack.push_back(v);
    }
    Z leaves=0;for(Z x:hits)leaves+=x;assert(nodes==2*leaves-1);
    std::cout<<"{\"area_millionths\":"<<argv[1]<<",\"radius_millionths\":"<<argv[2]
             <<",\"nodes\":"<<nodes<<",\"leaves\":"<<leaves<<",\"depth\":"<<depth<<",\"counts\":[";
    for(int j=1;j<=6;++j)std::cout<<(j>1?",":"")<<hits[j];std::cout<<"]}\n";
}
