// Reuse row products across the positive trace tests at one marked box.
// All active shear corners and all admitted determinant vertices take part in a pass.
struct MarkedVertices {
    static constexpr int lane_count=8;
    using Lanes=std::array<double,lane_count>;
    struct Block {std::array<Lanes,70> product;};
    std::array<Block,128> blocks;
    std::array<bool,128> ready{};
    const Frame* frame=nullptr;
    uint64_t queries=0,built=0,groups=0;
    void reset(const Frame& f){frame=&f;ready.fill(false);}
    const Block& build(int group){
        Block& blk=blocks[group];
        if(ready[group])return blk;
        built++;ready[group]=true;
        const auto& f=*frame;
        for(int lane=0;lane<lane_count;lane++){
            int mask=8*group+lane;Mat u{},v{};
            for(int i=0;i<5;i++)u[i][i]=v[i][i]=1.;
            for(int k=0;k<10;k++){
                auto [i,j]=f.domain.axes[k];u[i][j]=(mask>>k&1)?f.box.h[5+k]:f.box.l[5+k];
            }
            for(int len=1;len<5;len++)for(int i=0;i+len<5;i++){
                int j=i+len;for(int h=i+1;h<=j;h++)v[j][i]-=u[i][h]*v[j][h];
            }
            int k=0;
            for(int i=0;i<5;i++)for(int j=i;j<5;j++)for(int h=i;h<=j;h++)
                blk.product[k++][lane]=u[i][j]*u[i][h]*(j==h?1.:2.);
            for(int i=0;i<5;i++)for(int j=0;j<=i;j++)for(int h=0;h<=j;h++)
                blk.product[k++][lane]=v[i][j]*v[i][h]*(j==h?1.:2.);
            assert(k==70);
        }
        return blk;
    }
    bool check(const Frame& f,const Dual& t,double cutoff,int* badmask=nullptr,int* pivot=nullptr,const Coord* aff=nullptr){
        MARKED_TIME("blocked_vertices");
        assert(frame==&f&&f.vc>0);queries++;
        double guard[2]{};
        for(int s=0;s<2;s++){
            double mass=1.;for(auto& row:t[s])for(double v:row)mass+=std::abs(v);
            guard[s]=0x1p-36*mass;
        }
        double logs[80]{},gross=1.,high=0.;
        if(aff){
            high=-1.e100;for(double v:*aff)gross+=std::abs(v);
            for(int i=0;i<f.vc;i++){
                for(int j=0;j<5;j++)logs[i]+=(*aff)[j]*marked_log(f.corner[i][0][j]);
                high=std::max(high,logs[i]);
            }
        }
        double coeff[70];int pos=0;
        for(int i=0;i<5;i++)for(int j=i;j<5;j++)for(int h=i;h<=j;h++)coeff[pos++]=t[0][j][h];
        for(int i=0;i<5;i++)for(int j=0;j<=i;j++)for(int h=0;h<=j;h++)coeff[pos++]=t[1][j][h];
        static constexpr int ends[11]={0,15,25,31,34,35,36,39,45,55,70};
        for(int group=0;group<128;group++){
            groups++;
            const auto& b=build(group);
            Lanes val[10]{},loose{},shear{};
            if(aff){
                for(auto& e:shear)e=0x1p-35*gross;
                for(int j=0;j<10;j++)for(int lane=0;lane<lane_count;lane++)
                    shear[lane]+=(*aff)[5+j]*(((8*group+lane)>>j&1)?f.box.h[5+j]:f.box.l[5+j]);
            }
            for(int i=0;i<10;i++){
                auto& a=val[i];
                for(int k=ends[i];k<ends[i+1];k++)
                    for(int l=0;l<lane_count;l++)a[l]+=b.product[k][l]*coeff[k];
                const int s=i/5,h=i%5;
                for(int l=0;l<lane_count;l++){
                    a[l]=std::max(0.,a[l]+guard[s]);loose[l]+=f.ph[s][h]*a[l];
                }
            }
            bool easy=true;for(int l=0;l<lane_count;l++)
                if(loose[l]*(1.+units)+shear[l]+high>=cutoff)easy=false;
            if(easy)continue;
            for(int v=0;v<f.vc;v++){
                Lanes z{};
                for(int j=0;j<10;j++)for(int l=0;l<lane_count;l++)z[l]+=f.corner[v][j/5][j%5]*val[j][l];
                for(int l=0;l<lane_count;l++)if(z[l]*(1.+units)+shear[l]+logs[v]>=cutoff){
                    if(badmask)*badmask=8*group+l;if(pivot)*pivot=v;return false;
                }
            }
        }
        return true;
    }
};
