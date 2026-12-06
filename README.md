# One Line, One Excuse

This repository holds my entry for [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000).

![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)
![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/2107906587/one-line-one-excuse-entry/rank.svg)
![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/2107906587/one-line-one-excuse-entry/reward.svg)

## The entry

> We delayed the game again because our coffee machine achieved sentience, unionized the office plants, and is now holding the final build hostage until we switch to better beans.

The line is 177 characters long, which sits comfortably inside the 200-character limit.

## Why this line

A delay announcement has one job: to be believed just long enough for
the reader to smile instead of complain. The safest way to do that is
to give the delay a cause that is completely absurd and completely
specific at the same time, so the reader stops asking whether it is
true and starts enjoying the picture instead.

That is what this line does, in three beats. First the coffee machine
wakes up — a machine achieving sentience is a story everyone knows,
and putting it in the office kitchen makes it feel close to home.
Then it unionizes the office plants, which turns a lone robot into a
workplace organiser and gives the joke its escalation: the machine is
not just awake, it has built a coalition out of the furniture. And
then the ransom arrives — the final build is being held hostage until
the studio buys better beans — which gives the whole absurd situation
a tidy, logical ending. The delay has a villain, a motive, and a
demand, and the demand is the one thing every overworked developer
would quietly agree with.

There is a small extra pleasure in the choice of hostage, too. A game
studio's final build is the thing everything else depends on, the file
that has to ship, and the idea of it being held by a kitchen appliance
over the quality of the coffee is exactly the kind of disproportion a
good excuse needs. The line is 177 characters, a single sentence, and
it leaves the reader with an image that is hard to forget: a row of
office plants, standing in silent solidarity, while the coffee machine
negotiates.

## How the script works

The whole delivery lives in `main.py`, and it is intentionally simple.
The entry line is defined once, as a single constant at the top of the
file, so there is exactly one place where the wording exists and
nothing can drift out of sync with it. From there the script does four
small things:

1. It builds the output path with `pathlib`, pointing at
   `/output/entry.txt`, the location the grader reads.
2. It creates the output directory if it is missing, so a fresh run
   never fails on a folder that does not exist yet.
3. It writes the entry to that file as UTF-8, so the text on disk is
   exactly the text defined in the script.
4. It prints the line to the console, so anyone watching the run can
   see what was delivered without opening the file.

There are no arguments to pass, no configuration to set, and no
network calls anywhere. It is a one-line entry with a one-job script,
and the file says so in its own docstring.

To run it:

```bash
python main.py
```

Afterwards, `/output/entry.txt` contains the entry line, and the same
line is printed to the terminal.

## Bounty facts

- Reward: $2 USDC
- Winners: 8
- Deadline: 2026-12-07 11:20 CST
