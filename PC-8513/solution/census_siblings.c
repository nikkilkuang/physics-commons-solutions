/* Batch the positive vertex recurrence for consecutive extensions of one parent. */
#define chrom_batch chrom_batch_ordinary
#include "census_kernel.c"
#undef chrom_batch

#ifndef SIBLING_MIN
#define SIBLING_MIN 16
#endif

#ifndef SIBLING_PARENT_LIMIT
#define SIBLING_PARENT_LIMIT 15
#endif
enum { MAX_PARENT = SIBLING_PARENT_LIMIT };
static Poly quotient_value[1u << MAX_PARENT];
static uint32_t quotient_epoch[1u << MAX_PARENT];
static uint32_t current_epoch;
static Mask parent_adjacency[LIMIT];
static int parent_edge_count;

static int same_parent(const unsigned char *a, const unsigned char *b, int bits) {
    int bytes = bits / 6;
    int leftover = bits % 6;
    if (memcmp(a + 1, b + 1, bytes) != 0) return 0;
    if (!leftover) return 1;
    int different = (a[1 + bytes] - 63) ^ (b[1 + bytes] - 63);
    return (different >> (6 - leftover)) == 0;
}

static int parse_parent(const unsigned char *data, int order) {
    int position = 0;
    memset(parent_adjacency, 0, sizeof(parent_adjacency));
    parent_edge_count = 0;
    for (int v = 1; v < order; ++v) {
        for (int u = 0; u < v; ++u, ++position) {
            int word = data[1 + position / 6] - 63;
            if (word < 0 || word > 63) return 0;
            if ((word << (position % 6)) & 32) {
                parent_adjacency[u] |= 1u << v;
                parent_adjacency[v] |= 1u << u;
                ++parent_edge_count;
            }
        }
    }
    if (++current_epoch == 0) {
        memset(quotient_epoch, 0, sizeof(quotient_epoch));
        ++current_epoch;
    }
    return 1;
}

/* group is empty or independent. Its full bit mask is the key in this parent. */
static const Poly *parent_quotient(int order, Mask group, Mask neighbors) {
    if (quotient_epoch[group] == current_epoch) return &quotient_value[group];
    Mask active = (1u << order) - 1;
    if (!group) {
        chrom(active, parent_adjacency, order, &quotient_value[0]);
    } else {
        Mask rep = first(group);
        Mask next = (active ^ group) | rep;
        Mask rows[LIMIT];
        memcpy(rows, parent_adjacency, sizeof(rows));
        rows[ix(rep)] = neighbors;
        for (Mask rest = neighbors; rest; rest &= rest - 1)
            rows[ix(rest)] |= rep;
        chrom(next, rows, order - size(group) + 1, &quotient_value[group]);
    }
    quotient_epoch[group] = current_epoch;
    return &quotient_value[group];
}

static int extension(const unsigned char *data, int n, int64_t *out) {
    int order = n - 1;
    int position = order * (order - 1) / 2;
    Mask neighbors = 0;
    for (int u = 0; u < order; ++u, ++position) {
        int word = data[1 + position / 6] - 63;
        if (word < 0 || word > 63) return 3;
        if ((word << (position % 6)) & 32) neighbors |= 1u << u;
    }
    int d = size(neighbors);
    int m = parent_edge_count + d;
    if (m > MAX_EDGES) return 4;
    const Poly *base = parent_quotient(order, 0, 0);
    Poly result;
    result.a[0] = d * base->a[0];
    for (int i = 1; i < WIDTH; ++i)
        result.a[i] = base->a[i - 1] + d * base->a[i];
    for (Mask group = neighbors; group; group = (group - 1) & neighbors) {
        if (group == first(group)) continue;
        Mask united = 0;
        for (Mask rest = group; rest; rest &= rest - 1)
            united |= parent_adjacency[ix(rest)];
        if (!(group & united))
            add_poly(&result, parent_quotient(order, group, united));
    }
    for (int i = 0; i <= n; ++i)
        out[i] = ((n-i) & 1) ? -(int64_t)result.a[i] : result.a[i];
    return out[n] == 1 && out[n - 1] == -m ? 0 : 5;
}

int chrom_batch(const unsigned char *data, int n, int count, int64_t *out) {
    if (n < 2 || n > MAX_PARENT + 1 || n > LIMIT || count < 0)
        return chrom_batch_ordinary(data, n, count, out);
#ifdef CHROM_BASE9
    if (!base9_ids) return 6;
#endif
    int width = (n * (n - 1) / 2 + 5) / 6 + 2;
    int prefix = (n - 1) * (n - 2) / 2;
    for (int start = 0; start < count;) {
        const unsigned char *first_row = data + (size_t)start * width;
        int end = start + 1;
        while (end < count && same_parent(first_row, data + (size_t)end * width, prefix))
            ++end;
        if (end - start < SIBLING_MIN) {
            int rc = chrom_batch_ordinary(first_row, n, end - start, out + (size_t)start * (n + 1));
            if (rc) return rc;
        } else {
            if (!parse_parent(first_row, n - 1)) return 3;
            for (int j = start; j < end; ++j) {
                const unsigned char *row = data + (size_t)j * width;
                if (row[0] != n + 63 || row[width - 1] != '\n') return 2;
                int rc = extension(row, n, out + (size_t)j * (n + 1));
                if (rc) return rc;
            }
        }
        start = end;
    }
    return 0;
}
