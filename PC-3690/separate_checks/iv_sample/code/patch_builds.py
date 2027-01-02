"""Add passive instrumentation to copies of the frozen sources (build/<tag>/src -> build/<tag>/iv).
It records, for terminal nodes, the pre-resolve box, the post-resolve box, the exit code, the
objective bits, every successful trace check in the node (cutoff, recomputed full-enumeration slack),
and for selected terminals the chain of ancestor (pre, post) boxes. It does not alter any decision,
counter or output of the engine; replays are compared byte for byte against the stored records."""
import sys, shutil
from pathlib import Path
B = Path(sys.argv[1])
HOOK_DECL = "struct Frame;\nvoid iv_note(const Frame&,const Dual&,double,const Coord*);\nstruct Frame {"
TREE_HOOK = r'''
#include <set>
#include <cstdio>
#include <cinttypes>
struct IvSucc{Box box;Dual T;double c;bool has_aff;Coord aff;};
static bool iv_on=false;static std::vector<IvSucc> iv_succ;static std::set<uint64_t> iv_want;
static std::vector<std::pair<Box,Box>> iv_stack;static FILE* iv_out=nullptr;static uint64_t iv_ord=0;static int iv_root=0;static bool iv_chain=false;
void iv_note(const Frame& f,const Dual& T,double c,const Coord* a){
    if(!iv_on)return;IvSucc s;s.box=f.box;s.T=T;s.c=c;s.has_aff=a!=nullptr;s.aff=a?*a:Coord{};iv_succ.push_back(s);}
static double iv_margin(const Domain& d,const IvSucc& s){
    Frame f(d,s.box);f.vertices(s.box);if(f.vc==0)return std::nan("");
    const Dual& t=s.T;double guard[2];
    for(int q=0;q<2;q++){double mass=1.;for(auto& row:t[q])for(double v:row)mass+=std::abs(v);guard[q]=0x1p-36*mass;}
    double logs[80]{},gross=1.;
    if(s.has_aff){for(double v:s.aff)gross+=std::abs(v);
        for(int i=0;i<f.vc;i++)for(int j=0;j<5;j++)logs[i]+=s.aff[j]*marked_log(f.corner[i][0][j]);}
    double top=-1e300;
    for(int mask=0;mask<1024;mask++){
        Mat u{},v{};for(int i=0;i<5;i++)u[i][i]=v[i][i]=1.;
        double shear=0.;if(s.has_aff)shear=0x1p-35*gross;
        for(int k=0;k<10;k++){auto [i,j]=d.axes[k];u[i][j]=(mask>>k&1)?s.box.h[5+k]:s.box.l[5+k];if(s.has_aff)shear+=s.aff[5+k]*u[i][j];}
        for(int len=1;len<5;len++)for(int i=0;i+len<5;i++){int j=i+len;for(int h=i+1;h<=j;h++)v[j][i]-=u[i][h]*v[j][h];}
        double val[10];
        for(int i=0;i<5;i++){double a=0.;for(int j=i;j<5;j++)for(int h=i;h<=j;h++)a+=u[i][j]*u[i][h]*(j==h?1.:2.)*t[0][j][h];val[i]=std::max(0.,a+guard[0]);}
        for(int i=0;i<5;i++){double a=0.;for(int j=0;j<=i;j++)for(int h=0;h<=j;h++)a+=v[i][j]*v[i][h]*(j==h?1.:2.)*t[1][j][h];val[5+i]=std::max(0.,a+guard[1]);}
        for(int w=0;w<f.vc;w++){double z=0.;for(int j=0;j<10;j++)z+=f.corner[w][j/5][j%5]*val[j];
            top=std::max(top,z*(1.+units)+shear+logs[w]);}
    }
    return s.c-top;
}
static void iv_box(const Box& b){for(int i=0;i<15;i++)fprintf(iv_out," %a",b.l[i]);for(int i=0;i<15;i++)fprintf(iv_out," %a",b.h[i]);}
static void iv_init(){
    static bool done=false;if(done)return;done=true;
    const char* o=std::getenv("IV_OUT");if(!o)return;
    iv_out=std::fopen(o,"w");assert(iv_out);iv_on=true;
    const char* w=std::getenv("IV_WANT");
    if(w){FILE* fw=std::fopen(w,"r");assert(fw);unsigned long long x;while(std::fscanf(fw,"%llu",&x)==1)iv_want.insert(x);std::fclose(fw);}
    iv_chain=std::getenv("IV_CHAIN")!=nullptr;
}
struct MarkedTree {'''
VISIT_OLD = "        nodes++;deepest=std::max(deepest,level);\n        int why=engine.resolve(state,level);\n        if(why){tally[why]++;return;}"
VISIT_NEW = r'''        nodes++;deepest=std::max(deepest,level);
        iv_init();Box iv_pre=state.box;unsigned iv_need=state.need;if(iv_on)iv_succ.clear();
        int why=engine.resolve(state,level);
        if(iv_on){
            if(why){
                uint64_t ord=iv_ord++;double mn=std::nan(""),last=std::nan(""),lastc=std::nan("");
                std::vector<double> ms;for(const auto& s:iv_succ){double m=iv_margin(engine.d,s);ms.push_back(m);
                    if(!(m>=mn))mn=m;last=m;lastc=s.c;}
                double mind=1e300;{Frame g(engine.d,iv_pre);for(auto& t:engine.d.centers)mind=std::min(mind,g.midpoint(t));}
                fprintf(iv_out,"T %" PRIu64 " %d %d %d %u %u %zu %.17g %.17g %.17g %.17g\n",ord,iv_root,level,why,iv_need,state.need,
                        iv_succ.size(),mn,last,lastc,mind);
                if(iv_want.count(ord)){
                    fprintf(iv_out,"B %" PRIu64 " %d %d %u",ord,level,why,iv_need);iv_box(iv_pre);iv_box(state.box);fprintf(iv_out,"\n");
                    for(size_t i=0;i<iv_succ.size();i++){fprintf(iv_out,"S %" PRIu64 " %.17g %.17g %d",ord,iv_succ[i].c,ms[i],int(iv_succ[i].has_aff));
                        for(int q=0;q<2;q++)for(int a=0;a<5;a++)for(int b=0;b<5;b++)fprintf(iv_out," %a",iv_succ[i].T[q][a][b]);
                        if(iv_succ[i].has_aff)for(double x:iv_succ[i].aff)fprintf(iv_out," %a",x);
                        iv_box(iv_succ[i].box);fprintf(iv_out,"\n");}
                    if(iv_chain)for(size_t i=0;i<iv_stack.size();i++){fprintf(iv_out,"A %" PRIu64 " %zu",ord,i);iv_box(iv_stack[i].first);iv_box(iv_stack[i].second);fprintf(iv_out,"\n");}
                }
            }
        }
        if(why){tally[why]++;return;}
        struct IvPop{std::vector<std::pair<Box,Box>>& s;bool on;~IvPop(){if(on)s.pop_back();}};
        if(iv_on&&iv_chain)iv_stack.push_back({iv_pre,state.box});
        IvPop iv_pop{iv_stack,iv_on&&iv_chain};'''
