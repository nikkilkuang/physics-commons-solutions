#ifdef MARKED_TIMING
#include <chrono>
#include <map>
struct MarkedClock {
    static inline std::map<std::string,std::pair<double,uint64_t>> times;
    using Clock=std::chrono::steady_clock;
    const char* name;Clock::time_point start=Clock::now();
    explicit MarkedClock(const char* s):name(s){}
    ~MarkedClock(){auto& a=times[name];a.first+=std::chrono::duration<double>(Clock::now()-start).count();a.second++;}
};
#define MARKED_TIME(tag) MarkedClock measured_time(tag)
#else
#define MARKED_TIME(tag)
#endif
