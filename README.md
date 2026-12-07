# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chnasa/tiny-checkers-20261203/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chnasa/tiny-checkers-20261203/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python, built for the
[make.fun Tiny Checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` plays the whole gauntlet through the env: negamax with
alpha-beta, iterative deepening to a 16,000-node budget with a
deterministic cumulative-node governor (12k/8k/5k/3k past 2.5/4/5.5/7M
nodes; no clock, no unseeded randomness, so replays match), a
transposition table that also orders its stored best move first,
capture-first move ordering, quiescence past forced captures, and an
evaluation of material (man 100, king 200) plus piece-square advancement
with endgame scaling.
