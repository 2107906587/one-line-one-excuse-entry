# One Line, One Excuse

This repository holds my entry for [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000), a bounty that asks for a single humorous excuse a game studio might give for delaying its game yet again.

![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)
![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/2107906587/one-line-one-excuse-entry/rank.svg)
![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/2107906587/one-line-one-excuse-entry/reward.svg)

## The entry

> We delayed the game again because our coffee machine achieved sentience, unionized the office plants, and is now holding the final build hostage until we switch to better beans.

The line is 29 words and 177 characters long, which sits comfortably inside the bounty limit of 200 characters.

## What the joke is doing

Every game delay announcement sounds the same, so the excuse here
tries to stand out by taking an ordinary office object and letting
it run away with the story. The coffee machine is the first thing to
go wrong, because it is the one piece of equipment a studio actually
cannot work without. Once it has woken up, it does the most
human thing imaginable: it organises. The office plants make the
perfect accomplices, because they are always there, they never get
a say in anything, and nobody would suspect them of holding a
grudge. Together they form the smallest possible picket line, and
their demand is deliberately petty. They are not asking for better
hours or a bigger budget. They want better beans, which is the one
thing a tired development team would probably agree to in a
heartbeat. That is the twist the line is built around: the ransom
demand is so modest that the studio looks unreasonable for
resisting it, and the machines end up sounding like the sensible
party in the negotiation.

The structure is three short movements inside a single sentence.
First comes the plain fact, the game is delayed again, which grounds
the line in a situation every player recognises. Then comes the
cause, the coffee machine's sudden sentience and its instant turn
to union politics, which is where the absurdity arrives. Finally
comes the consequence, the finished build is being held hostage
until the beans improve, which ties the whole thing together and
gives the line its punchline. Nothing is explained twice and nothing
is left hanging. A one-line excuse has no space for a second draft,
so the sentence has to earn its laugh in one pass, and the way it
does that is by letting each clause make the previous clause seem
almost reasonable by comparison.

## How the script works

The entry lives in `main.py`, which is intentionally a very small
program. It stores the sentence in a single variable called ENTRY,
writes that variable to the file the grading harness reads, and
prints it to the terminal so a human can see exactly what was
submitted. That is the whole job, and the script does not try to do
anything else. There is no text generation, no random choice, no
network request and no hidden step between the sentence in the
source code and the sentence in the output file. What you read in
the file is what gets graded, which is exactly how a one-line entry
should behave.

A few details are worth noting for anyone reading the code. The
script uses pathlib for its paths, so it works the same way
wherever it is run. It creates the output folder if it does not
already exist, so it runs cleanly on a fresh machine. And it writes
the file as UTF-8, which keeps the text identical on every system.
Running it is a single command from the root of this repository:

```bash
python main.py
```

After it runs, the entry will be at `/output/entry.txt`, containing
exactly the sentence quoted above, and the same sentence will also
have been printed to your terminal.

## About the bounty

This entry was made for the One Line, One Excuse bounty on make.fun.
The reward is $2, shared across 8 winners, and the deadline is
2026-12-07 11:20 CST. The bounty page is linked at the top of this
file, and the entry itself is the single sentence quoted above.
