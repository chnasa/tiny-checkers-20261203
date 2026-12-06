# Tiny Checkers

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun prize](https://img.shields.io/badge/prize-%24250-green)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://img.shields.io/badge/leaderboard-top_10-orange)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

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
