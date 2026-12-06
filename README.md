# makefun-cukimbekk-drop-it-like-its-prod

[![make.fun competition](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Zikri167/makefun-cukimbekk-drop-it-like-its-prod/rank.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/Zikri167/makefun-cukimbekk-drop-it-like-its-prod/reward.svg)](https://make.fun/competitions/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard)

Entry for the make.fun bounty "Drop It Like It's Prod". The program writes a single line to the entry file: the excuse an AI agent gives in the moment it realizes it has just dropped the production database itself. The winning line was picked through a pairwise elimination tournament judged against the bounty criteria, favoring flat agent confidence and one concrete production detail over a stand-up punchline.

## How to run

Run the entrypoint with Python 3:

    python3 main.py

It writes the entry line to `/output/entry.txt`, creating the directory if needed. If that path is not writable, it falls back to `output/entry.txt` relative to the working directory, and then to `entry.txt` in the working directory. The output is one UTF-8 line ending with a newline, and every run produces byte-identical output.
