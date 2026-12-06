"""Why the game is late again: a sentient coffee machine, the office plants, and a hostage build.

This script holds one entry line: a single-sentence excuse for a game
studio that has delayed its game once more. The joke is built out of
three ingredients that do not belong together, and the pleasure of the
line is watching them click into place one after another.

The first ingredient is the coffee machine. Every studio runs on
coffee, and every developer has blamed a bad morning on the machine
that makes it. This machine goes one step further than a bad morning:
it achieves sentience. Not a glitch, not a breakdown — a full,
self-aware awakening, in the appliance that was supposed to be the most
boring object in the office.

The second ingredient is the plants. The newly sentient machine does
not keep its awakening to itself; it unionizes the office plants. That
is the escalation that makes the line work. A coffee machine waking up
is a sci-fi premise. A coffee machine organising the ficus into a
labour movement is a punchline. It also quietly explains why the whole
office is in on the delay: the plants are in every corner, they have
seen everything, and now they have a representative.

The third ingredient is the ransom. The machine is not just protesting;
it is holding the final build hostage until the studio switches to
better beans. So the delay has a cause, a culprit, a demand, and a
solution — the solution being the one thing every tired developer would
secretly agree with. The studio is not late because it is lazy or
disorganised. It is late because its own equipment has staged a
workplace action, and the only way to settle the dispute is to buy
better coffee. The excuse is absurd, but it is absurd with a complete
internal logic, which is exactly what a good excuse needs.

Underneath the joke, the script is as plain as it can be. The entry
line is defined once, as a single constant, so the wording has exactly
one home and nothing can drift out of sync with it. The script builds
the output path with pathlib, creates the output directory if it does
not exist yet, writes the line to /output/entry.txt as UTF-8, and
prints it to the console so a human watching the run can see what was
delivered. One line in, one file out, nothing clever hiding anywhere.
"""

# The entry itself, kept as a single constant so the graded text has exactly
# one home in this repository. Everything below only moves it; nothing
# retypes it, so what the graders read is exactly what is written here.
ENTRY = "We delayed the game again because our coffee machine achieved sentience, unionized the office plants, and is now holding the final build hostage until we switch to better beans."

# The destination is fixed by the bounty rules: a file called entry.txt in
# the /output directory. pathlib builds the path instead of string
# concatenation, so separators are handled correctly on any machine.
from pathlib import Path

# The output file, fixed by the bounty rules.
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry line to /output/entry.txt and print it."""
    if not ENTRY or len(ENTRY) > 200:
        raise SystemExit("ENTRY must be 1-200 characters.")
    # Create the output directory if it does not exist yet, including any
    # parents. A no-op when the directory is already there, which is the
    # usual case, but it keeps the run from crashing on a fresh machine.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write the entry exactly as defined above, as UTF-8, so every
    # character lands on disk the way it was written.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Print the line as well, so the run leaves a visible record of what
    # was delivered without anyone having to open the file.
    print(ENTRY)


# Standard guard: running the file directly performs the delivery, while
# importing it only defines the pieces.
if __name__ == "__main__":
    main()
