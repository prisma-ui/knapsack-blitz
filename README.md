# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/prisma-ui/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/prisma-ui/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An entry for the make.fun [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty.

`main.py` (Python 3.13, standard library only) solves each 0/1 knapsack case exactly, reading the batch from `/input/<id>.in` and writing the maximum total values to `/output/<id>.out`.

The solver picks the cheapest exact method per case, because the brief guarantees every case meets one of four bounds: DP over capacities when n·W ≤ 2,000,000, DP over values when n·total value ≤ 2,000,000, meet in the middle when n ≤ 30, and taking everything when the total weight fits. Useless items (too heavy, value 0) are dropped first, and both DPs run as list comprehensions so the big tests stay inside their time caps. It passes all 4 public examples in the kit (practice test: 158ms locally against a 1.6s cap).

## Run

```sh
python3 main.py /input /output
cat /output/*.out
```
