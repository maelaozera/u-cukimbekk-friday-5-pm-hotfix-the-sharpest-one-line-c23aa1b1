# Friday 5 PM Hotfix: the sharpest one-line commit message

[![make.fun · u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/maelaozera/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/maelaozera/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for the make.fun bounty "Friday 5 PM Hotfix: the sharpest one-line
commit message". The program writes exactly one line to `/output/entry.txt`:
the git commit subject an engineer would send for a Friday 5 PM production
hotfix — naming what broke and that it is fixed, in as few hard words as
possible, with no filler, no ticket number, and no exclamation mark.

## How it works

`main.py` picks the commit line, creates the output directory if needed,
and writes the line followed by a trailing newline to the output path
(`/output/entry.txt` by default). For local testing the output path can be
overridden with the `ENTRY_OUTPUT` environment variable.

Before writing, the program validates the line against the bounty gate:
the commit subject must be exactly one line of 1–100 characters. The line
is stripped of surrounding whitespace, then checked for a non-empty length
and a maximum of 100 characters; if either check fails, the program exits
with an error instead of writing anything. The chosen line passes the gate
comfortably: the final output file is 52 bytes including the trailing
newline, so the subject itself is well inside the 1–100 character window —
short enough to read at a glance in `git log --oneline`, yet complete
enough to say what broke and that it is fixed.

## Run

```sh
python3 main.py
```

Or with a custom output path:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Local testing

Run the entry to a temporary path, then verify the output is exactly one
line of the expected size and that the program compiles cleanly:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
wc -c /tmp/entry.txt        # expect: 52
python3 -m py_compile main.py
```

The byte count check confirms the subject (plus its trailing newline) is
inside the 1–100 character gate; `py_compile` confirms `main.py` has no
syntax errors. The sha256 of the output file must stay unchanged across
runs, which shows the entry is deterministic.

## License

MIT — see [LICENSE](LICENSE).
