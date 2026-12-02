main.py enters tiny-checkers-01-run-20261201.
It plays 8x8 English checkers in Python.
The entry size limit is 4096 bytes total.
main.py is a kit-made LZMA stub package.
The compressed stub holds 2489 bytes total.
It expands to engine_v13.py byte for byte.
The readable source spans 7854 bytes total.
Decompression reproduces the source exactly.
The repository hosts the entry on GitHub.
Its license is MIT for open reuse today.
Bitboards generate every legal move quickly.
Men move forward one square diagonally only.
Kings move one square along any diagonal line.
Captures are compulsory when one exists.
Multi-jumps chain captures within one turn.
Search uses iterative-deepening alpha-beta.
The node budget is 30000 nodes per move.
Quiescence search extends capture lines only.
Evaluation sums material and advancement gains.
Each rank of advancement scores three points.
Tempo adds a small bonus to every score.
Captures sort first by their jump count.
Quiet moves sort by advancement after that.
Forty plies without capture ends in a draw.
The engine reads no clock and rolls no dice.
Fixed budgets make each search deterministic.
Fixed move order removes all nondeterminism.
A replay reproduces every move byte for byte.
No randomness enters move selection at all.
Identical input always yields identical play.
Practice grading ran three trials in total.
The packaged entry scored Elo 879.33 overall.
Its ninety percent interval is 817.02 to 941.65.
Seventy-two games produced four wins total.
Fifty draws and eighteen losses filled the rest.
No game timed out during any trial runs.
No trial showed nondeterministic behavior here.
All three trials replay-matched byte for byte.
Per-trial Elo values were 922, 857, 859.
Trial runtimes were about 242, 221, 223 seconds.
The result hash begins with e0bfcbc621e8bf66d7.
The same source in minified form scored higher.
Its minified grade reached Elo 908 overall.
That interval ran from 820 to 996 points.
Seventy-two games gave eleven wins there.
Forty-five draws and sixteen losses followed.
The gap reflects opponent-mix variance only.
Each run redraws the house seed from scratch.
The code itself is byte-identical in both forms.
Both grades therefore describe the same engine.
Python 3.13 runs the entry from the stub.
Only the standard library is required here.
The engine makes no network calls at all.
It plays through MAKEFUN_ENV_URL for games.
The /game endpoint starts each new match.
The /move endpoint receives each chosen move.
Games run one after another without pause.
The process exits when the trial is done.
The environment URL supplies the game server.
The engine answers every position it receives.
main.py is the packaged entry point file.
engine_v13.py holds the readable source code.
The source file sits beside the packaged entry.
A LICENSE file declares the MIT license.
The repository name matches the bounty slug.
The tree holds the entry and its license.
README documents the entry in short sentences.
The stub and source share identical bytes.
Compression shrinks the entry below the cap.
The 2489-byte stub fits the 4096-byte limit.
Every move follows the fixed search budget.
Every game ends by draw, win, or loss here.
The engine never consults a random number.
The engine never reads the system clock.
Search depth grows until the budget runs out.
Capture lines receive extra search attention.
Material counts pieces and kings on board.
Advancement rewards pieces near promotion.
Tempo breaks ties between equal positions.
This entry plays checkers cleanly and fairly.
