#!/usr/bin/env python3
"""One-line excuse for still being in pajamas at noon.

The line is deliberately framed as a duty roster: pajamas are not
laziness here, they are the uniform of someone permanently on call.
"""

LINE = "I did get dressed — I'm just on call for naps, like a firefighter, and nobody wants me fumbling with jeans during a nap emergency."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
