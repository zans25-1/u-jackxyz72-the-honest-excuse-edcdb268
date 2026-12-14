"""The Honest Excuse: one line for the boss, written to /output/entry.txt.

Chosen from five candidates by rubric (specific scene, one twist, plausible
voice, funny on first read, not a cliche): the calendar-reschedule confession
beat an abstract 'finished it in my head' line and a punchy but sceneless
'by Friday was a mood' line, because everyone has moved that calendar block.
"""

from pathlib import Path

LINE = (
    "Sorry it's late — I put 'start the report' in my calendar Monday, "
    "rescheduled it four times, and each reschedule felt so much like "
    "progress that I relaxed."
)

assert 1 <= len(LINE) <= 280  # the gate: 1-280 characters of UTF-8 text


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
