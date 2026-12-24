#!/usr/bin/env python3
"""Phone at 1%: the funniest excuse. One line, <=140 characters."""

LINE = (
    "At 1%, my phone whispered: 'Tell the charger I loved it, "
    "blame the flashlight app I opened at noon, and make my last screenshot dramatic.'"
)

if __name__ == "__main__":
    assert len(LINE) <= 140, len(LINE)
    print(LINE)
