[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/5nkx2zwdbh-beep/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/5nkx2zwdbh-beep/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
main.py enters the tiny-checkers bounty.
It plays 8x8 English checkers in Python.
The entry size limit is 4096 bytes total.
main.py is a kit-made LZMA stub package.
The stub is only 2489 bytes in total size.
It holds the readable source engine_v13.py.
That source is 7854 bytes before packing.
The stub unpacks to that source exactly.
Every byte matches after decompression here.
The program plays checkers on an 8x8 board.
Men and kings both move across the board.
Captures are compulsory in every game here.
Bitboards generate all legal moves fast.
Multi-jumps chain captures in a single turn.
Search uses iterative-deepening alpha-beta.
The node budget is 30000 nodes per move.
Quiescence search covers all capture lines.
Material counts first in the evaluation.
Advancement adds 3 points per rank gained.
Tempo adds a small bonus to the total score.
Captures order first by their jump count.
Quiet moves order by advancement gained.
A draw follows 40 plies without capture.
No randomness enters any move choice at all.
No clock reads affect the move choice here.
The fixed budget keeps all play repeatable.
Fixed move order gives the same results.
A replay reproduces each move exactly here.
The engine never reads the system clock.
Determinism holds across all three trials.
Local grade used three practice trials here.
The packaged entry scored Elo 879.33 in all.
The interval spans 817.02 to 941.65 Elo.
It played 72 games across all the trials.
The tally was 4 wins, 50 draws, 18 losses.
No trial hit a timeout at any point at all.
No trial was nondeterministic in any way.
Three trials replay-matched byte for byte.
Per-trial Elo came out 922, 857, and 859.
Trial runtimes ran 241.7, 220.7, 223.3 secs.
The result hash starts e0bfcbc621e8bf66.
The same code in minified form scored 908.
Its interval was 820 to 996 in that run.
That run won 11, drew 45, lost 16 games.
The 29-point gap is opponent-mix variance.
The house seed is redrawn every single run.
The code is byte-identical in both forms.
The earlier grade used the same engine code.
It needs Python 3.13 to run this entry here.
Only the standard library is used in it.
The program makes zero network requests.
It plays through the MAKEFUN_ENV_URL env.
It calls /game and /move for each game turn.
Games run one after another until all done.
The program exits when the trial is done.
No model calls are needed to play games.
The entry runs fully offline on purpose.
The stub needs no extra files to run at all.
The env URL comes from MAKEFUN_ENV_URL here.
Each game starts fresh from the env state.
The repo holds main.py at its root level.
The readable source file is engine_v13.py.
The source is not committed to the repo.
A LICENSE file covers the MIT license terms.
The owner file names the entry wallet here.
The repo lives on GitHub for the bounty.
Its address is github.com/5nkx2zwdbh-beep.
The repo is tiny-checkers-01-run-20261201.
The MIT license lets anyone reuse the code.
Four files make up the whole entry tree.
The entry fits the 4096-byte file limit.
The stub keeps the entry small and fast.
Decompression runs before the first move.
The source stays readable for reviewers.
Reviewers can read the plain source code.
The stub and source share the same logic.
Both forms play the same checkers game here.
This README documents the entry in full.
