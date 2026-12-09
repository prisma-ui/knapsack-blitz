# 0/1 Knapsack Blitz -- exact solver.
#
# The brief guarantees every case meets one of four bounds (n counts the
# usable items, weight at most W, value above 0):
#   (1) n * W <= 2,000,000        -> DP over capacities
#   (2) n * total value <= 2M     -> DP over values
#   (3) n <= 30                   -> meet in the middle
#   (4) total weight <= W         -> take everything
# The solver picks the cheapest method per case, after dropping useless
# items (too heavy, value 0). DP steps run as list comprehensions, which
# keeps the big tests inside their caps on the graders.

import sys
import os
from bisect import bisect_right


def solve_case(items, W):
    # items: list of (weight, value); keep only usable ones.
    usable = [(w, v) for (w, v) in items if w <= W and v > 0]
    if not usable or W == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    # Pick the cheapest exact method the case's bound allows, by
    # estimated work: meet in the middle costs about 2^(n/2) subset
    # enumerations, each DP costs about n times its table size. A fixed
    # order would waste time, e.g. running meet in the middle on a
    # 25-item case with W = 100 when the capacity DP needs 2,500 steps.
    best = None
    best_cost = None
    if n <= 30:
        best_cost = 1 << (n // 2 + 1)
        best = 0
    if n * W <= 2000000:
        cost = n * W
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best = 1
    if n * total_v <= 2000000:
        cost = n * total_v
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best = 2
    if best == 0:
        return meet_in_middle(usable, W)
    if best == 1:
        return dp_capacity(usable, W)
    if best == 2:
        return dp_value(usable, W, total_v)
    # Every case meets one of the four bounds; if we get here the bounds
    # were computed on the pruned list, so fall back to the Pareto
    # frontier, which is exact for any case.
    return pareto(usable, W)


def dp_capacity(items, W):
    # dp[c] = best value with capacity exactly c (or at most c: dp is
    # non-decreasing, so dp[W] is the answer). One fresh list per item,
    # built by comprehension, so the inner loop runs at C speed.
    dp = [0] * (W + 1)
    for w, v in items:
        dp = [dp[c] if c < w else (dp[c] if dp[c] >= dp[c - w] + v else dp[c - w] + v)
              for c in range(W + 1)]
    return dp[W]


def dp_value(items, W, total_v):
    # dp[v] = lightest weight achieving value v (or -1 when unreachable).
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp = [dp[x] if x < v else (dp[x] if dp[x] <= dp[x - v] + w else dp[x - v] + w)
              for x in range(total_v + 1)]
    best = 0
    for x in range(total_v + 1):
        if dp[x] <= W:
            best = x
    return best


def meet_in_middle(items, W):
    # Split in two halves, enumerate every subset of each, prune each
    # half to its Pareto frontier, then match with binary search.
    half = len(items) // 2
    left = enum_subsets(items[:half], W)
    right = enum_subsets(items[half:], W)
    # right: sort by weight, keep prefix-max values.
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def enum_subsets(items, W):
    # Every subset's (weight, value), pruned to the Pareto frontier:
    # sorted by weight, strictly increasing value.
    pairs = [(0, 0)]
    for w, v in items:
        pairs = pairs + [(pw + w, pv + v) for (pw, pv) in pairs
                         if pw + w <= W]
    pairs.sort()
    out = []
    best = -1
    for w, v in pairs:
        if v > best:
            out.append((w, v))
            best = v
    return out


def pareto(items, W):
    # Frontier of (weight, value) pairs no other pair beats; exact.
    frontier = [(0, 0)]
    for w, v in items:
        merged = frontier + [(fw + w, fv + v) for (fw, fv) in frontier
                             if fw + w <= W]
        merged.sort()
        frontier = []
        best = -1
        for pw, pv in merged:
            if pv > best:
                frontier.append((pw, pv))
                best = pv
    return frontier[-1][1] if frontier else 0


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    names.sort()
    if not names:
        # No input file: the listing's free-sample check pipes the batch
        # through standard input instead, so answer that way. In grading
        # /input always holds the test file, so this never triggers there.
        data = sys.stdin.buffer.read()
        if not data:
            return
        nums = list(map(int, data.split()))
        answers = solve_batch(nums)
        sys.stdout.write("\n".join(answers) + "\n")
        return
    for in_name in names:
        with open(os.path.join(in_dir, in_name), "rb") as f:
            data = f.read()
        nums = list(map(int, data.split()))
        answers = solve_batch(nums)
        os.makedirs(out_dir, exist_ok=True)
        out_name = in_name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "w") as f:
            f.write("\n".join(answers) + "\n")


def solve_batch(nums):
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_case(items, W)))
    return answers


if __name__ == "__main__":
    main()
