"""One Line, No Mercy: Roast Your Codebase.

The brief asks for one line, no more than 180 characters, roasting the
codebase I know best: it must name one specific flaw and land as a joke
on the first read. Vague insults and crude filler score nothing. A judge
model compares entries two at a time on three yardsticks, in the brief's
order: how specific the target is, how hard the line hits, and how true
the criticism feels.

Fifteen original lines were written by hand and marked 0 to 10 on five
yardsticks, in this order: target specificity, hit hardness, truth of the
criticism, funny on the first read, brevity and punch. The totals decide
the winner. A tie would go to the shorter line, so the pick is the same
on every run.

The winning line is written to the entry file with nothing else added:
no trailing newline, no extra spaces. The file is then read back and
checked against the gate (UTF-8 text, 1 to 180 characters, one line, not
only whitespace) before the program reports success, so a silent bad
write cannot slip through.
"""

from os import environ
from pathlib import Path

LOWER_BOUND = 1
UPPER_BOUND = 180

# Each line carries its five hand marks, in the yardstick order above:
# specificity, hit, truth, first-read funny, brevity.
CANDIDATES = {
    # utils.py bloat is real, but "deletes the database" is invented:
    # the twist is funnier than the criticism is true.
    "My side project's utils.py has 312 functions, and the only one anyone calls is the one that deletes the database.":
        (8, 7, 7, 8, 8),
    # A named test file, a named year, a real habit: failing nightly
    # tests everyone stopped reading. The second half explains a little.
    "The repo's only test is called test_final_FINAL_v2.py, and it has failed every night since 2021 — we just stopped reading the emails.":
        (9, 7, 8, 8, 7),
    # Fourteen config files the app never reads: the flaw is exact,
    # the insult is that the configs were invented to replace the
    # hardcoding they now decorate.
    "My codebase has 14 config files, and the app reads none of them — it runs on the hardcoded values the configs were invented to replace.":
        (9, 8, 9, 8, 7),
    # A 900-line do_stuff() that breaks login if deleted: specific,
    # hard, and true to anyone who has met one. "Load-bearing wall"
    # is a borrowed image, so the brevity mark dips.
    "There's a 900-line function called do_stuff() that nobody understands, and deleting it breaks login — so it stays, forever, like a load-bearing wall.":
        (9, 9, 9, 8, 7),
    # Forty-seven branches, one user: the number is the joke, and the
    # fear of merging is honest. The target is a habit, not a flaw in
    # the code itself, so the hit is softer.
    "My side project has 47 branches, one user, and the user is me — on main, too scared to merge any of them.":
        (8, 7, 8, 9, 9),
    # set -e plus a "good luck" comment: a nice image, but the punch
    # is about the script's author, not a flaw in the codebase.
    "The deploy script starts with set -e and ends with a comment that just says 'good luck' — the comment is the only part that ever runs.":
        (8, 6, 7, 7, 7),
    # One catch-all try/except logging "oops", counted 40,000 times in
    # production: the flaw is a single named habit, the number makes
    # the hit land, and every developer has seen this exact log line.
    # First draft: "My error handling is one try/except that catches
    # everything and logs 'oops' — the same 'oops' has now appeared
    # 40,000 times in production." (138 characters)
    # Second look: "the same 'oops' has now appeared" repeats the word
    # a third time and buries the number behind it. Cutting it to
    # "production has now logged it 40,000 times" drops the repeat,
    # puts the count at the end where the punch belongs, and saves
    # eighteen characters.
    "My error handling is one try/except that catches everything and logs 'oops' — production has now logged it 40,000 times.":
        (9, 9, 9, 9, 8),
    # Sixty-three migrations named fix_final: a sharp count, but the
    # closer ("the code gave up asking") talks about the code as if it
    # had feelings, which softens the hit.
    "The database has 63 migrations named fix_final, and the schema still doesn't match the code — the code gave up asking.":
        (9, 7, 8, 8, 8),
    # A README that calls the project production-ready while only the
    # TODO list is in production: a clean contradiction, and the 2019
    # date makes it true rather than just snarky.
    "My README promises 'production-ready' — the only thing in production is the TODO list, and it has been in production since 2019.":
        (8, 8, 8, 9, 8),
    # A 2017 dependency pinned because the new version "breaks
    # everything": true, but the line spends its second half
    # explaining the first instead of landing a second hit.
    "I pinned a dependency from 2017 because the new version 'breaks everything' — nobody remembers what everything is, but everyone agrees it's broken.":
        (8, 7, 8, 7, 7),
    # The whole app importing old_backup_final_REALLY_final.js: the
    # filename is the joke, and it is a filename everyone recognises.
    # The hit is gentle — the file works, it is only named badly.
    "The entire app imports a file called old_backup_final_REALLY_final.js, and the file imports nothing — it is the foundation now.":
        (9, 7, 8, 8, 8),
    # A 200-line linter config the code fails: the irony is real, but
    # the line reports the irony instead of weaponising it.
    "My linter config is 200 lines long, the code fails every rule in it, and the config is the only file in the repo that passes.":
        (8, 6, 7, 7, 8),
    # "Magic, do not touch" above an unexplained function: a true
    # comment, a fair roast, but the magic leaving in 2021 is a
    # flourish the line does not need.
    "The codebase has a comment that says 'magic, do not touch' above a function nobody wrote and nobody can explain — the magic left in 2021.":
        (8, 7, 8, 7, 7),
    # A 40-minute suite testing nothing users do, with the one test
    # that matters skipped since 2020: specific and true, but two
    # complaints share one line and neither gets the full punch.
    "My side project's test suite takes 40 minutes, tests nothing the users do, and the one test that matters is skipped with a TODO from 2020.":
        (9, 8, 8, 7, 7),
    # The .env with one variable too many, the extra one a production
    # password committed in 2022: specific and hard, but it reads as a
    # confession of a security mistake, not a joke about the code.
    "The repo's .env.example lists 40 variables and the .env has 41 — the extra one is the production password, committed in 2022 and never rotated.":
        (9, 9, 7, 7, 7),
}  # end of the fifteen candidates


