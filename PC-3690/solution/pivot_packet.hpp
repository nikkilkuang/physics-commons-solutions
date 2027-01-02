// Finite lower tangents on a supplied physical pivot chart.
struct TangentTable {
    using Entry=std::array<std::array<int64_t,2>,2>;
    int grid, cap;
    int64_t weight_unit, matrix_unit;
    std::vector<Entry> values;
    explicit TangentTable(const std::string& path){
        std::ifstream in(path);
        in>>grid>>cap>>weight_unit>>matrix_unit;
        assert(in && grid==256 && cap==36 && weight_unit==(1<<25) && matrix_unit==(1<<18));
        values.resize(4*(cap*grid+1));
        for(auto& ab:values)for(auto& objective:ab)
            for(auto& v:objective){in>>v;assert(v>=0 && v<(1LL<<43));}
        assert(in);
    }
};
struct ChargeRow {
    int slot;
    int64_t weight, maximum=0;
    std::array<int64_t,15> matrix;
};
struct Template {
    Coord anchor{};
    std::vector<ChargeRow> rows;
};
struct Packets {
    const TangentTable table;
    std::vector<Template> bank;
    std::array<double,2> base;
    int dim;
    Packets(const std::string& filename,const std::string& t,int dim):table(t),dim(dim){
        std::ifstream in(filename);int num;
        in>>num>>base[0]>>base[1];assert(in && num>0);
        bank.resize(num);
        for(auto& templ:bank){
            int n;in>>n;
            assert(n>0 && n<100000);
            for(int j=0;j<dim;j++)in>>templ.anchor[j];
            templ.rows.resize(n);
            for(auto& row:templ.rows){
                in>>row.slot>>row.weight;
                assert(row.slot>=0&&row.slot<4&&row.weight>0&&row.weight<65536);
                for(auto& x:row.matrix){in>>x;row.maximum=std::max(row.maximum,int64_t(std::abs(x)));}
                assert(row.maximum<(1LL<<37));
            }
        }
        assert(in);
    }
    int closest(const Coord& mid) const {
        int pick=0;double best=1.e100;
        for(int i=0;i<(int)bank.size();i++){
            double score=0.;
            for(int j=0;j<dim;j++){
                double z=bank[i].anchor[j]-mid[j];
                if(j<5)z/=0.5*(bank[i].anchor[j]+mid[j]);
                score+=z*z;
            }
            if(score<best){best=score;pick=i;}
        }
        return pick;
    }
    Support tangent(const Coord& mid,const Dual& gram) const {
        const auto& rows=bank[closest(mid)].rows;
        int64_t v[2]{},mass[2][2]{},A[2][2][15]{};
        double G[2][15]{};
        for(int s=0;s<2;s++)for(int i=0,j=0;i<5;i++)for(int h=0;h<=i;h++)
            G[s][j++]=gram[s][i][h]*(i==h?1:2)/table.matrix_unit;
        const int stride=table.cap*table.grid+1;
        for(auto& row:rows){
            int s=row.slot%2;
            double x=0.;
            for(int j=0;j<15;j++)x+=row.matrix[j]*G[s][j];
            if(row.slot>=2)x*=.25*x;
            assert(std::isfinite(x));
            if(x>table.cap+1.)continue;
            int k=std::max(row.slot>=2?table.grid/2:table.grid,int(std::round(table.grid*x)));
            if(k>=stride)continue;
            const auto& ab=table.values[row.slot*stride+k];
            for(int o=0;o<2;o++){
                const int64_t alpha=ab[o][0]*row.weight;
                const int64_t beta=ab[o][1]*row.weight;
                assert(v[o]<(1LL<<61)-alpha);
                v[o]+=alpha;
                // An input-independent check before all signed fixed-width products.
                assert((__int128)beta*row.maximum+mass[o][s]<(1LL<<61));
                mass[o][s]+=beta*row.maximum;
                for(int j=0;j<15;j++)A[o][s][j]+=beta*row.matrix[j];
            }
        }
        Support result{};
        for(int o=0;o<2;o++){
            result.intercept[o]=base[o]+double(v[o])/table.weight_unit-1.e-9;
            assert(std::abs(result.intercept[o])<1.e5);
            for(int s=0;s<2;s++)for(int i=0,j=0;i<5;i++)for(int h=0;h<=i;h++){
                double z=double(A[o][s][j++])/(double(table.weight_unit)*table.matrix_unit);
                assert(std::abs(z)<1.e5);
                result.tensor[o][s][i][h]=result.tensor[o][s][h][i]=z;
                if(i==h)result.tensor[o][s][i][i]+=1.e-9;
            }
        }
        return result;
    }
};
