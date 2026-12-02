This repository holds an entry for the tiny-checkers-01-run-20261201 competition.
The entry is a program that plays English checkers on an 8 by 8 board.
It is written in Python and it runs as a single file named main.py.
The competition limits every entry file to 4096 bytes.
The submitted main.py is 2489 bytes, comfortably inside that limit.
The file is not hand-written source code in its submitted form.
It is a stub produced by the competition kit's own compression step.
The stub uses the LZMA format to hold the readable source inside a smaller package.
When the stub runs, it decompresses its payload back into the readable source.
The decompressed bytes match the readable source byte for byte.
The readable source is a file named engine_v13.py.
That source file is 7854 bytes long.
The source stays in the repository folder beside the entry for anyone to read.
Keeping the source beside the entry lets anyone read the engine in full.
The engine itself is a complete checkers player with no outside help.
It needs no model call, no database, and no extra package to think.
Every decision it makes comes from its own search and evaluation.
The rest of this document explains how the engine searches, how it scores positions, how it orders moves, and how it was graded.
Move generation works on bitboards.
A bitboard packs the whole board state into a small set of integers.
Each integer marks the squares occupied by one kind of piece.
The engine keeps separate boards for men and for kings.
It also keeps the two sides apart, so white pieces and black pieces never mix.
Moves are generated from these boards with bitwise operations.
Bitwise operations let the engine test many squares at once.
The rules of English checkers are enforced during generation.
Captures are compulsory, so a position with a capture offers no quiet move.
A capture can continue into further captures, forming a multi-jump.
The generator follows every jump chain to its end before it stops.
Kings move and capture along diagonals in both directions.
Men move forward along diagonals and capture forward and backward.
A man that reaches the far rank is promoted to a king.
The search is an iterative-deepening alpha-beta search.
It starts shallow and then deepens one ply at a time.
Each deeper pass reuses the move order found by the pass before it.
The search stops when it has spent its node budget.
The budget is 30000 nodes for every move.
A fixed node budget keeps the thinking time predictable from move to move.
Capture lines get extra attention through a quiescence search.
The quiescence search extends lines where captures are still available.
It keeps going until the position is quiet, with no capture left to take.
Extending capture lines avoids judging a position in the middle of a trade.
A position taken mid-capture would look better or worse than it really is.
The search therefore only scores positions that have settled down.
Positions are scored by a simple evaluation function.
The function adds up material first, counting men and kings by value.
It then adds an advancement bonus for every piece.
The advancement bonus is 3 points for each rank a piece has advanced.
A piece that has pushed further up the board is worth more than one sitting back.
The function also adds a tempo term that favours the side to move.
Tempo reflects the small advantage of moving first in a quiet position.
The three terms together give a single number for the position.
A positive number favours one side and a negative number favours the other.
Move ordering decides which moves the search examines first.
Captures are examined before quiet moves, because they change the material.
Captures are sorted by count, so the longest jump chain comes first.
Quiet moves follow, ordered by how far they advance a piece.
Good ordering makes the alpha-beta window close early and saves nodes.
A game can end in a draw when neither side makes progress.
The draw rule triggers after 40 plies with no capture.
Forty plies of quiet play means the position is going nowhere.
The engine treats such a position as drawn rather than searching forever.
The engine contains no randomness anywhere in its play.
It never reads the clock to decide how long to think.
The node budget is fixed, so the same position always gets the same search.
The move order is fixed, so ties are always broken the same way.
Determinism is a deliberate property of the design, not an accident.
A replay of a game reproduces every move exactly as it was played.
That property matters because the competition replays games to verify them.
That property is checked by replaying every trial from its recording.
The packaged entry was graded locally before submission.
The grade ran in practice mode over three trials.
Each trial played 24 games, for 72 games in total.
The packaged entry scored an Elo of 879.33 across the three trials.
The 90 percent interval for that score runs from 817.02 to 941.65.
The game record was 4 wins, 50 draws, and 18 losses.
Draws make up the largest share of the record.
The entry timed out in none of the 72 games.
None of the three trials was nondeterministic.
All three trials replay-matched byte for byte.
A replay match means the recorded game and the fresh replay are identical.
The result of the grade is identified by a single hash.
The result sha256 is e0bfcbc621e8bf66d727be90081af2db293b0189537c48eeb62e9a53937bca93.
The three trials did not score identically.
The first trial scored an Elo of 922.
The second trial scored an Elo of 857.
The third trial scored an Elo of 859.
The spread between trials is 65 points from the lowest to the highest.
The three trials ran for similar lengths of time.
The runtimes were about 241.7, 220.7, and 223.3 seconds.
The same source was graded once before in a minified form.
That earlier grade gave an Elo of 908.
Its 90 percent interval ran from 820 to 996.
Its game record was 11 wins, 45 draws, and 16 losses over 72 games.
The packaged grade is 29 points lower than the minified grade.
The two intervals overlap almost entirely.
The difference comes from the opponent mix changing between runs.
The house seed is redrawn on every run.
A different seed deals the engine a different set of opponents.
The code itself is byte-identical between the two grades.
Nothing in the engine changed, only the opponents it faced.
Running the entry needs Python 3.13.
Only the standard library is used, so no packages need installing.
The entry makes no network requests while it plays.
It plays through the address in the MAKEFUN_ENV_URL environment variable.
It talks to the /game endpoint to fetch the current position.
It talks to the /move endpoint to send its chosen move.
It plays one game after another until the trial is done, then it exits.
The repository holds main.py, the readable source engine_v13.py, a LICENSE file, and a .makefun/owner.json file.
The license is the MIT license, and the repository lives on GitHub at github.com/5nkx2zwdbh-beep/tiny-checkers-01-run-20261201.
