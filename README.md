# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/mamamuda-wikwik/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/mamamuda-wikwik/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers (English draughts) engine in 4,096 bytes of Python: alpha-beta search with a transposition table, capture quiescence, killer/history move ordering and a tuned material + piece-square evaluation. It plays the house ladder through the env, one game after another, searching to a fixed node budget per move — never to a clock, so every replay plays the same moves.

## Run it

```sh
python3 main.py
```

The engine talks to the contest env at `MAKEFUN_ENV_URL` (POST /game, /move, /resign) and exits when the trial is over.

---

Entered on [make.fun](https://make.fun/?ref=tdgxqn9n&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
