// Independent catalogue check. Generate actual subgroups as stabilizers of
// individually specified blocks of a partition of the forty symbols.
#ifdef NDEBUG
#undef NDEBUG
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
#ifndef TRANSITIVE_DEGREE
#define TRANSITIVE_DEGREE 40
#endif
constexpr int N=TRANSITIVE_DEGREE;
constexpr int octets=(N+7)/8;
static_assert(N>=2 && N<=48);
using Mask=uint64_t;using Byte=uint8_t;
using Part=array<Byte,N>;using Perm=Part;
using Rows=vector<vector<Byte>>;
struct H {
    size_t operator()(const Part& p) const {
        uint64_t v=72821;
        for(int j=0;j<N;j+=8){
            uint64_t u=0;__builtin_memcpy(&u,p.data()+j,min(8,N-j));
            v=(v^u)*11400714819323198485ULL;v^=v>>27;
        }
        return v;
    }
};
Part rename(Part p){
    Byte name[N];fill_n(name,N,255);int count=0;
    for(Byte& i:p){if(name[i]==255)name[i]=count++;i=name[i];}
    return p;
}
Part refinement(const Part& a,const Part& b){
    // Obtain an ordered coloring by pairs of block indices.
    array<Byte,N*N> code;code.fill(255);Part part;
    int count=0;
    for(int i=0;i<N;++i){
        int p=a[i]*N+b[i];
        if(code[p]==255)code[p]=count++;
        part[i]=code[p];
    }
    return part;
}
struct Disjoint {
    vector<int> parent;
    Disjoint(int size):parent(size){iota(parent.begin(),parent.end(),0);}
    int root(int u){while(parent[u]!=u){parent[u]=parent[parent[u]];u=parent[u];}return u;}
    void join(int i,int j){parent[root(j)]=root(i);}
};
Perm compose(const Perm& a,const Perm& b){Perm v;for(int i=0;i<N;++i)v[i]=a[b[i]];return v;}
Perm inverse(const Perm& a){Perm v;for(int i=0;i<N;++i)v[a[i]]=i;return v;}
int orbit_count(const Rows& a,const Rows& b,Part* root0=nullptr){
    int m=a[0].size(),n=b[0].size();Disjoint d(m*n);
    for(size_t k=0;k<a.size();++k)
        for(int i=0;i<m;++i)for(int j=0;j<n;++j)d.join(n*i+j,n*a[k][i]+b[k][j]);
    int count=0;for(int j=0;j<m*n;++j)if(d.root(j)==j)++count;
    if(root0){
        assert(m==N);map<int,int> blocks;
        for(int i=0;i<m;++i){
            int j=d.root(n*i);auto [it,added]=blocks.emplace(j,blocks.size());
            (*root0)[i]=it->second;
        }
    }
    return count;
}
struct Model {
    vector<Perm> gens;Rows natural;
    int rank=0,cap=0;uint64_t small_order;
    vector<vector<Part>> singles;
    struct State {Part blocks;int index;};
    vector<State> states;
    unordered_set<Part,H> classified,seen_trials;
    unordered_set<Mask> skipped;
    vector<Mask> cycles;
    vector<array<array<Mask,256>,octets>> lookup;
    int mates=1;
    Model(vector<Perm> g,const string& order):gens(std::move(g)){
        small_order=order.size()<17?stoull(order):0;
        for(const auto& v:gens)natural.emplace_back(v.begin(),v.end());
        rank=orbit_count(natural,natural);cap=N/2-rank+2;
    }
    bool feasible(const Part& p){
        int cnt[N]={},n=0;for(Byte x:p){if(!cnt[x])++n;++cnt[x];}
        return n<=rank && none_of(cnt,cnt+N,[](int c){return c==1;});
    }
    bool select_word(){
        // Use a point-stabilizer traversal independent of the product search.
        Perm id;for(int k=0;k<N;++k)id[k]=k;
        vector<Perm> path(N),back(N),words;array<bool,N> used{};
        int root=N-1;vector<int> todo{root};path[root]=id;used[root]=true;
        for(size_t i=0;i<todo.size();++i)for(auto& g:gens){
            int x=todo[i],j=g[x];if(!used[j]){used[j]=true;path[j]=compose(g,path[x]);todo.push_back(j);}
        }
        assert(todo.size()==N);for(int i=0;i<N;++i)back[i]=inverse(path[i]);
        set<Perm> distinct;
        for(auto& g:gens)for(int i=N-1;i>=0;--i){
            Perm w=compose(back[g[i]],compose(g,path[i]));
            if(w!=id && distinct.insert(w).second)words.push_back(w);
        }
        if(words.empty())return false;
        auto worth=[&](const Perm& w){
            assert(w[root]==root);
            vector<Mask> c;Mask seen=0;unsigned long long order=1;
            for(int i=N-1;i>=0;--i)if(!(seen&(Mask(1)<<i))){
                int x=i;Mask bits=0;
                do{bits|=Mask(1)<<x;x=w[x];}while(x!=i);
                c.push_back(bits);seen|=bits;
                order=lcm(order,(unsigned long long)__builtin_popcountll(bits));
            }
            if(N*order==small_order)return false;
            if(cycles.empty()||c.size()<cycles.size())cycles=std::move(c);
            return true;
        };
        for(auto& w:words)if(!worth(w))return false;
        uint64_t state=728197;Perm w=id;
        for(int t=0;t<116;++t){
            state=state*6364136223846793005ULL+1442695040888963407ULL;
            w=compose(w,words[(state>>32)%words.size()]);
            if(!worth(w))return false;
        }
        return true;
    }
    Part acted(const Part& p,const Perm& g){Part a;for(int i=0;i<N;++i)a[g[i]]=p[i];return a;}
    Rows action(const Part& p){
        // The labels of the individual blocks stay fixed in this orbit.
        vector<Part> todo{p};unordered_map<Part,int,H> where{{p,0}};
        Rows result(gens.size());
        for(size_t i=0;i<todo.size();++i)for(size_t k=0;k<gens.size();++k){
            Part next=acted(todo[i],gens[k]);auto [it,add]=where.emplace(next,todo.size());
            if(add){if(todo.size()==N)return {};todo.push_back(next);}
            result[k].push_back(it->second);
        }
        return result;
    }
    vector<Part> conjugates(Part p){
        p=rename(p);vector<Part> todo{p};unordered_set<Part,H> used{p};
        for(size_t j=0;j<todo.size();++j)for(auto& g:gens){
            Part x=rename(acted(todo[j],g));
            if(used.insert(x).second){assert(todo.size()<N);todo.push_back(x);}
        }
        return todo;
    }
    void register_subgroup(const Rows& a,bool is_single){
        int d=a[0].size();Part p;
        int cross=orbit_count(natural,a,&p);
        if(!feasible(p) || classified.count(p))return;
        auto moved=conjugates(p);
        classified.insert(moved.begin(),moved.end());
        if(d==N){
            if(rank+orbit_count(a,a)==2*cross)++mates;
            return;
        }
        states.push_back({p,d});
        if(is_single)singles.push_back(std::move(moved));
    }
    Mask image(Mask v,size_t k){
        const auto& t=lookup[k];
        Mask value=0;
        for(int j=0;j<octets;++j)value|=t[j][(v>>(8*j))&255];
        return value;
    }
    void single(Mask start){
        if(skipped.count(start))return;
        vector<Mask> queue{start};unordered_map<Mask,int> where{{start,0}};
        Rows rows(gens.size());
        for(size_t i=0;i<queue.size();++i)for(size_t g=0;g<gens.size();++g){
            Mask v=image(queue[i],g);auto [it,add]=where.emplace(v,queue.size());
            if(add){
                queue.push_back(v);
                if(queue.size()>N || skipped.count(v)){
                    skipped.insert(queue.begin(),queue.end());return;
                }
            }
            rows[g].push_back(it->second);
        }
        skipped.insert(queue.begin(),queue.end());
        int m=queue.size();if(m>1 && N%m==0 && (__builtin_popcountll(start)*m)%N==0)
            register_subgroup(rows,true);
    }
    void choose(size_t i,Mask used,int size){
        if(i==cycles.size()){if(size>=2)single(used);return;}
        int next=size+__builtin_popcountll(cycles[i]);
        if(next<=cap)choose(i+1,used|cycles[i],next);
        choose(i+1,used,size);
    }
    int run(){
        if(2*rank>N || !select_word())return mates;
        lookup.resize(gens.size());
        for(size_t g=0;g<gens.size();++g)for(int j=0;j<octets;++j){
            auto& t=lookup[g][j];t[0]=0;
            for(int i=1;i<256;++i){
                int v=8*j+__builtin_ctz(unsigned(i));
                t[i]=t[i&(i-1)]|(v<N?Mask(1)<<gens[g][v]:0);
            }
        }
        choose(0,0,0);
        for(size_t i=0;i<states.size();++i){
            State s=states[i];
            for(const auto& factor:singles)for(const Part& q:factor){
                Part p=refinement(s.blocks,q);
                if(p==s.blocks || classified.count(p) || !feasible(p) || !seen_trials.insert(p).second)continue;
                Rows a=action(p);
                if(!a.empty() && int(a[0].size())>s.index && N%a[0].size()==0)register_subgroup(a,false);
            }
        }
        return mates;
    }
};
int main(int argc,char**argv){
    if(argc!=2)return 2;ifstream in(argv[1]);assert(in);int n,id,k;string order;
    while(in>>n>>id>>order>>k){
        assert(n==N);vector<Perm> gen(k);
        for(auto& g:gen)for(auto& v:g){int x;in>>x;assert(x>=0 && x<N);v=x;}
        Model model(std::move(gen),order);int count=model.run();
        cout<<id<<' '<<count<<'\n';
    }
    assert(in.eof() && cout);
}
