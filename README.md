# Maze Blitz 14 Dec C — bidirectional bitset BFS

[![make.fun competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-c/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/gshop0164-commits/maze-blitz-14dec-c/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty "64-Maze Blitz: Fastest Python Solver Wins".

`main.py` (Python 3.13, standard library only) reads the batch of mazes
from the only file in `/input` (or `MAKEFUN_INPUT_DIR`) and writes one
answer per maze to `/output` (or `MAKEFUN_OUTPUT_DIR`): the fewest
4-directional steps from `S` to `E`, or `-1` if unreachable.

Strategy: each maze becomes one Python int, one bit per cell (first
cell least significant). A BFS layer expands with four big-int shifts
and column masks, all in C. The search grows from both `S` and `E`,
always expanding the smaller frontier, so sealed pockets are
exhausted almost immediately.
