# Tiny Checkers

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
