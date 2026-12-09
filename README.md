# Shortest Path Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kopler12/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Kopler12/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest path solver in Python 3.13 (standard library
only), built for the make.fun competition
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## How it works

`main.py` reads the single case from `/input/<id>.in` and writes one answer
per query to `/output/<id>.out` (it never reads stdin or writes answers to
stdout).

- **Fast parsing:** the whole input file is read at once and split into
  integers in one pass.
- **Dijkstra once per distinct source** (`heapq`, binary heap) instead of
  once per query. Queries are grouped by source, then by target, so
  duplicate query pairs are answered from the same run.
- **Early stop:** each Dijkstra run ends as soon as every target asked
  from that source has been settled (popped from the heap with its final
  distance).
- **Exact integers:** all arithmetic uses Python integers, so answers
  beyond 2^53 (up to ~10^16) stay exact — no floats anywhere.
- **No per-source O(N) reset:** distances live in versioned arrays
  (a stamp per source), so sources with a small reach cost only their
  reach, not the whole graph.
- Handles parallel edges, self-loops, zero-weight edges and zero-weight
  cycles, and `s == t` (answer `0`) without a search; unreachable targets
  answer `-1`.

## Layout

- `main.py` — the solver (entrypoint)
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
