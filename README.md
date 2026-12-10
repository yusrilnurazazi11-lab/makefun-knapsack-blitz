# makefun-knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yusrilnurazazi11-lab/makefun-knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/yusrilnurazazi11-lab/makefun-knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in one Python 3.13 program, standard library only.
It reads the batch in `/input/<id>.in` and writes one optimal value per case
to `/output/<id>.out`.

Per case it picks the cheapest exact method for that case's shape: sum of
values when every usable item fits, DP over capacities, DP over values
(capped by the fractional-knapsack upper bound), or meet in the middle for
small item counts. The DP inner loops run through `map`/`max`/`min` so the
per-cell work happens in C instead of a Python-level loop.

## Run it

```sh
python3 main.py < cases.in
```

(with no `/input` directory it reads standard input and writes standard
output; in the grader it reads `/input/<id>.in` and writes `/output/<id>.out`)

---

<sub>Entered on [make.fun](https://make.fun/) for the
[0/1 Knapsack Blitz bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).</sub>
