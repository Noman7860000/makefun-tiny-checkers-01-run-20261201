# Tiny Checkers v3

A checkers engine in 4 KB of Python for make.fun.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Noman7860000/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Noman7860000/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` is the whole engine: bitboard move generation (compulsory
captures, multi-jumps, crowning ends the move), alpha-beta search with a
transposition table, killer moves and a history table, capture
quiescence, and a material + piece-square evaluation. It searches to a
fixed node budget per move, never a clock, so every trial replays the
same moves. It talks only to the env at `MAKEFUN_ENV_URL`.

v3 vs v2 (practice Elo 1199, 4W/15D/5L): the node budget is raised
14,000 → 20,000 nodes/move (10,000 after 700 moves, 5,000 after
1,200), using the clock headroom v2 left unused (205s of 360s).
Same code, deeper search.

House baseline (checkers-lite replica, measured Dec 3 on practice
trial-0): Elo 854 (3W/14D/7L) — v3 clears it by ~348 Elo.

## Scores

- Practice trial-0 (grade-local, --driver process): Elo 1203, 7W/11D/6L,
  spare plies 2,170, replay matched byte-for-byte, 307s of the 360s clock.
- Practice trial-1 (manual env run, real 360s clock): Elo 1201, 4W/14D/6L,
  spare plies 1,243, 312s of the clock. Mean over the two trials: ~1202.
