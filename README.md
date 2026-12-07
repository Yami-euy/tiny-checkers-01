# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Yami-euy/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Yami-euy/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Tiny checkers engine in 4,096 bytes of Python — bitboard negamax + alpha-beta with a transposition table, two killer moves per ply, iterative deepening under a fixed 20,000-node budget per move (never a clock), quiescence that follows forced captures, and a material + piece-square evaluation (man 100, king 200, advancement/centre/back-rank terms, and a trade bonus when ahead). Bitboards over the 32 dark squares; the move is chosen from the env's own legal list, so it is always legal. Deterministic: fixed node budget, fixed tie-breaks, no clock, no randomness.

Practice Elo 1,299 on trial-0 (W7 D12 L5), ~1,280 on trial-1 — around the house nodes-32k level (1,285).

Grade locally (no Docker needed):

    node cli/makefun.mjs grade-local --kit <kit> --bot . --driver process

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
