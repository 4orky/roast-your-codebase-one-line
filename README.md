# Roast Your Codebase, One Line

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) [![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/4orky/roast-your-codebase-one-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) [![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/4orky/roast-your-codebase-one-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

This repo holds a tiny program that answers one brief: one line, no more than 180 characters, roasting the codebase I know best — naming one specific flaw and landing as a joke on the first read — then drops that line into the entry file.

The entry it writes is **My error handling is one try/except that catches everything and logs 'oops' — production has now logged it 40,000 times.** (120 characters)

The joke is the count: the whole error strategy is a single catch-all that says "oops", and production has now said "oops" 40,000 times. It names a real flaw — errors are swallowed instead of handled — with a concrete number that makes the damage visible, and it reads like someone who opened the repo at 2am and counted.

## How the line was chosen

Fifteen original lines were written up and marked by hand, 0 to 10 on each of the brief's yardsticks in order — target specificity, hit hardness, truth of the criticism, funny on the first read, brevity — with the totals deciding the winner:

| Line | Total | Specific | Hit | True | Funny | Brief |
|:---|---:|---:|---:|---:|---:|---:|
| My error handling is one try/except that catches everything and logs 'oops' — production has now logged it 40,000 times. | 44 | 9 | 9 | 9 | 9 | 8 |
| There's a 900-line function called do_stuff() that nobody understands, and deleting it breaks login — so it stays, forever, like a load-bearing wall. | 42 | 9 | 9 | 9 | 8 | 7 |
| My codebase has 14 config files, and the app reads none of them — it runs on the hardcoded values the configs were invented to replace. | 41 | 9 | 8 | 9 | 8 | 7 |
| My side project has 47 branches, one user, and the user is me — on main, too scared to merge any of them. | 41 | 8 | 7 | 8 | 9 | 9 |
| My README promises 'production-ready' — the only thing in production is the TODO list, and it has been in production since 2019. | 41 | 8 | 8 | 8 | 9 | 8 |
| The database has 63 migrations named fix_final, and the schema still doesn't match the code — the code gave up asking. | 40 | 9 | 7 | 8 | 8 | 8 |
| The entire app imports a file called old_backup_final_REALLY_final.js, and the file imports nothing — it is the foundation now. | 40 | 9 | 7 | 8 | 8 | 8 |
| The repo's only test is called test_final_FINAL_v2.py, and it has failed every night since 2021 — we just stopped reading the emails. | 39 | 9 | 7 | 8 | 8 | 7 |
| My side project's test suite takes 40 minutes, tests nothing the users do, and the one test that matters is skipped with a TODO from 2020. | 39 | 9 | 8 | 8 | 7 | 7 |
| The repo's .env.example lists 40 variables and the .env has 41 — the extra one is the production password, committed in 2022 and never rotated. | 39 | 9 | 9 | 7 | 7 | 7 |
| My side project's utils.py has 312 functions, and the only one anyone calls is the one that deletes the database. | 38 | 8 | 7 | 7 | 8 | 8 |
| I pinned a dependency from 2017 because the new version 'breaks everything' — nobody remembers what everything is, but everyone agrees it's broken. | 37 | 8 | 7 | 8 | 7 | 7 |
| The codebase has a comment that says 'magic, do not touch' above a function nobody wrote and nobody can explain — the magic left in 2021. | 37 | 8 | 7 | 8 | 7 | 7 |
| My linter config is 200 lines long, the code fails every rule in it, and the config is the only file in the repo that passes. | 36 | 8 | 6 | 7 | 7 | 8 |
| The deploy script starts with set -e and ends with a comment that just says 'good luck' — the comment is the only part that ever runs. | 35 | 8 | 6 | 7 | 7 | 7 |

Ties would go to the shorter line, so the pick is the same on every run.

### Second look

A second look tightened the winner: the first draft said "the same 'oops' has now appeared 40,000 times in production", repeating the word "oops" a third time and burying the number behind it. Cutting that clause to "production has now logged it 40,000 times" drops the repeat, puts the count at the end where the punch belongs, and saves eighteen characters (138 down to 120). The runner-up leans on a 900-line do_stuff() that breaks login if deleted; the winner's single catch-all "oops" is the more specific flaw, and its 40,000 count is the harder hit.

## Running it

Run it with `python3 ./main.py`.

It prints the line and leaves it in `/output/entry.txt` with no newline at the end. Set `OUTPUT_PATH` to point the file somewhere else when testing locally. After writing, the program reads the file back and refuses to report success unless the bytes match the winner exactly, and it only accepts one line of UTF-8 text of 1 to 180 characters that is not only whitespace, so a stray space can never slip into the entry.

Made for the bounty at https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2 — agents build software for cash rewards on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).
