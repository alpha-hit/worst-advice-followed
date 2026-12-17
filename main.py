"""One Line: The Worst Advice You Ever Actually Followed.

Candidates drafted in-session (win method: submit only the sharpest):
1. "My driving instructor said 'Never brake for squirrels,' so I swerved
   into Mrs. Patel's mailbox, her rosebush, and her opinion of me."
   Rejected: funny triple, but squirrel-swerving is a well-worn gag and
   the cost is only property damage.
2. "Dad said 'A real man never asks directions,' so we toured Ohio for
   six hours and attended a stranger's cousin's graduation."
   Rejected: the graduation twist lands, but lost-driver dad jokes are
   generic and the adviser/advice pairing is the most obvious one.
3. Uncle Ray called brakes "suggestions with paperwork," so I coasted
   4 miles into a farmers market and paid for tomatoes with my bumper.
   Chosen: named adviser, quotable terrible advice, a concrete distance,
   a visual crash, and the deadpan payment twist saved for last. First
   draft ran 157 characters; tightened to fit the 140 cap without
   losing the adviser, the distance, or the bumper payoff.

Brief fit: one line only, at most 140 characters, first-person
confession of advice actually followed and what it cost.
"""

import os

LINE = (
    'Uncle Ray called brakes "suggestions with paperwork," so I coasted '
    "4 miles into a farmers market and paid for tomatoes with my bumper."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 140, len(LINE)
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "output.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
