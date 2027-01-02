// Compare success and cost for both objectives in both orientations of the same least-plane box.
#include "pivot_marked_tools.hpp"
#include <chrono>
int main(int argc,char**argv){
    assert(argc==6);std::string dir=argv[1];
    Domain d(dir+"/input.txt");Packets p(dir+"/packets.txt",dir.substr(0,dir.find_last_of('/'))+"/tangent_table.txt",15);
    RationalTangents r;r.load(dir+"/physical_charges.txt",p);
    MarkedRows geometry(d);MarkedHull solver(p,r);
    std::ifstream in(argv[2]);std::ofstream out(argv[3]);int lev,limit=std::stoi(argv[4]);
    bool common=std::stoi(argv[5])!=0;
    while(in>>lev){
        Box b{};for(int j=0;j<15;j++)in>>b.l[j];for(int j=0;j<15;j++)in>>b.h[j];assert(in);
        Frame f(d,b);f.vertices(b);assert(f.vc);
        for(int obj=0;obj<2;obj++){
            auto rows=common?geometry.make(f,obj?159./128.:79./64.):std::vector<HullRow>{};
            for(int side=0;side<2;side++){
                auto start=std::chrono::steady_clock::now();auto n=solver.rounds,e=solver.exact;HullCert cert;
                bool ok=solver.find(f,rows,obj,side,limit,cert);
                out<<lev<<" "<<obj<<" "<<side<<" "<<ok<<" "<<solver.rounds-n<<" "<<solver.exact-e<<" "
                   <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
            }
        }
    }
}
