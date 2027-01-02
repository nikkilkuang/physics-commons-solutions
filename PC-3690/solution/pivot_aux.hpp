// Find candidate D and extension centers in the physical coordinates of the full chart.
struct AuxCenters {
    struct Row {Coord coord;Dual T;};
    struct Node {int id,axis,left,right;};
    struct Neighbors {
        int n=0;
        std::array<int,10> ids{};
        std::array<double,10> dist{};
        void add(int id,double v){
            if(n==10&&v>=dist[9])return;
            int k=std::min(n,9);
            while(k>0 && v<dist[k-1]){dist[k]=dist[k-1];ids[k]=ids[k-1];k--;}
            dist[k]=v;ids[k]=id;n=std::min(10,n+1);
        }
    };
    std::vector<Row> rows;
    std::vector<Node> nodes;
    int root=-1;
    void load(const std::string& path){
        std::ifstream in(path,std::ios::binary);
        uint32_t types=0,num=0;
        in.read(reinterpret_cast<char*>(&types),4);in.read(reinterpret_cast<char*>(&num),4);
        assert(in&&types==4&&num>0&&num<=300000);
        double scale[4][2];in.read(reinterpret_cast<char*>(scale),sizeof(scale));
        rows.resize(num);
        for(auto& row:rows){
            int32_t kind;int16_t gram[15],adj[15];
            in.read(reinterpret_cast<char*>(&kind),4);
            in.read(reinterpret_cast<char*>(gram),sizeof(gram));in.read(reinterpret_cast<char*>(adj),sizeof(adj));
            in.read(reinterpret_cast<char*>(row.coord.data()),15*sizeof(double));
            assert(in&&kind>=0&&kind<4);
            for(int i=0,k=0;i<5;i++)for(int j=0;j<=i;j++,k++){
                row.T[0][i][j]=row.T[0][j][i]=scale[kind][0]*adj[k];
                row.T[1][i][j]=row.T[1][j][i]=scale[kind][1]*gram[k];
            }
        }
        assert(in.peek()==std::char_traits<char>::eof());
        std::vector<int> order(num);for(int i=0;i<(int)num;i++)order[i]=i;
        nodes.reserve(num);root=build(order,0,num);
    }
    int build(std::vector<int>& order,int a,int b){
        if(a==b)return -1;
        Coord low,high;low.fill(1.e40);high.fill(-1.e40);
        for(int i=a;i<b;i++)for(int j=0;j<15;j++){
            double v=rows[order[i]].coord[j];low[j]=std::min(low[j],v);high[j]=std::max(high[j],v);
        }
        int axis=0;for(int j=1;j<15;j++)if(high[j]-low[j]>high[axis]-low[axis])axis=j;
        int m=(a+b)/2;
        std::nth_element(order.begin()+a,order.begin()+m,order.begin()+b,[&](int i,int j){
            if(rows[i].coord[axis]==rows[j].coord[axis])return i<j;
            return rows[i].coord[axis]<rows[j].coord[axis];});
        int id=nodes.size();nodes.push_back({order[m],axis,-1,-1});
        nodes[id].left=build(order,a,m);nodes[id].right=build(order,m+1,b);
        return id;
    }
    void search(int q,const Coord& z,Neighbors& n,int& remaining)const{
        if(q<0||remaining<=0)return;
        remaining--;
        const auto& node=nodes[q];
        double d=0.,diff=z[node.axis]-rows[node.id].coord[node.axis];
        for(int j=0;j<15;j++){double h=z[j]-rows[node.id].coord[j];d+=h*h;}
        n.add(node.id,d);
        search(diff<0?node.left:node.right,z,n,remaining);
        if(n.n<10||diff*diff<n.dist[9])search(diff<0?node.right:node.left,z,n,remaining);
    }
    Neighbors query(const Coord& mid,int budget)const{
        Neighbors n;if(root<0)return n;
        Coord z;
        for(int i=0;i<5;i++)z[i]=std::log(mid[i]);
        for(int i=5;i<15;i++)z[i]=1.3*mid[i];
        search(root,z,n,budget);
        return n;
    }
};
