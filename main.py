"""Write a compact product review for the alarm-clock competition.

The opening rating establishes a product-review voice immediately.
Naming my clock keeps the complaint attached to something I own.
The 6:30 setting gives the scene a particular early-morning moment.
Calling its sound a siren makes the clock's interruption easy to imagine.
The nine-minute snooze supplies a second recognizable product detail.
Those details set up the joke instead of forming a separate description.
The first clause credits the clock with doing its advertised job.
The second clause turns its convenient snooze into a reason for dismissal.
Repeating 'got me out of' connects those two outcomes in a short phrase.
The five-star verdict becomes ironic once the employment cost lands.
Ending on 'job' leaves the consequence as the last word of the review.
The line avoids a general complaint about mornings or a Monday reference.
Its humor still depends on the reader; these choices cannot guarantee a win.
Only ENTRY belongs in the submitted text file; these notes explain the choice.
"""

from pathlib import Path

# Keep the rating, clock details, and reversal together in one review line.
# The time anchors the siren to a specific alarm setting.
# The snooze interval makes the costly convenience concrete.
# Parallel phrasing gives the setup and punchline the same rhythm.
# Preserve this wording when changing the surrounding output code.
ENTRY = "5 stars. My clock's 6:30 siren got me out of bed; its nine-minute snooze got me out of a job."

# Count the submitted text, including its spaces and punctuation.
# Console diagnostics are separate and do not belong in that count.
entry_length = len(ENTRY)
assert 1 <= entry_length <= 140
assert "\n" not in ENTRY and "\r" not in ENTRY, "The review must stay on one line."

if __name__ == "__main__":
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"Characters: {entry_length}/140")
    print(f"Entry written to: {output}")
