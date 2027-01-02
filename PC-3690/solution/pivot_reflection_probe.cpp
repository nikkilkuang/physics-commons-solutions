// Profile the normal-distance bound on retained full-dimensional chart boxes.
#define PIVOT_REFLECT
#define PIVOT_NORMAL
#define main pivot_single_main
#include "pivot_cover.cpp"
#undef main
int main(int argc,char**argv) {
    assert(argc==4);
    Domain d(argv[1]);
    assert(d.shear==10);
    ReflectionBank repl(d);
    std::ifstream in(argv[2]);std::ofstream out(argv[3]);
    out<<std::setprecision(15);
    int level;
    while(in>>level) {
        Box box;
        for(auto& t:box.l)in>>t;
        for(auto& t:box.h)in>>t;
        assert(in);
        Frame frame(d,box);
        auto choices=repl.sample(frame,40);
        NormalDistance test(repl,frame);
        double result=test.best(choices),at=1.e20;
        for(const auto& c:choices)at=std::min(at,2*std::sqrt(c.score)-4.);
        out<<level<<" "<<at<<" "<<result<<" "<<choices.size()<<"\n";
    }
}
