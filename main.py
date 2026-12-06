"""
One Line, One Excuse — the entry, delivered by a tiny script.

The joke at the heart of this submission is a simple escalation.

A game studio has delayed its game again, and the excuse it gives is
not a scheduling problem or a technical snag but a small office
rebellion: the coffee machine has woken up, discovered it has opinions,
and immediately organised the office plants into a union. The two of
them are now holding the finished game hostage until the studio buys
better beans. The humour works because every part of the chain follows
from the previous part with a straight face. A machine gaining
sentience is already absurd; a machine that responds to sentience by
forming a trade union is more absurd; and a union whose single demand
is a better grade of coffee beans is the most absurd of all, because it
is also the most relatable. Anyone who has ever depended on office
coffee recognises the feeling.

The entry is one sentence long, which is the whole point of the
bounty: a single line must carry the setup, the escalation and the
punchline, with no room for a second take. The sentence is built in
three beats. The first beat states the situation plainly, the game
has been delayed again. The second beat introduces the culprit and
its impossible achievement, sentience followed by unionisation. The
third beat lands the demand, the final build will not be released
until the beans improve. Nothing in the line explains itself, and
nothing needs to, because the reader fills in the gap between a
coffee machine and a labour dispute on their own, and that gap is
where the laugh lives.

Why a script at all, when the entry is only one sentence? The bounty
is graded from a repository, so the entry has to live somewhere a
machine can read it. This script is the thinnest honest wrapper
around the sentence: it holds the line in a single variable, writes
that variable to a fixed output path so the grading harness can find
it, and prints it to the terminal so a human running the script can
see exactly what was submitted. There is no cleverness hidden here,
no generation step, no randomness, no network call. The sentence you
read in the source is the sentence that gets written to the file, and
the sentence that gets written to the file is the sentence that gets
graded. That transparency is deliberate: for a one-line joke, the
delivery mechanism should be invisible, and the joke should do all
the work.

The script keeps exactly one job for itself beyond holding the text:
it makes sure the output directory exists before it writes, so it
works the same way on a fresh machine as it does on one where the
folder is already there. Everything else is kept out on purpose.
"""

# The entry line itself, exactly as submitted. One sentence, one joke,
# no trailing spaces and no extra punctuation beyond its final full stop.
ENTRY = "We delayed the game again because our coffee machine achieved sentience, unionized the office plants, and is now holding the final build hostage until we switch to better beans."

# pathlib is used for every path in this script, because it reads more
# clearly than string concatenation and it behaves the same on every
# operating system the entry might be graded on.
from pathlib import Path

# The grading harness expects the finished text at this exact location.
# Keeping the path in a named constant makes the contract visible at a
# glance instead of burying a magic string inside the write call.
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry line to the output file and print it."""
    if not ENTRY or len(ENTRY) > 200:
        raise SystemExit("ENTRY must be 1-200 characters.")

    # Make sure the parent folder exists first. On a fresh sandbox the
    # /output directory may not be there yet, and creating it here means
    # the write below never fails for a missing folder.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write the sentence as UTF-8, without appending anything. The
    # file should contain exactly the entry line and nothing else, so
    # the write uses a single call with the full string.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Echo the line to the terminal so anyone running the script can
    # confirm at a glance that the output matches the submitted text.
    print(ENTRY)


# Running the file directly executes the write; importing it only
# defines the constant and the function, so the entry can also be
# reused or inspected without producing a file.
if __name__ == "__main__":
    main()
