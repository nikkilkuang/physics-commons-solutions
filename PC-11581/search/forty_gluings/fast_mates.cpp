// Recover candidate stabilizers as constituents of products of small G-sets.
// Each required subgroup fixes each of its orbits as a subset of X.
#define main original_word_driver
#include "../small_degree/fixed_word.cpp"
#undef main
#include <cassert>
#include <unordered_set>

struct ProductSearch:Search {
    using Search::Search;
    vector<Group> factors, states;
    unordered_set<Mask> rejected, handled;

    void append_distinct(vector<Group>& actions,const Group& g) {
        for(const auto& a:actions)
            if(a[0].size()==g[0].size() && same(a,g))return;
        actions.push_back(g);
    }
    void register_action(const Group& action,bool factor) {
        const int d=action[0].size();
        if(d==n) {
            if(rank+inner(action,action)==2*inner(action,gen))
                append_distinct(answers,action);
        } else {
            if(factor)append_distinct(factors,action);
            append_distinct(states,action);
        }
    }
    void subset_action(Mask start) {
        if(handled.count(start)||rejected.count(start))return;
        // At most n values are needed. Zero is reserved for an empty slot.
        array<Mask,128> table{};
        array<unsigned char,128> label{};
        array<Mask,48> orbit{};
        auto slot=[&](Mask v) {
            const uint64_t a=v^(v>>23);
            int pos=((a^(a>>11))*11400714819323198485ULL)>>57;
            while(table[pos] && table[pos]!=v)pos=(pos+1)&127;
            return pos;
        };
        int size=1;
        orbit[0]=start;table[slot(start)]=start;
        array<array<unsigned char,48>,20> perms{};
        assert(gen.size()<=perms.size());
        bool failed=false;
        for(int i=0;i<size && !failed;++i)for(size_t k=0;k<gen.size();++k) {
            const auto v=image(orbit[i],k);int pos=slot(v);
            if(!table[pos]){
                if(size==n || rejected.count(v)){failed=true;break;}
                label[pos]=size;table[pos]=v;orbit[size++]=v;
            }
            perms[k][i]=label[pos];
        }
        if(failed || n%size || (__builtin_popcountll(start)*size)%n) {
            rejected.insert(orbit.begin(),orbit.begin()+size);
            return;
        }
        handled.insert(orbit.begin(),orbit.begin()+size);
        if(size<=1)return;
        Group a(gen.size(),Perm(size));
        for(size_t k=0;k<a.size();++k)copy_n(perms[k].begin(),size,a[k].begin());
        register_action(a,true);
    }
    void choose(size_t i,Mask s,int used) {
        if(i==cycle.size()){
            if(used>=2)subset_action(s);
            return;
        }
        choose(i+1,s,used);
        const int count=__builtin_popcountll(cycle[i]);
        if(used+count<=cap)choose(i+1,s|cycle[i],used+count);
    }
    void product(const Group& a,const Group& b) {
        const int x=a[0].size(),y=b[0].size(),minimum=max(x,y);
        vector<bool> visited(x*y);
        vector<int> label(x*y,-1);
        for(int root=0;root<x*y;++root)if(!visited[root]){
            vector<int> walk{root};visited[root]=true;label[root]=0;
            for(size_t i=0;i<walk.size();++i)for(size_t k=0;k<a.size();++k) {
                int t=a[k][walk[i]/y]*y+b[k][walk[i]%y];
                if(!visited[t]){
                    visited[t]=true;label[t]=walk.size();walk.push_back(t);
                }
            }
            const int size=walk.size();
            if(size<=minimum || n%size)continue;
            Group g(a.size(),Perm(size));
            for(size_t k=0;k<a.size();++k)for(int i=0;i<size;++i)
                g[k][i]=label[a[k][walk[i]/y]*y+b[k][walk[i]%y]];
            register_action(g,false);
        }
    }
    void investigate() {
        if(cyclic || 2*rank>n || cycle.empty())return;
        choose(0,0,0);
        for(size_t i=0;i<states.size();++i){
            Group a=states[i]; // Registering more states may reallocate.
            for(const auto& b:factors)
                if(n%lcm(a[0].size(),b[0].size())==0)product(a,b);
        }
    }
};

int main(int argc,char** argv) {
    if(argc!=3)return 2;
    ios::sync_with_stdio(false);
    ifstream in(argv[1]);ofstream out(argv[2]);int n,id,ng,tot=0;
    string size;map<int,int> histogram;
    while(in>>n>>id>>size>>ng){
        assert(2<=n && n<=48);
        Group g(ng,Perm(n));for(auto& p:g)for(auto& v:p)in>>v;
        assert(in);
        ProductSearch search(g,size);search.investigate();
        auto& matches=search.answers;
        ++histogram[matches.size()];++tot;
        if(matches.size()>1){
            out<<id<<" "<<size<<" "<<matches.size()<<" "<<ng<<" "<<n<<"\n";
            for(const auto& a:matches)for(const auto& row:a){
                for(int v:row)out<<v<<" ";out<<"\n";
            }
        }
    }
    assert(in.eof() && out);
    cout<<"groups "<<tot<<" multiplicities";
    for(auto [k,v]:histogram)cout<<" "<<k<<"="<<v;cout<<endl;
}
