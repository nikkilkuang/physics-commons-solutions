// Enumerate possible support faces in binary reflection doubles, then compare
// the complete simultaneous permutation characters of the retained diagrams.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using Mask=uint64_t;
using Row=array<uint8_t,64>;
using Graph=vector<Row>;
using Angle=pair<int,bool>; // pi / first, second means a strict upper bound
int maxdepth;
ostream* witness;
struct Totals {
    uint64_t inputs=0, angular=0, color_orders=0, diagrams=0, comparisons=0;
    map<int,int> multiplicities;
};
Totals totals;
Mask full(int n){return ~Mask(0)>>(64-n);}
int edges(const Row&p,int n){
    int k=0;
    for(int i=0;i<n;i++)k+=p[i]!=i;
    return k/2;
}
vector<Mask> faces(int h){
    vector<Mask> f{1};
    for(int j=0;j<h;j++){
        vector<Mask> next;
        for(Mask m:f){
            next.push_back(m);
            if(j+1<h)next.push_back(m<<(1<<j));
            next.push_back(m|(m<<(1<<j)));
        }
        f=move(next);
    }
    return f;
}
Angle angle(const Row&a,const Row&b,int n){
    Mask seen=0;int cycle=0,longest=1;
    for(int i=0;i<n;i++)if(!(seen>>i&1)){
        int q[64],size=1;bool closed=true;
        q[0]=i;seen|=Mask(1)<<i;
        for(int j=0;j<size;j++){
            int x=q[j],y=a[x],z=b[x];
            if(y==z&&y!=x)return {0,false};
            if(y==x||z==x)closed=false;
            for(int v:{y,z})if(!(seen>>v&1)){
                seen|=Mask(1)<<v;q[size++]=v;
            }
        }
        if(closed){
            if(cycle&&cycle!=size)return {0,false};
            cycle=size;
        }else longest=max(longest,size);
    }
    if(cycle)return {cycle>longest?cycle/2:0,false};
    return {max(1,longest/2),true};
}
bool angular(const Graph&g,int n){
    int k=g.size(); Angle a[7][7];
    for(int j=0;j<k;j++)for(int i=0;i<j;i++){
        a[j][i]=a[i][j]=angle(g[i],g[j],n);
        if(!a[i][j].first)return false;
        for(int h=0;h<i;h++){
            int x=a[i][j].first,y=a[h][i].first,z=a[h][j].first;
            int s=x*y+y*z+z*x-x*y*z;
            if(s<0||(s==0&&(a[i][j].second||a[h][i].second||a[h][j].second)))return false;
        }
    }
    if(k<4)return true;
    vector<int> ord(k);iota(ord.begin(),ord.end(),0);
    do{
        int64_t num=0,den=1;bool strict=false;
        for(int j=0;j<k;j++){
            auto [d,b]=a[ord[j]][ord[(j+1)%k]];
            num=num*d+den*(d-1);den*=d;strict|=b;
        }
        if(num<2*den||(num==2*den&&!strict))return true;
    }while(next_permutation(ord.begin()+1,ord.end()));
    return false;
}
string canonical(const Graph&g,int n,const vector<int>& order){
    string best;
    for(int root=0;root<n;root++){
        int id[64],q[64],used=1;
        fill(id,id+n,-1);id[root]=0;q[0]=root;
        string s;s.reserve(n*order.size());
        for(int i=0;i<used;i++)for(int j:order){
            int v=g[j][q[i]];
            if(id[v]<0){id[v]=used;q[used++]=v;}
            s.push_back(char(id[v]));
        }
        assert(used==n);
        if(best.empty()||s<best)best=move(s);
    }
    return best;
}
struct Model{string graph;int rank;vector<int> face_history;};
struct Bucket{vector<Model> members;};
unordered_map<string,vector<Bucket>> table;
unordered_set<string> known;
int orbit_count(const string&a,const string&b,int n,int k){
    vector<char> seen(n*n);
    int cc=0;
    for(int seed=0;seed<n*n;seed++)if(!seen[seed]){
        int q[4096],m=1;q[0]=seed;seen[seed]=true;cc++;
        for(int i=0;i<m;i++){
            int x=q[i]/n,y=q[i]%n;
            for(int j=0;j<k;j++){
                int v=(int)(uint8_t)a[k*x+j]*n+(uint8_t)b[k*y+j];
                if(!seen[v]){q[m++]=v;seen[v]=true;}
            }
        }
    }
    return cc;
}
string fingerprint(const string&s,int k,int n){
    string sig;sig.push_back(char(k));
    // Full traces on all length <=3 products and on deterministic longer words.
    auto record=[&](const vector<int>&word){
        int count=0;
        for(int i=0;i<n;i++){
            int v=i;for(int j:word)v=(uint8_t)s[k*v+j];
            count+=v==i;
        }
        sig.push_back(char(count));
    };
    for(int j=0;j<k;j++)record({j});
    for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){
        vector<int> w;
        for(int p=0;p<8;p++){w.push_back(i);w.push_back(j);record(w);}
        for(int l=j+1;l<k;l++)record({i,j,l});
    }
    uint32_t rnd=15739u;
    for(int i=0;i<30;i++){
        vector<int> w;
        for(int j=0;j<5+i%13;j++){rnd^=rnd<<13;rnd^=rnd>>17;rnd^=rnd<<5;w.push_back(rnd%k);}
        record(w);
    }
    return sig;
}
void put_graph(const Graph&g,int n,const vector<int>&hist){
    int k=g.size();vector<int> ord(k),count(k);
    iota(ord.begin(),ord.end(),0);
    for(int j=0;j<k;j++)count[j]=edges(g[j],n);
    sort(ord.begin(),ord.end(),[&](int a,int b){return pair(count[a],a)<pair(count[b],b);});
    vector<int> target;
    for(int j:ord)target.push_back(count[j]);
    sort(ord.begin(),ord.end());
    do{
        bool match=true;
        for(int i=0;i<k;i++)if(count[ord[i]]!=target[i]){match=false;break;}
        if(!match)continue;
        totals.color_orders++;
        auto s=canonical(g,n,ord);
        if(!known.insert(s).second)continue;
        totals.diagrams++;
        string sig=fingerprint(s,k,n);
        auto& buckets=table[sig];
        int self=orbit_count(s,s,n,k);
        Model m{s,self,hist};
        m.face_history.push_back(-1);
        m.face_history.insert(m.face_history.end(),ord.begin(),ord.end());
        bool put=false;
        for(auto& b:buckets){
            auto& other=b.members[0];
            if(self!=other.rank)continue;
            totals.comparisons++;
            if(orbit_count(s,other.graph,n,k)!=self)continue;
            b.members.push_back(move(m));put=true;break;
        }
        if(!put)buckets.push_back(Bucket{{move(m)}});
    }while(next_permutation(ord.begin(),ord.end()));
}
void visit(const Graph&g,int h,vector<int>&hist,bool branch_prune){
    int n=1<<h;
    if(h&&branch_prune&&!angular(g,n))return;
    if(h==maxdepth){
        totals.inputs++;
        if(!angular(g,n))return;
        totals.angular++;put_graph(g,n,hist);return;
    }
    const int k=g.size();
    auto ff=faces(h);
    for(int c=0;c<=k;c++){
        Mask fixed=full(n);
        if(c<k)for(int i=0;i<n;i++)if(g[c][i]!=i)fixed^=Mask(1)<<i;
        for(auto mask:ff)if((mask&fixed)==mask){
            Graph child(max(k,c+1));
            int sum=0,free=0;
            for(int j=0;j<int(child.size());j++)for(int x=0;x<n;x++){
                int y=(j<k?g[j][x]:x);
                bool flip=j==c&&(mask>>x&1);
                child[j][x]=y+(flip?n:0);
                child[j][n+x]=y+(flip?0:n);
            }
            for(auto&row:child){int e=edges(row,2*n);sum+=e;free+=(e==n);}
            if(free>2||(n>=2&&sum>4*n-4))continue;
            // n <= 32 on input to a doubling in this executable.
            hist.push_back(c);hist.push_back(int(uint32_t(mask)));
            visit(child,h+1,hist,branch_prune);
            hist.resize(hist.size()-2);
        }
    }
}
int main(int argc,char**argv){
    assert(argc>=3);maxdepth=stoi(argv[1]);assert(maxdepth>=1&&maxdepth<=6);
    ofstream out(argv[2]);assert(out);witness=&out;
    vector<int> hist;visit({},0,hist,argc>3);
    vector<vector<Model>> many;
    for(auto& [sig,list]:table)for(auto& b:list){
        totals.multiplicities[b.members.size()]++;
        if(b.members.size()>1)many.push_back(move(b.members));
    }
    for(auto& b:many)sort(b.begin(),b.end(),[](const Model&a,const Model&c){return a.graph<c.graph;});
    sort(many.begin(),many.end(),[](const auto&a,const auto&b){return a[0].graph<b[0].graph;});
    for(auto&b:many){
        int n=1<<maxdepth,k=b[0].graph.size()/n;
        out<<"family "<<b.size()<<" colors "<<k<<" rank "<<b[0].rank<<"\n";
        for(auto&m:b){
            out<<"history";for(auto j:m.face_history)out<<" "<<j;out<<"\n";
            for(int j=0;j<k;j++){for(int x=0;x<n;x++)out<<(x?" ":"")<<int((uint8_t)m.graph[k*x+j]);out<<"\n";}
        }
    }
    cout<<"depth "<<maxdepth<<" inputs "<<totals.inputs<<" angular "<<totals.angular<<" ordered "<<totals.color_orders
        <<" distinct "<<totals.diagrams<<" exact comparisons "<<totals.comparisons<<"\n";
    for(auto [size,count]:totals.multiplicities)cout<<"character families of size "<<size<<" count "<<count<<"\n";
}
