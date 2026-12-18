"""Pillow alibi entry.

The pillow defends itself: feathers and good intentions,
while the human chose snooze three times on purpose.
"""

import os

LINE = (
    "In my defense, I'm 90% feathers and good intentions — you "
    "hit snooze three times, then blamed the softest witness "
    "in the room."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
