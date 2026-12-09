[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zonzonbk88/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zonzonbk88/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

Exact shortest-path solver for batches of grid mazes in pure Python 3.13 (stdlib only).

## Run

The program reads the test batch from `/input/<id>.in` and writes one answer per maze to `/output/<id>.out` (standard input is closed and standard output is not read when graded; a stdin/stdout fallback is kept only for the listing's sample check).

Input: line 1 is `T` (1..64); each maze has a line `R C` followed by `R` lines of `C` characters (`.` open, `#` wall, `S` start, `E` exit). Output: one line per maze, the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

## Algorithm

Lockstep bidirectional BFS on a flat grid padded with a wall border (so neighbour checks need no bounds tests): one `bytearray` holds wall / visited-from-S / visited-from-E bits, two distance lists, plain-list queues with head pointers. One layer from `S`, then one from `E`, alternating; the first turn where the frontiers meet yields the optimum. Fast byte-token parsing (`data.split()`, `bytes.translate` wall masks, `bytes.find` for `S`/`E`).

## Tests

Passes all three kit examples byte-exact against the reference outputs in file mode (ex1-brief, ex2-edges, p1-practice — 40 mazes, ~212k cells, ~59 ms locally including interpreter startup). Stress-tested against a slow reference BFS on generated open, serpentine, dense-wall, unreachable-pocket, corridor and braided mazes. Locally ~0.63x the time of a plain single-direction reference BFS on the practice test.
