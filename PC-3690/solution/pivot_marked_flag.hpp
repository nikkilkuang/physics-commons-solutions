// Projected length inequalities with the first two columns spanning a least plane.
struct MarkedFlag {
    const Domain& d;
    Box& box;
    std::array<std::array<int,5>,5> axes{};
    static constexpr double q=79./64.;

    MarkedFlag(const Domain& d,Box& b):d(d),box(b) {
        assert(d.shear==10);
        for(int k=0;k<10;k++)axes[d.axes[k][0]][d.axes[k][1]]=5+k;
    }
    Range entry(int j)const{return {box.l[j],box.h[j]};}
    static Range divide(Range a,Range b){
        assert(b.l*b.h>0.);
        return range_mul(a,{lower(1./b.h),higher(1./b.l)});
    }
    bool condition(bool dual,int i,const std::array<int,5>& v) {
        int first=dual?0:i+1,past=dual?i:5;
        Range component[5]{},phase{},term[5]{};
        double squared[5]{},weight[5]{},total=0.;
        for(int j=first;j<past;j++){
            component[j]={double(v[j]),double(v[j])};
            if(dual){
                for(int h=0;h<j;h++)
                    component[j]=range_sub(component[j],range_mul(entry(axes[h][j]),component[h]));
            }else{
                for(int h=j+1;h<5;h++)if(v[h])
                    component[j]=range_add(component[j],range_scale(v[h],entry(axes[j][h])));
            }
            weight[j]=dual?higher(1./box.l[j]):box.h[j];
            double z=highabs(component[j]);
            squared[j]=higher(z*z);
            total=higher(total+higher(weight[j]*squared[j]));
            term[j]=dual?range_mul(entry(axes[j][i]),component[j]):range_scale(v[j],entry(axes[i][j]));
            phase=range_add(phase,term[j]);
        }
        double goal;
        if(!dual)goal=i==0?q:box.l[i];
        else if(i==4)goal=q;
        else if(i==3){
            goal=std::max(lower(1./higher(box.h[2]*box.h[3])),
                          lower(lower(box.l[0]*box.l[1])*box.l[4]));
        }else goal=lower(1./box.h[i]);
        double g=lower(goal-total);
        double own=dual?higher(1./box.l[i]):box.h[i];
        double max_dist=circle_range(phase).h;
        double radius2=higher(max_dist*max_dist);
        if(higher(total+higher(own*radius2))<goal)return false;
        if(g>0.){
            Range hull;
            double floor=lower(std::sqrt(std::max(0.,lower(g/own))));
            if(!push_circle(phase,floor,hull))return false;
            for(int j=first;j<past;j++){
                Range coef=dual?component[j]:Range{double(v[j]),double(v[j])};
                if(lowabs(coef)<1.e-6)continue;
                Range rest{};
                for(int h=first;h<past;h++)if(h!=j)rest=range_add(rest,term[h]);
                int a=dual?axes[j][i]:axes[i][j];
                if(!update_range(box,a,divide(range_sub(hull,rest),coef)))return false;
            }
        }
        if(!dual && i>0){
            if(!update_range(box,i,{0.,higher(total/lower(1.-radius2))}))return false;
        }else if(dual && i<3){
            if(total<=0.)return false;
            if(!update_range(box,i,{lower(lower(1.-radius2)/total),1.e100}))return false;
        }else if(dual && i==3){
            double delta=lower(lower(1./box.h[2])-radius2);
            if(delta>0. && (total<=0. || !update_range(box,3,{lower(delta/total),1.e100})))return false;
        }else if(g>0.){
            if(dual){
                if(!update_range(box,i,{0.,higher(radius2/g)}))return false;
            }else if(radius2<=0. || !update_range(box,i,{lower(g/radius2),1.e100}))return false;
        }
        double needed=lower(goal-higher(own*radius2));
        if(needed<=0.)return true;
        for(int j=first;j<past;j++){
            if(squared[j]<=0.)continue;
            double other=0.;
            for(int h=first;h<past;h++)if(j!=h)other=higher(other+higher(weight[h]*squared[h]));
            double delta=lower(needed-other);
            if(delta<=0.)continue;
            if(dual){
                if(!update_range(box,j,{0.,higher(squared[j]/delta)}))return false;
            }else if(!update_range(box,j,{lower(delta/squared[j]),1.e100}))return false;
        }
        return true;
    }
    bool narrow(){
        box.l[0]=std::max(q,box.l[0]);box.h[4]=std::min(higher(1./q),box.h[4]);
        if(box.l[0]>box.h[0]||box.l[4]>box.h[4])return false;
        for(int depth=1;depth<5;depth++){
            int count=1;for(int j=0;j<depth;j++)count*=3;
            for(int code=0;code<count;code++){
                int t=code,sign=0;
                std::array<int,5> f{},g{};
                for(int j=0;j<depth;j++){
                    int c=t%3-1;t/=3;
                    f[5-depth+j]=g[j]=c;
                    if(!sign)sign=c;
                }
                if(sign!=1)continue;
                if(!condition(false,4-depth,f)||!condition(true,depth,g))return false;
            }
        }
        return true;
    }
};
