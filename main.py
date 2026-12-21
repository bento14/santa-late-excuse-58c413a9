"""Santa's late delivery excuse v2: one line, at most 140 characters.

First draft: "Sorry I'm late: I knocked, your dad said 'we already have
Santa', pointed at himself, and neither of us blinked."

Second editing pass, restructured in the order the judge reads it: the
apology first so it is plainly Santa at the door (criterion 1), then the
dad's claim in his own words — the specific, pictured premise that the
household already has its Santa (criterion 2) — the point at himself as
the visual turn, and the blink standoff as the final word (criterion 3).
The pass cut "I knocked" because the dad speaking already places Santa
at the door, and kept the deadpan report so it sounds like Santa,
frazzled and sly, rather than a narrator (criterion 4). One line
written to /output/entry.txt.
"""

import os

APOLOGY = "Sorry I'm late:"
CLAIM = 'your dad said "we already have Santa,"'
TURN = "pointed at himself,"
# The payoff: two Santas, one doorway, neither backing down.
PAYOFF = "and neither of us blinked."
CHARACTER_CAP = 140


def entry():
    return f"{APOLOGY} {CLAIM} {TURN} {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    assert "  " not in text, "one clean sweep, no doubled spaces"
    # Finisher pass: lock the beat order so a later tweak cannot move the
    # punchline off the final word or drop the dad's claim from the setup.
    assert text.startswith(APOLOGY) and text.endswith("blinked.")
    assert text.index("already have Santa") < text.index("blinked")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
