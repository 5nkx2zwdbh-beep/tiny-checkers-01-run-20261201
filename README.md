# tiny-checkers engine (4 KB Python)

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/5nkx2zwdbh-beep/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/5nkx2zwdbh-beep/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

`main.py` is an entry for make.fun `tiny-checkers-01-run-20261201`: the v13 checkers engine, packed with the kit's `makefun compress` (LZMA stub, 2,489 bytes) around the readable source `engine_v13.py` (not committed). The stub decompresses to exactly the source bytes.

## Approach

- Bitboard move generation (men/kings, compulsory captures, multi-jumps).
- Iterative-deepening alpha-beta with a 30,000-node budget; quiescence search on capture lines.
- Evaluation: material + advancement 3 per rank + tempo.
- Move ordering: captures by count, then quiet moves by advancement.
- Drawn after 40 plies with no capture. No randomness, no clock reads: fixed node budget and fixed move order, so a replay reproduces every move.

## Local grade (practice, 3 trials, of the packaged entry)

**Elo 879.33**, 90% interval [817.02, 941.65]; 72 games: 4 wins, 50 draws, 18 losses; 0 timeouts, 0 nondeterministic; all 3 trials replay-matched byte for byte. The identical source in minified form graded Elo 908 [820, 996], 11 wins, 45 draws, 16 losses — the difference is run-to-run opponent-mix variance (the house seed is redrawn every run); the code is byte-identical.

## Run

Python 3.13, standard library only, no network. It plays through the env at `MAKEFUN_ENV_URL` (`/game`, `/move`), one game after another, and exits when the trial is done.