for tagdir in sorted(B.iterdir()):
    src = tagdir / 'src'
    if not src.is_dir() or tagdir.name == 'fixed': continue
    iv = tagdir / 'iv'
    if iv.exists(): shutil.rmtree(iv)
    shutil.copytree(src, iv)
    c = (iv / 'pivot_cover.cpp').read_text()
    c = c.replace("struct Frame {", HOOK_DECL, 1)
    old = "        return true;\n    }\n    bool below(const Dual& T,double threshold) const {"
    assert c.count(old) == 1
    c = c.replace(old, "        iv_note(*this,T,threshold,affine);\n" + old)
    (iv / 'pivot_cover.cpp').write_text(c)
    v = (iv / 'pivot_marked_vertices.hpp')
    if v.exists():
        s = v.read_text(); old = "        return true;\n    }\n};"; assert s.count(old) == 1
        s = s.replace(old, "        iv_note(f,t,cutoff,aff);\n" + old); v.write_text(s)
    t = (iv / 'pivot_marked_tree.cpp').read_text()
    assert t.count("struct MarkedTree {") == 1 and t.count(VISIT_OLD) == 1
    t = t.replace("struct MarkedTree {", TREE_HOOK, 1)
    t = t.replace(VISIT_OLD, VISIT_NEW)
    old = "MarkedTree tree{engine,depth,cap,front};tree.visit(std::move(z),level,0);"
    assert t.count(old) == 1
    t = t.replace(old, "iv_root=j;" + old)
    (iv / 'pivot_marked_tree.cpp').write_text(t)
    print('patched', tagdir.name)
