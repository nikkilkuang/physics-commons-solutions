// At a global minimizer, a nearby determinant-one transvection has a bounded energy increase.
struct MarkedDisplacement {
    struct Dir {Vec v{};int i,j,sign;};
    struct Pair {int u,v;double scale=0.;};
    std::vector<Dir> dirs;
    std::vector<Pair> pairs;
    std::array< std::array<double,25>,2> upper{};
#ifdef PIVOT_SHIFT_AUDIT
    mutable int audit_u=-1,audit_v=-1;
    mutable double audit_step=0.,audit_scale=0.,audit_penalty=0.;
#endif
    MarkedDisplacement(){
        for(int i=0;i<5;i++){
            Dir x{{},i,-1,0};x.v[i]=1.;dirs.push_back(x);
            for(int j=i+1;j<5;j++)for(int sign:{1,-1}){
                Dir y{{},i,j,sign};y.v[i]=1.;y.v[j]=sign;dirs.push_back(y);
            }
        }
        assert(dirs.size()==25);
        for(int i=0;i<25;i++)for(int j=0;j<25;j++){
            int dot=0;for(int k=0;k<5;k++)dot+=dirs[i].v[k]*dirs[j].v[k];
            if(!dot)pairs.push_back({i,j});
        }
    }
    void reset(const Frame& f){
        for(int s=0;s<2;s++)for(int i=0;i<25;i++){
            Probe p{0,0.,dirs[i].v};upper[s][i]=projected(f,p,s,0);
        }
        for(auto& p:pairs)p.scale=higher(std::sqrt(higher(2.*higher(upper[0][p.u]*upper[1][p.v]))));
    }
    static double quad(const Mat& t,const Dir& d,bool lower_triangle){
        double v=t[d.i][d.i];
        if(d.j>=0)v+=t[d.j][d.j]+2.*d.sign*(lower_triangle?t[d.j][d.i]:t[d.i][d.j]);
        return v;
    }
    static double bilinear(const Mat& d,const Dir& u,const Dir& v){
        double z=d[u.i][v.i];
        if(u.j>=0)z+=u.sign*d[u.j][v.i];
        if(v.j>=0)z+=v.sign*d[u.i][v.j];
        if(u.j>=0&&v.j>=0)z+=(u.sign*v.sign)*d[u.j][v.j];
        return z;
    }
    static double penalty(double radius,int obj){
        const int m=obj?10:30,b=obj?133:394,u=obj?200:531;
        double r2=higher(radius*radius),r3=higher(r2*radius),r4=higher(r2*r2);
        return higher(higher(higher((m*.5)*r2)+higher(higher(b*r3)/6.))+higher(higher(u*r4)/24.));
    }
    bool propose(const Dual& gram,const Dual& t,double threshold,int obj,HullRow& row)const{
        MARKED_TIME("stationary_shift");
        Mat residual{};
        for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int k=0;k<5;k++)
            residual[i][j]+=gram[0][std::max(i,k)][std::min(i,k)]*t[0][k][j]
                              -t[1][i][k]*gram[1][std::max(k,j)][std::min(k,j)];
        double vT[25],uT[25],vG[25],uH[25];
        for(int k=0;k<25;k++){
            vT[k]=quad(t[0],dirs[k],false);uT[k]=quad(t[1],dirs[k],false);
            uH[k]=quad(gram[0],dirs[k],true);vG[k]=quad(gram[1],dirs[k],true);
        }
        double best=.0004,step=0.,cost=0.;Pair pick{};
        for(auto pair:pairs){
            int i=pair.u,j=pair.v;
            double d=pair.scale;if(!(d>0.))continue;
            double a=bilinear(residual,dirs[i],dirs[j])/d,curv=(vT[j]*uH[i]+uT[i]*vG[j])/(d*d);
            int m=obj?10:30,b=obj?133:394,u=obj?200:531;
            if(a*a<best*(curv+.5*m))continue;
            double h=std::min(.249,2.*std::abs(a)/std::max(.001,m+2.*curv));
            for(int it=0;it<2;it++){
                double w=((u/6.)*h+b*.5)*h+(m+2.*curv);
                h=std::clamp(h-(h*w-2.*std::abs(a))/std::max(.001,m+2.*curv+b*h+(u*.5)*h*h),0.,.249);
            }
            double z=std::round(-std::copysign(h/d,a)*65536.)/65536.;
            if(!z)continue;
            double radius=higher(d*std::abs(z));
            if(radius>.25)continue;
            double allowed=radius*radius*(.5*m+radius*(b/6.+radius*u/24.));
            double gain=-2.*z*d*a-z*z*d*d*curv-allowed;
            if(gain>best){best=gain;step=z;pick=pair;}
        }
        if(!step)return false;
        cost=penalty(higher(pick.scale*std::abs(step)),obj);
#ifdef PIVOT_SHIFT_AUDIT
        audit_u=pick.u;audit_v=pick.v;audit_step=step;audit_scale=pick.scale;audit_penalty=cost;
#endif
        Dual out{};double mass=1.;
        const auto& u=dirs[pick.u].v;const auto& v=dirs[pick.v].v;
        for(int s=0;s<2;s++){
            const auto& a=s?v:u;const auto& b=s?u:v;double h=s?-step:step;
            Vec prod{};double square=0.;
            for(int i=0;i<5;i++)for(int j=0;j<5;j++){
                prod[i]+=t[s][i][j]*b[j];mass+=std::abs(t[s][i][j]);
            }
            for(int i=0;i<5;i++)square+=prod[i]*b[i];
            for(int i=0;i<5;i++)for(int j=0;j<=i;j++)
                out[s][j][i]=out[s][i][j]=t[s][i][j]+h*(a[i]*prod[j]+a[j]*prod[i])
                                                 +(h*h*square)*a[i]*a[j];
        }
        for(auto& m:out)for(int i=0;i<5;i++)m[i][i]+=0x1p-37*mass;
        double bound=threshold-cost-1.e-9*(1.+std::abs(threshold)+cost);
        row={HullVector::of(out,true),bound,obj?.4:1.,4};
        return true;
    }
};
