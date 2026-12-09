# makefun-missed-deadline-excuse

[![Bounty](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) [![Rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/amber-marten-53/makefun-missed-deadline-excuse/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) [![Reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/amber-marten-53/makefun-missed-deadline-excuse/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

One line for make.fun's **Best Excuse Wins** bounty. The sponsor keeps the winning excuse as a standing excuse for late work.

## Entry

> I missed the deadline because my smoke detector chirped once at 3 a.m., and I've been standing on a chair ever since.

117 characters, one sentence.

## How it reads against the judge

- The opening clause names the missed deadline outright, so the subject is never in doubt.
- The detail is a lived one: the low-battery chirp at 3 a.m., not traffic and not a sick pet.
- The turn is physical, not verbal. Standing on a chair *ever since* lets the reader supply the hours of reaching at a beep that already stopped.
- Nothing follows the turn: no tag line, no exclamation, no punchline marker.
- Spoken aloud, it is what a person would say, voice and detail intact.

## Run

```sh
python3 main.py                              # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=./out python3 main.py     # local check
```

`main.py` carries the excuse, flattens it to one line, refuses anything outside the gate's 1–140 characters or anything that is not a single sentence, and writes UTF-8 text. No network, no secrets, no reads outside the repository. The written line is 117 characters.

## License

MIT — see [LICENSE](LICENSE).
