// Candidate plane and complementary three-section tests in the least-plane chart.
#include <set>
#include <numeric>
struct WedgeBank {
    using Small=std::array<int,10>;
    struct Step {int n,from,to,sign;};
    std::array<std::array<int,10>,2> masks{};
    std::array<std::vector<Step>,2> steps;
    std::array<std::vector<Small>,2> charges;
    WedgeBank(){
        const std::array<int,10> pair{{3,5,9,17,6,10,18,12,20,24}};
        masks[0]=pair;for(int k=0;k<10;k++)masks[1][k]=31^pair[k];
        for(int o=0;o<2;o++){
            int index[32]{};
            for(int i=0;i<10;i++)index[masks[o][i]]=i;
            int n=0;
            for(int i=0;i<5;i++)for(int j=i+1;j<5;j++,n++){
                for(int k=0;k<10;k++){
                    const int m=masks[o][k];if(!(m&(1<<i)) || (m&(1<<j)))continue;
                    int sign=1;for(int h=i+1;h<j;h++)if(m&(1<<h))sign=-sign;
                    steps[o].push_back({5+n,index[m^(1<<i)^(1<<j)],k,sign});
                }
            }
            assert(steps[o].size()==30);
        }
        std::vector<std::array<int,5>> vectors;
        for(int v=0;v<243;v++){
            std::array<int,5> z{};int t=v,first=0;
            for(int i=0;i<5;i++){z[i]=t%3-1;t/=3;if(first==0)first=z[i];}
            if(first==1)vectors.push_back(z);
        }
        std::set<Small> plane;
        for(auto a:vectors)for(auto b:vectors){
            Small z{};int g=0,first=0,k=0;
            for(int i=0;i<5;i++)for(int j=i+1;j<5;j++,k++){
                z[k]=a[i]*b[j]-a[j]*b[i];g=std::gcd(g,std::abs(z[k]));if(!first)first=z[k];
            }
            if(!g)continue;
            int norm=0;
            for(int& x:z){x=x/g*(first>0?1:-1);norm+=x*x;}
            if(norm<=4)plane.insert(z);
        }
        for(auto z:plane){
            charges[0].push_back(z);
            int k=0;
            for(int i=0;i<5;i++)for(int j=i+1;j<5;j++,k++)if((i+j-1)%2)z[k]=-z[k];
            charges[1].push_back(z);
        }
    }
};
struct WedgeSweep {
    Box& b;
    const WedgeBank& bank;
    using Small=WedgeBank::Small;
    struct Candidate {int side,id;double value;};
    WedgeSweep(Box& b):b(b),bank(storage()){}
    static const WedgeBank& storage(){static const WedgeBank bank;return bank;}
    static double ratio(const Box& b,int mask,int omit,bool upper){
        double x=1.;
        for(int j=0;j<5;j++)if(j!=omit){
            int e=((mask>>j)&1)-int(j<2);
            if(e>0)x=upper?higher(x*b.h[j]):lower(x*b.l[j]);
            if(e<0)x=upper?higher(x/b.l[j]):lower(x/b.h[j]);
        }
        return x;
    }
    static std::array<Range,10> transformed(const WedgeBank& bank,int o,const Small& z,const Box& b){
        std::array<Range,10> y;
        for(int j=0;j<10;j++)y[j]={double(z[j]),double(z[j])};
        for(auto m:bank.steps[o]){
            auto t=y[m.from];
            if(t.l==0.&&t.h==0.)continue;
            Range w{b.l[m.n],b.h[m.n]};
            if(m.sign<0)w={-w.h,-w.l};
            y[m.to]=range_add(y[m.to],range_mul(w,t));
        }
        for(auto& t:y)t=square(t);
        return y;
    }
    static double upper(const WedgeBank& bank,int o,const Small& z,const Box& b,const double* factors){
        auto y=transformed(bank,o,z,b);
        double sum=0.;
        for(int j=0;j<10;j++)sum=higher(sum+higher(factors[j]*y[j].h));
        return sum;
    }
    std::vector<Candidate> near(int take)const{
        std::vector<Candidate> list;list.reserve(2*bank.charges[0].size());
        Coord center{};
        for(int j=0;j<15;j++)center[j]=(b.l[j]+b.h[j])/2;
        for(int o=0;o<2;o++){
            std::array<std::array<double,10>,10> kernel{};
            double weight[10]{};
            for(int k=0;k<10;k++){
                kernel[k][k]=1.;
                weight[k]=1./(center[0]*center[1]);
                for(int j=0;j<5;j++)if(bank.masks[o][k]&(1<<j))weight[k]*=center[j];
            }
            for(auto m:bank.steps[o]){
                for(int j=0;j<10;j++)kernel[m.to][j]+=m.sign*center[m.n]*kernel[m.from][j];
            }
            std::array<std::array<double,10>,10> gram{};
            for(int i=0;i<10;i++)for(int j=0;j<=i;j++)for(int k=0;k<10;k++)
                gram[i][j]+=weight[k]*kernel[k][i]*kernel[k][j]*(i==j?1:2);
            for(int k=0;k<int(bank.charges[o].size());k++){
                const auto& z=bank.charges[o][k];double value=0.;
                for(int i=0;i<10;i++)if(z[i]){
                    value+=gram[i][i]*z[i]*z[i];
                    for(int j=0;j<i;j++)if(z[j])value+=gram[i][j]*z[i]*z[j];
                }
                if(value<1.25 && !(o==0&&z[0]&&std::count(z.begin(),z.end(),0)==9))
                    list.push_back({o,k,value});
            }
        }
        if(int(list.size())>take){
            std::nth_element(list.begin(),list.begin()+take,list.end(),[](auto a,auto b){return a.value<b.value;});
            list.resize(take);
        }
        std::sort(list.begin(),list.end(),[](auto a,auto b){return a.value<b.value;});
        return list;
    }
    bool narrow(const Candidate& row,int ncuts,bool split_shears){
        int o=row.side;const Small& z=bank.charges[o][row.id];
        auto y=transformed(bank,o,z,b);
        double f[10],q[10];
        double total=0.;
        for(int j=0;j<10;j++){
            f[j]=ratio(b,bank.masks[o][j],-1,true);
            q[j]=higher(f[j]*y[j].h);total=higher(total+q[j]);
        }
        if(total<1.)return false;
        // The unmarked pivots appear with powers zero or one, the first two with zero or minus one.
        for(int i=0;i<5;i++){
            double fixed=0.,changed=0.;
            for(int j=0;j<10;j++){
                int mask=bank.masks[o][j];
                if(((mask>>i)&1)==int(i<2)){fixed=higher(fixed+q[j]);continue;}
                changed=higher(changed+higher(y[j].h*ratio(b,mask,i,true)));
            }
            double delta=lower(1.-fixed);
            if(delta<=0.)continue;
            if(changed<=0.)return false;
            if(i<2)b.h[i]=std::min(b.h[i],higher(changed/delta));
            else b.l[i]=std::max(b.l[i],lower(delta/changed));
            if(b.l[i]>b.h[i])return false;
        }
        if(!split_shears||row.value>1.08||total>1.72)return true;
        for(int i=5;i<15;i++){
            if(b.h[i]-b.l[i]<.006)continue;
            const double l=b.l[i],h=b.h[i];
            for(int n=0;n<2;n++){
                double a=l,c=h;
                bool clipped=false;
                for(int k=0;k<ncuts;k++){
                    double mid=(a+c)/2;
                    Box test=b;
                    if(n==0)test.h[i]=mid;
                    else test.l[i]=mid;
                    if(test.l[i]>test.h[i])break;
                    const bool empty=upper(bank,o,z,test,f)<1.;
                    if(empty){
                        clipped=true;
                        if(n==0){a=mid;b.l[i]=std::max(b.l[i],mid);}
                        else{c=mid;b.h[i]=std::min(b.h[i],mid);}
                    }else{
                        if(n==0)c=mid;else a=mid;
                        if(k>=1&&!clipped)break;
                    }
                }
                if(b.l[i]>b.h[i])return false;
            }
        }
        return true;
    }
    bool possible(int take=16,int cuts=3){
        for(auto v:near(take))if(!narrow(v,cuts,cuts>0))return false;
        return true;
    }
};
