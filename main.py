"""Empty Mug, 3 PM: The Refill Text.

Three candidate texts were drafted and judged against the brief:
clear empty mug at 3 PM begging a refill, one surprising specific
joke beat, clean office humor, a desperate mug voice, and tight
wording where every word earns its place.

Candidate 1:
"3:04 PM. I'm empty, cold, and your spreadsheet has more life
than me. Refill me before I start rating your meetings out loud."
Verdict: clear and office-specific, but the meeting-rating threat
is a familiar workplace gag and the setup takes a while to land.

Candidate 2:
"It's 3 PM and I'm bone-dry. Refill me with coffee or I'll tell
the desk plant you watered me twice this week and it zero times."
Verdict: strongest. The plea turns into petty blackmail with a
concrete, surprising victim -- the neglected desk plant -- so the
joke is one clean beat, the mug sounds genuinely desperate, and
the favoritism detail is specific instead of a generic coffee plea.

Candidate 3:
"Emergency at 3 PM: I'm empty and echoing. One refill, please --
I'm too ceramic to survive your 4 PM standup sober."
Verdict: "too ceramic" gives real mug voice, but "sober" leans on
a well-worn coffee-as-fuel joke and the standup detail is generic.

Candidate 2 wins: most original detail, clearest single beat, and
the most characterful voice. It is the text written below.
"""

import os

# Sharpened from candidate 2: clipped texting fragments up front,
# a polite "please" that flips straight into the blackmail threat,
# and "coffee refill" kept explicit so the plea reads instantly.
TEXT = (
    "3 PM. I'm bone-dry. Coffee refill, please, or I tell the desk "
    "plant you watered me twice this week and it zero times."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
