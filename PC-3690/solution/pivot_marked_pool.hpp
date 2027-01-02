// Build adaptive finite charge lists using only the already audited integral labels.
// This header is included in MarkedEnergy. All selection distances are proposals.
using Key=std::array<int,11>;
struct Crop {std::array<double,30> gram{};int id=0;};
std::vector<Row> pool;
std::vector<Key> keys;
std::vector<Crop> crops;
int crop_position=0;
double crop_radius=.62,crop_area=2.7;

static int triangle(int i,int j){
    if(i<j)std::swap(i,j);
    return i*(i+1)/2+j;
}
static std::array<int,5> column_from_square(const RationalTangents::Counts& a){
    std::array<int,5> v{};
    int i=0;while(i<5 && !a[triangle(i,i)])i++;
    if(i==5)return v;
    int n=int(std::sqrt(double(a[triangle(i,i)]))+.5);
    assert(n>0&&n*n==a[triangle(i,i)]);
    for(int j=0;j<5;j++){
        int z=a[triangle(i,j)];assert(z%n==0);v[j]=z/n;
    }
    return v;
}
static Key label(const RationalTangents::Row& a){
    Key k{};k[0]=a.slot;auto x=column_from_square(a.xx);
    if(a.slot<2){
        assert(a.den==1);for(int j=0;j<5;j++)k[1+j]=x[j];
    }else{
        auto y=column_from_square(a.yy);
        for(int i=0,n=1;i<5;i++)for(int j=i+1;j<5;j++,n++){
            int z=x[i]*y[j]-x[j]*y[i];assert(z%a.den==0);k[n]=z/a.den;
        }
    }
    int first=1;while(first<11&&!k[first])first++;assert(first<11);
    if(k[first]<0)for(int j=1;j<11;j++)k[j]=-k[j];
    return k;
}
void prepare_pool(const RationalTangents& r,double area){
    std::map<Key,int> seen;crop_area=area;
    for(const auto& list:r.lists)for(const auto& a:list){
        Key key=label(a);
        auto [it,created]=seen.emplace(key,int(pool.size()));
        if(!created){assert(pool[it->second].weight==a.weight);continue;}
        Row z{};z.slot=a.slot;z.weight=a.weight;z.den=a.den;z.maximum=a.maximum;
        for(int k=0;k<15;k++){z.xx[k]=a.xx[k];z.yy[k]=a.yy[k];z.xy[k]=a.xy[k];}
        keys.push_back(key);pool.push_back(z);
    }
    assert(pool.size()==16652 && keys.size()==pool.size());
    crops.reserve(24);
}
int select_crop(const std::array<double,30>& gram,bool force){
    if(!force){
        double radius=crop_radius*crop_radius;int near=-1;
        for(const auto& c:crops){
            double d=0.;for(int k=0;k<30;k++){double h=c.gram[k]-gram[k];d+=h*h;}
            if(d<radius){near=c.id;radius=d;}
        }
        if(near>=0)return near;
    }
    double forms[4][10][10]{};
    for(int s=0;s<2;s++){
        for(int i=0;i<5;i++)for(int j=0;j<5;j++)forms[s][i][j]=gram[15*s+triangle(i,j)];
        for(int i=0,a=0;i<5;i++)for(int j=i+1;j<5;j++,a++)
            for(int h=0,b=0;h<5;h++)for(int k=h+1;k<5;k++,b++)
                forms[s+2][a][b]=forms[s][i][h]*forms[s][j][k]-forms[s][i][k]*forms[s][j][h];
    }
    int pos;
    if(crops.size()<24){
        pos=crops.size();crops.push_back({gram,int(templates.size())});templates.emplace_back();
    }else{
        pos=crop_position;crop_position=(crop_position+1)%int(crops.size());crops[pos].gram=gram;
    }
    const int id=crops[pos].id;
    auto& rows=templates[id];rows.clear();
    for(size_t k=0;k<keys.size();k++){
        const auto& key=keys[k];int s=key[0],n=s<2?5:10;double q=0.;
        for(int i=0;i<n;i++)if(key[1+i]){
            double v=forms[s][i][i]*key[1+i];
            for(int j=0;j<i;j++)if(key[1+j])v+=2.*forms[s][i][j]*key[1+j];
            q+=key[1+i]*v;
        }
        if(q>(s<2?2.*crop_area:crop_area*crop_area))continue;
        rows.push_back(pool[k]);if(rows.size()==9999)break;
    }
    return id;
}
