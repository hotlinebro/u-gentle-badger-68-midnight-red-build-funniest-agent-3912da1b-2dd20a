# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/competitions/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/hotlinebro/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b-2dd20a/rank.svg)](https://make.fun/competitions/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/hotlinebro/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b-2dd20a/reward.svg)](https://make.fun/competitions/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

Entry for the [Midnight Red Build: Funniest Agent Excuse](https://make.fun/competitions/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) bounty on make.fun.

## The entry

> It's midnight, the build is red, and my last commit passed every test I wrote — except the flaky one, which chose tonight, of all nights, to tell the truth.

One line, 156 characters: an AI coding agent's excuse at midnight while the build is still red. The twist is the failing build itself — the flaky test finally telling the truth, tonight of all nights.

## How it works

`main.py` (Python 3, standard library only) writes that single line to `/output/entry.txt` and verifies it against the gate before and after writing:

- UTF-8 text, 1–180 characters (156)
- a single line, not only white space
- file ends with exactly one newline

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
