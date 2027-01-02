// Numerical profiles of the squared normal distance to a reflection.
// Only the fixed-dimensional experimental traversal enables this header.
struct NormalDistance {
    struct Direction { Vec mid{}, rad{}; };
    const ReflectionBank& bank;
    const Frame& frame;
    std::array<std::vector<Direction>,2> images;
    Vec pmin{},pmax{};

    NormalDistance(const ReflectionBank& b,const Frame& f):bank(b),frame(f) {
        for (int i=0;i<5;i++) {
            pmin[i]=f.box.l[i];
            pmax[i]=f.box.h[i];
        }
        for (int side=0;side<2;side++) {
            auto& dest=images[side];
            dest.reserve(b.vec[side].size());
            for (const Vec& v:b.vec[side]) {
                Direction z;
                for (int i=0;i<5;i++) {
                    z.mid[i]=v[i];
                    if (side==0) {
                        for (int j=i+1;j<5;j++) {
                            z.mid[i]+=f.n[0][i][j]*v[j];
                            z.rad[i]+=f.dr[0][i][j]*std::abs(v[j]);
                        }
                    } else {
                        for (int j=0;j<i;j++) {
                            z.mid[i]-=f.n[0][j][i]*z.mid[j];
                            z.rad[i]+=std::abs(f.n[0][j][i])*z.rad[j]+
                                      f.dr[0][j][i]*(std::abs(z.mid[j])+z.rad[j]);
                        }
                    }
                }
                dest.push_back(z);
            }
        }
    }

    // For v^t u = 2 and lambda>0, the sum is
    // H[u]/lambda + lambda G[v] - 4, at fixed positive metric pivots.
    double residual(const PairChoice& pair)const {
        const auto& a=images[0][pair.u];
        const auto& b=images[1][pair.v];
        double dot=0.,out=0.;
        for (int j=0;j<5;j++) dot+=bank.vec[0][pair.u][j]*bank.vec[1][pair.v][j];
        assert(std::abs(dot)==2.);
        const double orient=dot/2;
        for (int i=0;i<5;i++) {
            double bound=0.;
            for (double p:{pmin[i],pmax[i]}) {
                const double t=p/pair.lambda;
                const double absmax=std::abs(t*a.mid[i]-orient*b.mid[i])+t*a.rad[i]+b.rad[i];
                bound=std::max(bound,absmax*absmax/t);
            }
            out+=bound;
        }
        return out+1.e-9;
    }

    // A changed pair or scaling cannot invalidate a successful upper bound.
    double best(const std::vector<PairChoice>& choices)const {
        double smallest=1.e20;
        for (auto p:choices) {
            const double initial=p.lambda;
            for(double factor:{1.,.96,1.04}) {
                p.lambda=initial*factor;
                smallest=std::min(smallest,residual(p));
            }
        }
        return smallest;
    }
};
