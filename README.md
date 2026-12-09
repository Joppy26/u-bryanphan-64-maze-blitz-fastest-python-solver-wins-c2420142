# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Joppy26/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Joppy26/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) solves a batch of grid mazes.
It reads the batch from `/input/<id>.in` and writes one answer line per maze
to `/output/<id>.out`: the minimum number of 4-directional steps from `S`
to `E`, or `-1` if `E` cannot be reached.

## Approach

Bidirectional breadth-first search over a flat grid padded with walls, so
the hot loop needs no bounds checks and the grid never wraps at its edges:

1. **Flat padded grid** — each maze is copied once into a bytearray with a
   one-cell wall border; neighbours are the flat indices `u-1`, `u+1`,
   `u-W`, `u+W`.
2. **Two-sided search** — one int list records per cell `0` unvisited, a
   positive value for the distance from `S` (+1), a negative value for the
   distance from `E` (+1). Each step expands one layer from the side with
   the smaller frontier.
3. **Early stop** — a neighbour already visited by the other side gives a
   candidate path length; the best candidate is kept, and the search stops
   once the two frontier depths sum to at least the best candidate, since
   no undiscovered path can be shorter. If a side's frontier empties with
   no candidate, the maze is unreachable (`-1`).

The solver is fully deterministic — same input, byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
