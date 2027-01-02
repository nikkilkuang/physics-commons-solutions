// Recover point stabilizers from ordered families of disjoint subsets
// invariant under a single concrete word fixing the root sheet.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Mask=uint64_t;
using Perm=vector<int>;
using Group=vector<Perm>;
using Family=array<Mask,5>;
using Table=array<array<Mask,256>,6>;

Perm multiply(const Perm& left,const Perm& right){
    Perm p=right;for(int& j:p)j=left[j];return p;
}
Perm invert(const Perm& p){Perm q(p.size());for(size_t i=0;i<p.size();i++)q[p[i]]=i;return q;}
vector<Mask> cycles(const Perm& p){
    Mask used=0;vector<Mask> out;
    for(int i=0;i<int(p.size());i++)if(!(used>>i&1)){
        int x=i;Mask m=0;do{m|=Mask(1)<<x;x=p[x];}while(x!=i);
        used|=m;out.push_back(m);
    }
    return out;
}
struct Union{
    vector<int> p;int parts;
    explicit Union(int n):p(n),parts(n){iota(p.begin(),p.end(),0);}
    int root(int x){while(x!=p[x]){p[x]=p[p[x]];x=p[x];}return x;}
    void join(int a,int b){a=root(a);b=root(b);if(a!=b){p[a]=b;parts--;}}
};
int inner(const Group& a,const Group& b){
    int n=a[0].size(),m=b[0].size();Union sets(n*m);
    for(size_t j=0;j<a.size();j++)for(int x=0;x<n;x++)for(int y=0;y<m;y++)
        sets.join(x*m+y,a[j][x]*m+b[j][y]);
    return sets.parts;
}
bool same(const Group& a,const Group& b){
    int n=a[0].size();
    for(int y=0;y<n;y++){
        Perm id(n,-1);vector<int> todo{0};id[0]=y;bool ok=true;
        for(size_t j=0;j<todo.size()&&ok;j++)for(size_t i=0;i<a.size();i++){
            int u=a[i][todo[j]],v=b[i][id[todo[j]]];
            if(id[u]<0){id[u]=v;todo.push_back(u);}
            else if(id[u]!=v){ok=false;break;}
        }
        if(ok){if(todo.size()!=size_t(n))throw logic_error("nontransitive");return true;}
    }
    return false;
}
struct Search{
    const Group& gen;int n,rank,cap;bool cyclic=false;vector<Table> images;
    vector<Mask> cycle,small;unordered_map<Mask,int> sizes;
    vector<Group> answers;
    Search(const Group& g,string order):gen(g),n(g[0].size()),rank(inner(g,g)),
        cap(n/2-rank+2),images(g.size()),answers{g}{
        if(2*rank>n)return;
        for(size_t i=0;i<g.size();i++)for(int k=0;k<6;k++){
            auto& t=images[i][k];t[0]=0;
            for(int x=1;x<256;x++){
                int j=8*k+__builtin_ctz(unsigned(x));
                t[x]=t[x&(x-1)]|(j<n?Mask(1)<<g[i][j]:0);
            }
        }
        // Every Schreier generator fixes sheet zero. Equality of characters
        // supplies a conjugate of each sought stabilizer containing the word.
        Perm id(n);iota(id.begin(),id.end(),0);
        vector<Perm> trans(n);trans[0]=id;vector<int> span{0};
        for(size_t j=0;j<span.size();j++)for(const auto& s:g){
            int x=span[j],y=s[x];if(trans[y].empty()){
                trans[y]=multiply(s,trans[x]);span.push_back(y);
            }
        }
        if(span.size()!=size_t(n))throw logic_error("not transitive");
        Group hgens;
        cycle=cycles(id);
        unsigned long long hsize=order.size()<17?stoull(order)/n:0;
        auto consider=[&](const Perm& h){
            if(h[0]!=0)throw logic_error("word does not fix root");
            auto c=cycles(h);int ord=1;
            for(Mask v:c)ord=lcm(ord,__builtin_popcountll(v));
            if((unsigned long long)ord==hsize)cyclic=true;
            if(c.size()<cycle.size())cycle=c;
        };
        for(int x=0;x<n;x++)for(auto& s:g){
            Perm h=multiply(invert(trans[s[x]]),multiply(s,trans[x]));
            if(h!=id&&find(hgens.begin(),hgens.end(),h)==hgens.end()){
                hgens.push_back(h);consider(h);
            }
        }
        if(hgens.empty()||cyclic)return;
        uint32_t state=972417;Perm walk=id;
        for(int j=0;j<144;j++){
            state=uint32_t(22695477)*state+1;
            walk=multiply(hgens[(state>>6)%hgens.size()],walk);consider(walk);
            if(cyclic)break;
        }
    }
    Mask image(Mask z,size_t j) const{
        const auto& a=images[j];
        return a[0][z&255]|a[1][(z>>8)&255]|a[2][(z>>16)&255]|a[3][(z>>24)&255]|a[4][(z>>32)&255]|a[5][(z>>40)&255];
    }
    int subset_degree(Mask start){
        auto known=sizes.find(start);if(known!=sizes.end())return known->second;
        vector<Mask> todo{start};
        for(size_t j=0;j<todo.size()&&int(todo.size())<=n;j++)
            for(size_t k=0;k<gen.size();k++){
                Mask z=image(todo[j],k);
                if(find(todo.begin(),todo.end(),z)==todo.end())todo.push_back(z);
            }
        int degree=todo.size();
        for(Mask z:todo)sizes[z]=degree;
        return degree;
    }
    void subsets(size_t i,Mask current,int used){
        if(i==cycle.size()){
            if(used<2)return;
            int d=subset_degree(current);
            if(d>1&&d<=n&&n%d==0&&(used*d)%n==0)small.push_back(current);
            return;
        }
        subsets(i+1,current,used);
        int more=used+__builtin_popcountll(cycle[i]);
        if(more<=cap)subsets(i+1,current|cycle[i],more);
    }
    // A state is the ordered list of chosen subsets. Its stabilizer fixes
    // each set separately, and its orbit size is exactly its subgroup index.
    int develop(Family first,int number){
        vector<Family> orbit{first};Group rows(gen.size());
        for(size_t j=0;j<orbit.size();j++){
            for(size_t k=0;k<gen.size();k++){
                Family u{};for(int h=0;h<number;h++)u[h]=image(orbit[j][h],k);
                auto it=find(orbit.begin(),orbit.end(),u);int label=it-orbit.begin();
                if(it==orbit.end()){
                    if(int(orbit.size())==n)return n+1;
                    orbit.push_back(u);
                }
                rows[k].push_back(label);
            }
        }
        if(int(orbit.size())==n&&rank+inner(rows,rows)==2*inner(rows,gen)){
            if(none_of(answers.begin(),answers.end(),[&](const Group& a){return same(rows,a);}))
                answers.push_back(std::move(rows));
        }
        return orbit.size();
    }
    void extend(Family f,int num,int previous,size_t next,Mask used){
        if(num>=rank-1||num>=5)return;
        for(size_t j=next;j<small.size();j++){
            Mask v=small[j];if(v&used)continue;
            if(lcm(previous,sizes.at(v))>n)continue;
            f[num]=v;
            int d=develop(f,num+1);
            if(d>previous&&d<n&&n%d==0)extend(f,num+1,d,j+1,used|v);
        }
    }
    void run(){
        if(cyclic||2*rank>n||cycle.empty())return;
        subsets(0,0,0);sort(small.begin(),small.end());
        extend({},0,1,0,0);
    }
};
int main(int argc,char**argv){
    if(argc!=3&&argc!=5)return 2;
    ifstream in(argv[1]);ofstream out(argv[2]);int n,id,ng;string size;
    if(!in||!out)throw runtime_error("missing files");
    int lo=argc==5?stoi(argv[3]):1,hi=argc==5?stoi(argv[4]):999999999;
    map<int,int> counts;int total=0;
    while(in>>n>>id>>size>>ng){
        if(n<2||n>47)throw runtime_error("maximum degree 47");
        Group g(ng,Perm(n));for(auto& p:g)for(int& x:p){in>>x;if(!in||x<0||x>=n)throw runtime_error("bad group");}
        if(id<lo||id>hi)continue;
        Search search(g,size);search.run();int t=search.answers.size();counts[t]++;total++;
        if(t>=2){
            out<<id<<" "<<size<<" "<<t<<" "<<ng<<" "<<n<<"\n";
            for(auto& a:search.answers)for(auto& p:a){
                for(int x:p)out<<x<<" ";out<<"\n";
            }
        }
    }
    cout<<"groups "<<total<<" multiplicities";for(auto [k,v]:counts)cout<<" "<<k<<"="<<v;cout<<endl;
    return 0;
}
