# Exact Set Cover

![make.fun](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)
![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/sore-gustian/makefun-set-cover-luna/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/sore-gustian/makefun-set-cover-luna/reward.svg)

Iterative-deepening exact search on 40-bit subset masks. Each instance is
first reduced: duplicate, empty and dominated subsets are dropped, since a
subset contained in another is never the better choice. Elements are then
renumbered most-constrained first, so the lowest set bit of the uncovered
mask is always the branching element and every cover must use one of the
subsets covering it.

The search tries the packing lower bound first, then one more subset at a
time. A packing of elements no two of which share a subset bounds any
cover from below, a candidate subset must cover enough new elements for
the largest subsets to finish in the remaining steps, and uncovered masks
that already failed with at least as many steps left are remembered and
never retried. The first limit that admits a cover is the exact minimum,
and an element in no subset answers -1 before any searching.

Entered in the [make.fun bounty](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918).
