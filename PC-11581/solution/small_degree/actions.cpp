// All character-equivalent transitive actions on at most 31 sheets,
// reconstructed from the orbits of subsets of the original sheets.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <functional>
#include <unordered_map>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Perm=vector<int>;
using Action=vector<Perm>;
using Mask=uint32_t;
using Table=array<array<Mask,256>,4>;
using Count=map<string,int>;

int paired_orbits(const Action& a,const Action& b){
    const int n=a.front().size(),m=b.front().size();
    vector<bool> seen(n*m);int count=0;
    for(int z=0;z<n*m;z++)if(!seen[z]){
        ++count;seen[z]=true;vector<int> orbit{z};
        for(size_t j=0;j<orbit.size();j++){
            int x=orbit[j]/m,y=orbit[j]%m;
            for(size_t c=0;c<a.size();c++){
                int v=a[c][x]*m+b[c][y];
                if(!seen[v]){seen[v]=true;orbit.push_back(v);}
            }
        }
    }
    return count;
}
string key(const Action& a){
    const int n=a.front().size();string best;
    for(int root=0;root<n;root++){
        vector<int> label(n,-1),orbit{root};label[root]=0;string code;
        for(size_t j=0;j<orbit.size();j++)for(const auto& g:a){
            int x=g[orbit[j]];
            if(label[x]<0){label[x]=orbit.size();orbit.push_back(x);}
            code.push_back(char(label[x]));
        }
        if(orbit.size()!=size_t(n))throw logic_error("intransitive input");
        if(root==0||code<best)best=std::move(code);
    }
    return best;
}
bool prime(int h){
    if(h<2)return false;
    for(int p=2;p*p<=h;p++)if(h%p==0)return false;
    return true;
}
bool special_prime(int h){
    if(h==11)return true;
    for(int q=2;1+q+q*q<=h;q++)
        for(int v=1+q+q*q;v<=h;v=1+q*v)if(h==v)return true;
    return false;
}
bool solitary(const Perm& p){
    const int n=p.size();vector<bool> seen(n);vector<int> lens;
    for(int i=0;i<n;i++)if(!seen[i]){
        int j=i,len=0;do{seen[j]=true;j=p[j];++len;}while(j!=i);
        lens.push_back(len);
    }
    if(count(lens.begin(),lens.end(),1)==1&&
       all_of(lens.begin(),lens.end(),[](int v){return v<=2;}))return true;
    for(size_t i=0;i<lens.size();i++){
        int h=lens[i];if(h==1)continue;
        bool other=true;
        for(size_t j=0;j<lens.size();j++)if(i!=j&&gcd(h,lens[j])!=1){other=false;break;}
        if(other&&(gcd(h,n)==1||(prime(h)&&!special_prime(h))))return true;
    }
    return false;
}
bool quick_solitary(const Action& g){
    for(const auto& a:g)if(solitary(a))return true;
    const int n=g[0].size();Perm p(n);iota(p.begin(),p.end(),0);
    uint32_t state=11581;
    for(int i=0;i<192;i++){
        state=1664525u*state+1013904223u;
        const auto& a=g[(state>>10)%g.size()];
        for(int& x:p)x=a[x];
        if(solitary(p))return true;
    }
    return false;
}
Mask subset_image(Mask z,const Table& t){
    return t[0][z&255]|t[1][(z>>8)&255]|t[2][(z>>16)&255]|t[3][z>>24];
}
vector<Action> subset_actions(const Action& g,int rank){
    const int n=g.front().size(),limit=(n-2*(rank-2))/2;
    vector<Table> tab(g.size());
    for(size_t c=0;c<g.size();c++)for(int part=0;part<4;part++){
        auto& row=tab[c][part];row[0]=0;
        for(int u=1;u<256;u++){
            int i=part*8+__builtin_ctz(unsigned(u));
            row[u]=row[u&(u-1)]|(i<n?(Mask(1)<<g[c][i]):0);
        }
    }
    vector<Action> answer;set<string> keys;
    if(n>=27){
        // A character mate has a conjugate stabilizer containing this
        // particular element, since it fixes at least one original symbol.
        // Each orbit of that conjugate is a union of its vector cycles.
        Perm p(n);iota(p.begin(),p.end(),0);
        vector<Mask> witness;for(int i=0;i<n;i++)witness.push_back(Mask(1)<<i);
        uint32_t state=39671;
        for(int j=0;j<250;j++){
            state=uint32_t(1103515245)*state+12345;
            const auto& w=g[(state>>12)%g.size()];
            bool fixed=false;
            for(int i=0;i<n;i++){p[i]=w[p[i]];fixed|=(p[i]==i);}
            if(!fixed)continue;
            vector<Mask> cyc;Mask done=0;
            for(int i=0;i<n;i++)if(!(done>>i&1)){
                Mask bit=0;int v=i;do{bit|=Mask(1)<<v;v=p[v];}while(v!=i);
                done|=bit;cyc.push_back(bit);
            }
            if(cyc.size()<witness.size())witness=std::move(cyc);
        }
        vector<Mask> orbit;set<Mask> inspected;
        auto visit=[&](Mask root,int k){
            if(inspected.count(root))return;
            orbit={root};unordered_map<Mask,int> ids{{root,0}};
            Action a(g.size());
            for(size_t j=0;j<orbit.size()&&orbit.size()<=size_t(n);j++){
                for(size_t c=0;c<g.size();c++){
                    Mask v=subset_image(orbit[j],tab[c]);
                    auto [it,added]=ids.emplace(v,int(orbit.size()));
                    if(added)orbit.push_back(v);
                    a[c].push_back(it->second);
                }
            }
            inspected.insert(orbit.begin(),orbit.end());
            int d=orbit.size();
            if(d>1&&d<=n&&n%d==0&&(d*k)%n==0&&keys.insert(key(a)).second)
                answer.push_back(std::move(a));
        };
        function<void(size_t,Mask,int)> unions=[&](size_t i,Mask z,int k){
            if(i==witness.size()){if(k>=2)visit(z,k);return;}
            unions(i+1,z,k);
            int m=k+__builtin_popcount(witness[i]);
            if(m<=limit)unions(i+1,z|witness[i],m);
        };
        unions(0,0,0);return answer;
    }
    const Mask end=Mask(1)<<n;
    vector<uint64_t> seen((size_t(end)+63)/64);
    auto add=[&](Mask z){
        uint64_t bit=uint64_t(1)<<(z%64);auto& word=seen[z/64];
        if(word&bit)return false;
        word|=bit;return true;
    };
    vector<Mask> orbit;
    for(int k=2;k<=limit;k++){
        for(Mask root=(Mask(1)<<k)-1;root<end;){
            if(add(root)){
                orbit.clear();orbit.push_back(root);
                for(size_t j=0;j<orbit.size();j++)for(const auto& t:tab){
                    Mask v=subset_image(orbit[j],t);
                    if(add(v))orbit.push_back(v);
                }
                int d=orbit.size();
                // Only an orbit of a stabilizer is needed. Transitivity on
                // flags implies that the replication number d*k/n is integral.
                if(d>1&&d<=n&&n%d==0&&d*k%n==0){
                    sort(orbit.begin(),orbit.end());
                    Action a(g.size(),Perm(d));
                    for(size_t c=0;c<g.size();c++)for(int j=0;j<d;j++){
                        Mask z=subset_image(orbit[j],tab[c]);
                        auto it=lower_bound(orbit.begin(),orbit.end(),z);
                        if(it==orbit.end()||*it!=z)throw logic_error("orbit");
                        a[c][j]=it-orbit.begin();
                    }
                    if(keys.insert(key(a)).second)answer.push_back(std::move(a));
                }
            }
            Mask low=root&-root,next=root+low;
            root=next+((next^root)/low>>2);
        }
    }
    return answer;
}
vector<Action> products(const Action& x,const Action& y,int n){
    const int a=x[0].size(),b=y[0].size();
    vector<bool> seen(a*b);vector<Action> out;
    for(int root=0;root<a*b;root++)if(!seen[root]){
        seen[root]=true;vector<int> orbit{root};vector<int> where(a*b,-1);where[root]=0;
        for(size_t j=0;j<orbit.size();j++){
            int u=orbit[j]/b,v=orbit[j]%b;
            for(size_t c=0;c<x.size();c++){
                int w=x[c][u]*b+y[c][v];
                if(!seen[w]){seen[w]=true;where[w]=orbit.size();orbit.push_back(w);}
            }
        }
        int d=orbit.size();
        if(d<=a||d<=b||n%d)continue;
        Action z(x.size(),Perm(d));
        for(size_t c=0;c<z.size();c++)for(int j=0;j<d;j++)
            z[c][j]=where[x[c][orbit[j]/b]*b+y[c][orbit[j]%b]];
        out.push_back(std::move(z));
    }
    return out;
}
vector<Action> mates(const Action& g,Count& counts){
    const int n=g[0].size(),r=paired_orbits(g,g);
    vector<Action> equal{g};
    if(2*r>n){counts["rank"]++;return equal;}
    if(quick_solitary(g)){counts["cycle"]++;return equal;}
    counts["subset_search"]++;
    auto initial=subset_actions(g,r);
    vector<Action> all;set<string> have{key(g)};
    auto admit=[&](const Action& a){
        if(!have.insert(key(a)).second)return;
        if(int(a[0].size())==n){
            if(r+paired_orbits(a,a)==2*paired_orbits(g,a))equal.push_back(a);
        }else all.push_back(a);
    };
    for(const auto& a:initial)admit(a);
    for(size_t j=0;j<all.size();j++)for(const auto& a:initial){
        if(a[0].size()==size_t(n))continue;
        auto next=products(all[j],a,n);
        for(const auto& b:next)admit(b);
    }
    return equal;
}
int main(int argc,char** argv){
    if(argc<3||argc>5)return 2;
    ifstream in(argv[1]);ofstream out(argv[2]);
    if(!in||!out)throw runtime_error("input or output missing");
    const int lower=argc==5?stoi(argv[3]):1,upper=argc==5?stoi(argv[4]):100000000;
    int n,id,ng;string size;Count stages,hist;unsigned total=0;
    while(in>>n>>id>>size>>ng){
        if(n>31||ng<1)throw runtime_error("model range");
        Action g(ng,Perm(n));for(auto& row:g)for(int& v:row){in>>v;if(!in||v<0||v>=n)throw runtime_error("truncated group");}
        if(id<lower||id>upper)continue;
        auto eq=mates(g,stages);hist[to_string(eq.size())]++;total++;
        if(eq.size()>=2){
            out<<id<<" "<<size<<" "<<eq.size()<<" "<<ng<<" "<<n<<"\n";
            for(const auto& a:eq)for(const auto& row:a){
                for(int v:row)out<<v<<" ";
                out<<"\n";
            }
        }
    }
    cout<<"groups "<<total;for(auto [k,v]:stages)cout<<" "<<k<<" "<<v;
    cout<<" multiplicities";for(auto [k,v]:hist)cout<<" "<<k<<"="<<v;cout<<endl;
}
