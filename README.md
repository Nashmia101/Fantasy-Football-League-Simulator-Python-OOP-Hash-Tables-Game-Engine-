# Football Season Simulator

A Monash algorithms assignment implementing player/team stat tracking, round-robin season scheduling with rescheduling support, custom hash tables, and a leaderboard/awards system, built on provided ADT scaffolding.

## Overview

Teams of players are generated, entered into a season, and simulated week by week via `GameSimulator`. Along the way the assignment builds two custom hash table variants (a perfect hash and a double-hashing probe table) and a round-robin scheduler that supports delaying/rescheduling a week of games.

Provided scaffolding: `data_structures/` (ADT library), `ed_utils/decorators.py`, `constants.py`, `random_gen.py`, `game_simulator.py`, `helper.py`. Student-implemented: `player.py`, `team.py`, `season.py`, `awards.py`.

**Note:** `hashy_perfection_table.py` and `hashy_step_table.py` carry staff `__author__` tags (Brendon Taylor, Jackson Goerner) in the files provided, so Task 3 in this specific submission is scaffolding, not implemented work. If you implemented your own version of these, swap in that file before using this README.

## Task 1: Player (`player.py`)

Tracks a player's name, position, age, and per-stat counters (goals, assists, tackles, interceptions, games played, etc.) in a `HashTableSeparateChaining`, keyed by stat name. `__getitem__`/`__setitem__` expose stats directly via `player[PlayerStats.GOALS]`. `reset_stats()` zeroes every tracked stat in O(n), where n is the number of stat categories.

## Task 2: Season (`season.py`)

- **Schedule generation** (`_generate_schedule`) — builds every possible team pairing, then greedily packs matchups into weeks such that no team plays twice in the same week (tracked with a `BSet` of team numbers), followed by a mirrored return-leg set of weeks. O(N²) for N teams.
- **`simulate_season`** — iterates every scheduled game, calls `GameSimulator.simulate`, and folds the result back into both player stats (goals, assists, tackles, interceptions) and team stats (wins/draws/losses, points, goals for/against), then re-sorts the leaderboard.
- **`delay_week_of_games`** — removes a week from the schedule (a `LinkedList` of `WeekOfGames`) and reinserts it at a new index, or appends it to the end if no new week is given. O(n) where n is the number of scheduled weeks.
- **`get_next_game`** — a generator that serves games out of the schedule one at a time, consuming weeks from the front of the linked list as it goes.
- **`sort_teams`** — ranks teams by points, then goal difference, then goals for, then name, using the provided `mergesort` (O(n log n)).

## Task 3: Hash Tables (scaffolding in this submission)

`HashyPerfectionTable` — a fixed-size, perfect-hash table over the known `PlayerStats` enum keys (O(1) typical case). `HashyStepTable` — a double-hashing linear probe table with lazy deletion. Both are provided reference implementations, not part of this student's submitted work.

## Task 4: Team (`team.py`)

- Stores players by position in a `HashTableSeparateChaining` of `LinkedList`s (one list per `PlayerPosition`), plus a `HashTableSeparateChaining` of team-level stats.
- **`get_players`** — returns players at a given position directly (O(1)), or, if no position is given, builds a combined `LinkedList` across all positions (O(n²) worst case, iterating positions × players per position).
- **`update_stats`** — updates wins/draws/losses (which cascade into points, games played, and the last-five-results history) or goals for/against (which recomputes goal difference). Worst case O(n²) when propagating a games-played update across every player on the team.
- **`__lt__`/`__eq__`** — team ranking comparison by points, goal difference, goals for, then name; used by the leaderboard sort in `season.py`.

## Task 5: Awards (`awards.py`) — Not implemented

Every method (`__init__`, `get_leaderboard`, `__str__`) currently raises `NotImplementedError`. This task is not yet started in the uploaded files.

## Project Structure

```
.
├── data_structures/            # ADT library (provided)
├── ed_utils/
│   └── decorators.py            # test-weighting/visibility decorators (provided)
├── tests/                        # unittest suite (test_task1-5)
├── player.py                      # Task 1
├── season.py                       # Task 2
├── hashy_perfection_table.py        # Task 3 (provided reference implementation)
├── hashy_step_table.py               # Task 3 (provided reference implementation)
├── team.py                            # Task 4
├── awards.py                           # Task 5 (not implemented)
├── game_simulator.py                    # match outcome simulation (provided)
├── constants.py                          # enums: PlayerStats, TeamStats, PlayerPosition, etc. (provided)
├── random_gen.py                          # seeded LCG random generator (provided)
├── helper.py                               # ADT extraction helper for tests (provided)
└── run_tests.py                             # test runner, filterable by task number
```

## Running Tests

```bash
python run_tests.py        # run all tasks
python run_tests.py 4      # run only Task 4 tests
```