def total_marks(marks):
    """Add the five hand marks together into one tally."""
    tally = 0
    for mark in marks:
        tally += mark
    return tally


def pick_winner(candidates):
    """Walk the table once, keeping the strongest line seen so far
    under the tally, then length ordering."""
    champion = None
    champion_key = None
    for line, marks in candidates.items():
        tally = total_marks(marks)
        ordering = (-tally, len(line))
        if champion_key is None or ordering < champion_key:
            champion = line
            champion_key = ordering
    return champion


def passes_gate(text):
    """Check one line against the entry gate: UTF-8 text of 1 to 180
    characters, a single line, not only white space."""
    if type(text) is not str:
        return False  # only a real string can be a line
    if len(text) < LOWER_BOUND or len(text) > UPPER_BOUND:
        return False  # outside the brief's one-to-180 window
    if "\n" in text or "\r" in text:
        return False  # one line means one line
    if text.strip() == "":
        return False  # whitespace alone is not a line
    if len(text.encode("utf-8")) == 0:
        return False  # nothing survived encoding
    return True


def write_entry(chosen, destination):
    """Drop the line into the entry file, then read the file back and
    insist the bytes match before calling it done."""
    target = Path(destination)
    if target.parent != Path("."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(chosen, encoding="utf-8")
    roundtrip = target.read_text(encoding="utf-8")
    if roundtrip != chosen or not passes_gate(roundtrip):
        raise ValueError(f"entry check failed: wrote {chosen!r}, read {roundtrip!r}")
    return roundtrip


def run():
    """Pick the winner, gate it, write it, and echo it."""
    destination = environ.get("OUTPUT_PATH", "/output/entry.txt")
    chosen = pick_winner(CANDIDATES)
    if not passes_gate(chosen):
        raise RuntimeError(f"chosen line failed the gate: {chosen!r}")
    write_entry(chosen, destination)
    print(chosen)


if __name__ == "__main__":
    run()
