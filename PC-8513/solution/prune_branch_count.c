/* Branch count cannot decrease when geng adds a vertex. */
#include "nauty.h"
#include <stdlib.h>

#ifndef BRANCH_LIMIT
#define BRANCH_LIMIT 9
#endif

int prune_branch_count(graph *g, int n, int maxn)
{
#ifndef USE_EXTENSION_DEGREE
    (void)maxn;
    if (n <= BRANCH_LIMIT) return 0;
#endif
    if (n > WORDSIZE) abort();
    int branches = 0;
    for (int v = 0; v < n; ++v) {
        if (POPCOUNT(g[v]) >= 3 && ++branches > BRANCH_LIMIT) return 1;
    }
#ifdef USE_EXTENSION_DEGREE
    /* geng's next vertex has degree at least the previous maximum. Every
       remaining new vertex is a branch once the maximum has reached three. */
    if (branches && branches + maxn - n > BRANCH_LIMIT) return 1;
#endif
    return 0;
}
