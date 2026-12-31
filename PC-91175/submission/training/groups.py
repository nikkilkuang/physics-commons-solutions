"""Settings of the groups of final networks: a two-level design with 64 groups.

Every option below has two values. In our tests with held-out training events none of the two was clearly better for a single training. Each value occurs in half of the groups, and every combination of the values of two or three options occurs equally often (a regular two-level design of resolution IV, as in screening experiments). So the groups differ in many independent ways. Nothing in this table was selected by the limit of a single group.

Rule: group r (0 to 63) has the second value of an option if the numbers r and `column`, written in binary, have an odd number of ones in common; otherwise it has the first value. The columns are the numbers from 1 to 63 with an odd number of ones. They were given to the options by one random permutation (numpy, default_rng(2100)), before the first network of the screening runs was trained; the same generator decided which value of an option is called the first."""

OPTIONS = (                                                # name, first value, second value, column
    # training
    ('steps', 12500, 8000, 1),
    ('signal', 96, 176, 14),                               # events per batch: signal, real background, mixed background
    ('real', 192, 320, 61),
    ('mixed', 480, 832, 61),                               # one option together with 'real', therefore the same column
    ('share_mixed', .92, .65, 44),                         # share of the mixed events in the background weight
    ('bank', 0, 1, 52),                                    # recipe of the mixed events: 0 with event weights and cross-fitting, 1 without both (train.py, SETTINGS['mixing'])
    ('prior', .06, .16, 55),                               # sum of the signal weights / sum of the background weights in the loss
    ('own_share', None, .7, 28),                           # every network draws from its own random 70% of the signal events and of the real background events; the mixed events are not limited
    ('soft', .4, .1, 4),                                   # share of the events in which soft jets are removed at random
    ('jitter', .02, 0., 22),                               # small random changes of all jets
    # optimizer
    ('lr', .002, .0045, 62),
    ('flat', .5, None, 32),                                # learning rate constant in the first half, then falling linearly (None: half a cosine)
    ('floor', .2, .01, 37),                                # lowest learning rate / highest learning rate
    ('muon', .007, .014, 21),
    ('muon_decay', .005, .05, 56),
    ('momentum', .97, .92, 7),
    ('smallest', 6, 16, 19),                               # matrices with at least so many rows and columns are trained by Muon
    ('average', 0., .998, 38),                             # running mean of the parameters
    # network
    ('net.L', 3, 5, 47),
    ('net.H', 4, 8, 11),
    ('net.h', 88, 176, 31),
    ('net.drop', .12, .24, 16),
    ('net.drop_head', .1, .3, 42),
    ('net.drop_attention', .1, 0., 41),
    ('net.skip', .1, 0., 49),
    ('net.hide', .1, 0., 59),
    ('net.gated', False, True, 50),
    ('net.cosine', False, True, 8),
    ('net.quiet', True, False, 26),
    ('net.scale', 1., 2., 13),
    ('net.pair_values', 16, 0, 35),
    ('net.sum_pairings', False, True, 25))


def group(r):
    out = dict(net={})
    for name, first, second, column in OPTIONS:
        value = second if bin(r & column).count('1') % 2 else first
        if name.startswith('net.'): out['net'][name[4:]] = value
        else: out[name] = value
    return out


GROUPS = [group(r) for r in range(64)]
