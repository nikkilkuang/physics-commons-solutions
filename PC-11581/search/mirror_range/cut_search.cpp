// Exhaust hitting sets for explicit proper-subgroup complements. A generating
// set must hit each complement, while its tile crossings obey parity constraints.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int W=7;
struct Bits{
    array<uint64_t,W> a{};
    void set(int x){a[x/64]|=uint64_t(1)<<(x%64);}
    void erase(int x){a[x/64]&=~(uint64_t(1)<<(x%64));}
    bool has(int x) const{return (a[x/64]>>(x%64))&1;}
    Bits operator&(const Bits&b)const{Bits v;for(int i=0;i<W;i++)v.a[i]=a[i]&b.a[i];return v;}
    int count()const{int n=0;for(auto x:a)n+=__builtin_popcountll(x);return n;}
    int take(){for(int i=0;i<W;i++)if(a[i]){int j=__builtin_ctzll(a[i]);a[i]&=a[i]-1;return i*64+j;}return -1;}
};
struct Equation{uint8_t x,y,delta;};
struct Parities{
    array<uint8_t,216> parent{},parity{};
    Parities(){iota(parent.begin(),parent.end(),0);}
    pair<int,int> root(int x)const{
        int p=0;while(parent[x]!=x){p^=parity[x];x=parent[x];}return {x,p};
    }
    bool append(const Equation& e){
        auto a=root(e.x),b=root(e.y);
        int rel=a.second^b.second^e.delta;
        if(a.first==b.first)return !rel;
        parent[a.first]=b.first;parity[a.first]=rel;return true;
    }
};
using Perm=vector<int>;
struct Run {
    int n,m,t,central;
    vector<vector<Perm>> inv;
    vector<Bits> clauses,compatible;
    vector<int> weight;
    vector<vector<Equation>> eq;
    uint64_t calls=0,ends=0,parity_rejects=0;
    explicit Run(istream& f){
        int groups;f>>n>>m>>t>>central>>groups;
        assert(n<=36&&m<=64*W&&groups<64&&t>=3);
        inv.assign(t,vector<Perm>(m,Perm(n)));
        for(auto& a:inv)for(auto& u:a)for(int& x:u){f>>x;assert(x>=0&&x<n);}
        clauses.resize(groups);
        for(auto& c:clauses){int k;f>>k;while(k--){int j;f>>j;c.set(j);}}
        assert(f);weight.resize(m);
        for(int j=0;j<m;j++)for(int x=0;x<n;x++)weight[j]+=(inv[0][j][x]>x);
    }
    void visit(Bits available,uint64_t unhit,Parities state,int edges,int free){
        calls++;
        if(!unhit){ends++;return;}
        for(int j=0;j<m;j++)if(available.has(j)&&(edges+weight[j]>2*n-4||(free==2&&weight[j]*2==n)))available.erase(j);
        int best=m+1;Bits choices;
        for(uint64_t h=unhit;h;h&=h-1){
            int k=__builtin_ctzll(h);Bits v=available&clauses[k];int c=v.count();
            if(!c)return;
            if(c<best){choices=v;best=c;}
        }
        for(int j=choices.take();j>=0;j=choices.take()){
            available.erase(j);
            Parities p=state;bool ok=true;
            for(const auto& e:eq[j])if(!p.append(e)){ok=false;break;}
            if(!ok){parity_rejects++;continue;}
            uint64_t todo=unhit;
            for(uint64_t h=unhit;h;h&=h-1){int k=__builtin_ctzll(h);if(clauses[k].has(j))todo&=~(uint64_t(1)<<k);}
            visit(available&compatible[j],todo,p,edges+weight[j],free+(weight[j]*2==n));
        }
    }
    void triple(array<int,3> cols){
        compatible.assign(m,Bits());eq.assign(m,{});Parities initial;
        for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
            bool ok=true;for(int h:cols)for(int x=0;x<n;x++)if(inv[h][i][x]!=x&&inv[h][i][x]==inv[h][j][x]){ok=false;break;}
            if(ok){compatible[i].set(j);compatible[j].set(i);}
        }
        for(int k=0;k<3;k++){
            int h=cols[k],off=2*n*k;
            if(central>=0)for(int x=0;x<n;x++){
                int y=inv[h][central][x];assert(y!=x);
                if(x<y)for(int d:{0,n})assert(initial.append({uint8_t(off+x+d),uint8_t(off+y+d),1}));
            }
            for(int j=0;j<m;j++)for(int x=0;x<n;x++){
                int y=inv[h][j][x];if(x>=y)continue;
                eq[j].push_back({uint8_t(off+x),uint8_t(off+y),1});
                if(central>=0&&inv[h][central][x]!=y)eq[j].push_back({uint8_t(off+n+x),uint8_t(off+n+y),0});
            }
        }
        Bits a;for(int j=0;j<m;j++)a.set(j);
        calls=ends=parity_rejects=0;
        visit(a,(uint64_t(1)<<clauses.size())-1,initial,0,0);
        cout<<"triple "<<cols[0]<<" "<<cols[1]<<" "<<cols[2]<<" nodes "<<calls<<" parity "<<parity_rejects<<" ends "<<ends<<endl;
    }
};
int main(int argc,char**argv){
    assert(argc==2);ifstream f(argv[1]);Run r(f);
    for(int i=0;i<r.t;i++)for(int j=i+1;j<r.t;j++)for(int k=j+1;k<r.t;k++)r.triple({i,j,k});
}
