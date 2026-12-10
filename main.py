"""Exact 0/1 knapsack solver (make.fun Knapsack Blitz).

Reads the single batch file in /input/<id>.in and writes answers to
/output/<id>.out (falls back to stdin/stdout when /input is absent).

Per case it picks the cheapest exact method for that case's shape:
  * every usable item fits      -> sum of values
  * DP over capacities          -> O(n * W)
  * DP over values              -> O(n * total value)
  * meet in the middle          -> O(2^(n/2)) for small n

The DP inner loops run through map()/max/min so the per-cell work happens
in C rather than in a Python-level loop.
"""

import os
import sys
from bisect import bisect_right


def solve_capacity(ws, vs, W):
    dp = [0] * (W + 1)
    for w, v in zip(ws, vs):
        # dp[w:] = elementwise max(dp[w:], dp[:W + 1 - w] + v);
        # map stops at the shorter slice, which is exactly dp[:W + 1 - w].
        dp[w:] = map(max, dp[w:], map(v.__add__, dp))
    return dp[W]


def solve_value(ws, vs, W, total_value):
    if total_value > 200:
        # Fractional-knapsack upper bound: no answer exceeds it, so the DP
        # table only needs to reach that far. The +len margin absorbs any
        # float rounding in the bound.
        order = sorted(zip(ws, vs), key=lambda p: -p[1] / p[0])
        room = W
        bound = 0.0
        for w, v in order:
            if w <= room:
                room -= w
                bound += v
            else:
                bound += v * room / w
                break
        capped = int(bound) + len(ws) + 2
        if capped < total_value:
            total_value = capped
    inf = W + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for w, v in zip(ws, vs):
        # dp[v:] = elementwise min(dp[v:], dp[:total_value + 1 - v] + w)
        dp[v:] = map(min, dp[v:], map(w.__add__, dp))
    ans = total_value
    while dp[ans] > W:
        ans -= 1
    return ans


def subsets(ws, vs, W):
    pairs = [(0, 0)]
    for w, v in zip(ws, vs):
        pairs += [(x + w, y + v) for x, y in pairs if x + w <= W]
    return pairs


def solve_mitm(ws, vs, W):
    n = len(ws)
    h = n // 2
    left = subsets(ws[:h], vs[:h], W)
    right = subsets(ws[h:], vs[h:], W)
    right.sort()
    fw = []
    fv = []
    best = -1
    for x, y in right:
        if y > best:
            best = y
            fw.append(x)
            fv.append(y)
    ans = 0
    for x, y in left:
        cand = y + fv[bisect_right(fw, W - x) - 1]
        if cand > ans:
            ans = cand
    return ans


def solve_case(ws, vs, W, total_weight, total_value):
    if total_weight <= W:
        return total_value
    n = len(ws)
    cap_cost = n * (W + 1)
    val_cost = n * (total_value + 1)
    # Meet in the middle only competes for small n; its per-subset work is
    # Python-level, so charge it far more per unit than a C-level DP cell.
    if n <= 34:
        mitm_cost = (1 << ((n + 1) // 2)) * 24
    else:
        mitm_cost = cap_cost + val_cost + 1
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        return solve_capacity(ws, vs, W)
    if val_cost <= mitm_cost:
        return solve_value(ws, vs, W, total_value)
    return solve_mitm(ws, vs, W)


def solve(data):
    it = map(int, data.split())
    t = next(it, 0)
    out = []
    append = out.append
    for _ in range(t):
        n = next(it)
        W = next(it)
        ws = []
        vs = []
        w_append = ws.append
        v_append = vs.append
        total_weight = 0
        total_value = 0
        for _ in range(n):
            w = next(it)
            v = next(it)
            if w <= W and v:
                w_append(w)
                v_append(v)
                total_weight += w
                total_value += v
        append(str(solve_case(ws, vs, W, total_weight, total_value)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    names = []
    if os.path.isdir("/input"):
        names = [name for name in os.listdir("/input") if name.endswith(".in")]
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
