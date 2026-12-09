# shortest-path-01

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/AgusPKusuma/shortest-path-01/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/AgusPKusuma/shortest-path-01/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

An exact single-source shortest path solver for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty. Every answer is the exact least total weight of a directed path — or -1 when unreachable — using exact Python integers (answers can pass 2^53), never floats. One Dijkstra per distinct query source, stopping as soon as that source's targets are settled, over a flat CSR adjacency; queries are grouped by source and identical (s, t) pairs answered once. When every edge weight is at most 2, Dial's circular-bucket algorithm replaces the binary heap. Pure Python 3.13, standard library only, one file, no network.

Verified against all kit examples (byte-exact, including the 10,000-query practice test), against brute force on 300 random small graphs plus a big-weight chain, and on stress graphs mimicking every hidden test shape (fan-out hub, long chain, road grid, repeated pairs, many sources, 0/1/2 weights, no edges) — all correct, with the slowest local run about 0.24 s against caps of 0.6–1.65 s.

## Run it

```sh
python3 main.py < case.in
```

In the grading sandbox the program reads the case from the file in `/input` and writes its answers to the matching file in `/output`; outside the sandbox it reads the case from standard input and writes the answers, one per line, to standard output. The input is a first line `N M Q`, then M lines `u v w` (a directed edge), then Q lines `s t` (a query).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
