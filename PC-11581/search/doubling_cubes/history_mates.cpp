// Classify sampled or certified physical histories. The diagram at a terminal
// vertex x flips bit i iff its lower bits belong to that wall's supporting face.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Step=uint32_t;
using Row=vector<uint16_t>;
using Action=vector<Row>;
struct Model{vector<Step> hist;vector<int> colors;Action action;int rank=-1;};
struct Bucket{vector<vector<Model>> classes;};
int depth,n,base;
map<int,int64_t> multiplicity;
uint64_t histories=0,orders=0,distinct=0,comparisons=0,exact=0;
unordered_map<uint64_t,Bucket> census;
uint64_t mix(uint64_t a,uint64_t b){return (a^b)*1099511628211ULL;}
Action draw(const vector<Step>& hist){
    vector<int> colors,ones,places;
    int k=0;
    for(int j=0;j<depth;j++){
        int v=hist[j]%base,c=hist[j]/base,mask=0,pat=0;
        k=max(k,c+1);colors.push_back(c);
        for(int b=0;b<j;b++,v/=3)if(v%3!=2){mask|=1<<b;pat|=(v%3)<<b;}
        assert(v==0);ones.push_back(pat);places.push_back(mask);
    }
    Action g(k,Row(n));
    for(auto& row:g)iota(row.begin(),row.end(),0);
    for(int x=0;x<n;x++)for(int j=0;j<depth;j++)if((x&places[j])==ones[j]){
        auto& y=g[colors[j]][x];assert(y==x);y=x^(1<<j);
    }
    return g;
}
vector<int> periods(const Row& p,const Row&q){
    int d=__builtin_ctz(n)+1;
    vector<int> count(d+1);vector<bool> seen(n,false);
    for(int x=0;x<n;x++)if(!seen[x]){
        int length=0,y=x;
        do{assert(!seen[y]);seen[y]=true;length++;y=p[q[y]];}while(y!=x);
        assert((length&(length-1))==0);
        count[__builtin_ctz(length)]++;
    }
    return count;
}
int orbit_number(const Action& g,const Action& f){
    const int k=g.size();vector<bool> seen(n*n);
    vector<int> q(n*n);int groups=0;
    for(int x=0;x<n*n;x++)if(!seen[x]){
        groups++;q[0]=x;seen[x]=true;int size=1;
        for(int i=0;i<size;i++){
            int row=q[i]/n,col=q[i]%n;
            for(int j=0;j<k;j++){
                int v=g[j][row]*n+f[j][col];
                if(!seen[v]){seen[v]=true;q[size++]=v;}
            }
        }
    }
    return groups;
}
int vertex_type(const Action&a,int x){
    int mask=0;for(const Row& p:a)mask=2*mask+(p[x]==x);return mask;
}
bool isomorphic(const Action& a,const Action& b){
    const int k=a.size();
    if(k!=(int)b.size())return false;
    vector<int> types(1<<k),tx(n),ty(n),image(n),q(n);
    for(int x=0;x<n;x++){tx[x]=vertex_type(a,x);ty[x]=vertex_type(b,x);types[tx[x]]++;}
    int first=0;
    for(int x=1;x<n;x++)if(types[tx[x]]<types[tx[first]])first=x;
    for(int root=0;root<n;root++)if(ty[root]==tx[first]){
        fill(image.begin(),image.end(),-1);q[0]=first;image[first]=root;
        int size=1;bool good=true;
        for(int i=0;i<size&&good;i++){
            int x=q[i],z=image[x];
            for(int j=0;j<k;j++){
                int u=a[j][x],v=b[j][z];
                if(tx[u]!=ty[v]){good=false;break;}
                if(image[u]<0){image[u]=v;q[size++]=u;}
                else if(image[u]!=v){good=false;break;}
            }
        }
        if(good){assert(size==n);return true;}
    }
    return false;
}
uint64_t fingerprint(const Action& g){
    const int k=g.size();
    uint64_t h=mix(1469598103934665603ULL,k);
    for(int i=0;i<k;i++){
        int fixed=0;for(int x=0;x<n;x++)fixed+=g[i][x]==x;
        h=mix(h,fixed);
        for(int j=0;j<i;j++)for(int v:periods(g[j],g[i]))h=mix(h,v);
    }
    // Cycle data of a deterministic sequence of longer color products.
    uint32_t u=2312573;
    Row temp(n);vector<bool> seen(n);
    for(int t=0;t<18;t++){
        iota(temp.begin(),temp.end(),0);
        for(int s=0;s<4+(t%10);s++){
            u=u*1664525u+1013904223u;
            auto& p=g[(u>>12)%k];
            for(auto& v:temp)v=p[v];
        }
        fill(seen.begin(),seen.end(),false);vector<int> sizes(depth+1);
        for(int x=0;x<n;x++)if(!seen[x]){
            int m=0,y=x;do{seen[y]=true;m++;y=temp[y];}while(y!=x);
            assert((m&(m-1))==0);sizes[__builtin_ctz(m)]++;
        }
        for(int v:sizes)h=mix(h,v);
    }
    return h;
}
void classify(const Action& g,const vector<Step>& hist,const vector<int>& order){
    auto hash=fingerprint(g);auto& list=census[hash].classes;
    int rank=-1;
    for(auto& b:list){
        if(b.front().action.size()!=g.size())continue;
        for(auto& model:b){
            comparisons++;if(isomorphic(g,model.action))return;
        }
        auto& model=b.front();
        if(rank<0)rank=orbit_number(g,g);
        if(model.rank<0)model.rank=orbit_number(model.action,model.action);
        exact++;
        if(rank+model.rank==2*orbit_number(g,model.action)){
            b.push_back({hist,order,g,rank});distinct++;return;
        }
    }
    list.push_back({{hist,order,g,rank}});distinct++;
}
void record(const vector<Step>& hist){
    auto raw=draw(hist);int k=raw.size();
    vector<vector<int>> sign(k);
    for(int i=0;i<k;i++){
        int fixed=0;for(int x=0;x<n;x++)fixed+=raw[i][x]==x;
        sign[i].push_back(fixed);
        vector<vector<int>> pairs;
        for(int j=0;j<k;j++)if(i!=j)pairs.push_back(periods(raw[i],raw[j]));
        sort(pairs.begin(),pairs.end());
        for(auto& row:pairs)sign[i].insert(sign[i].end(),row.begin(),row.end());
    }
    vector<int> order(k);iota(order.begin(),order.end(),0);
    do{
        bool ok=true;
        for(int t=1;t<k;t++)if(sign[order[t]]<sign[order[t-1]]){ok=false;break;}
        if(!ok)continue;
        orders++;
        Action g;for(int j:order)g.push_back(raw[j]);
        classify(g,hist,order);
    }while(next_permutation(order.begin(),order.end()));
}
int main(int argc,char**argv){
    if(argc<4)return 2;depth=stoi(argv[1]);n=1<<depth;
    assert(depth>=1&&depth<=13);base=1;for(int i=0;i<depth;i++)base*=3;
    for(int a=3;a<argc;a++){
        ifstream f(argv[a],ios::binary);assert(f);
        vector<Step> hist(depth);
        while(f.read((char*)hist.data(),depth*4)){record(hist);histories++;}
        assert(f.eof()&&f.gcount()==0);
    }
    vector<vector<Model>*> matches;
    for(auto& item:census)for(auto& b:item.second.classes){
        multiplicity[b.size()]++;
        if(b.size()>1){
            sort(b.begin(),b.end(),[](const Model&a,const Model&z){return pair(a.hist,a.colors)<pair(z.hist,z.colors);});
            matches.push_back(&b);
        }
    }
    sort(matches.begin(),matches.end(),[](const auto*a,const auto*b){
        return pair((*a)[0].hist,(*a)[0].colors)<pair((*b)[0].hist,(*b)[0].colors);
    });
    ofstream out(argv[2]);assert(out);
    for(auto b:matches){
        out<<"family "<<b->size()<<" colors "<<(*b)[0].colors.size()<<"\n";
        for(auto& model:*b){
            out<<"history";for(auto x:model.hist)out<<" "<<x;out<<" order";
            for(auto x:model.colors)out<<" "<<x;out<<"\n";
        }
    }
    cout<<"depth "<<depth<<" histories "<<histories<<" ordered "<<orders<<" distinct "<<distinct<<" isomorphism tests "
        <<comparisons<<" character tests "<<exact<<" family sizes";
    for(auto p:multiplicity)cout<<" "<<p.first<<"="<<p.second;cout<<endl;
}
