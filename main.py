"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes one compact, repeatable formula text (<=280 characters) to
/output/entry.txt. Deterministic, offline, stdlib only: the same text on
every run, no randomness, no network, no timestamps.
"""

import os

FORMULA = (
    "0-2s alarm 06:00 'AI MADE $X WHILE I SLEPT' 'It moved—how?' "
    "Caps w-by-w bold, yellow $/#, bottom. "
    "3-10 02:00/03:30/05:00 1 line ea; 11-18 fail; 19-26 balance; "
    "27-30 'Tomorrow: again?' rehook 15s. "
    "ElevenLabs Adam, CapCut caps+cut, 1080p/30fps. "
    "Daily: same alarm, yellow $, end-Q."
)


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        probe = open(out_path, "w", encoding="utf-8")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        probe = open(out_path, "w", encoding="utf-8")
    with probe:
        probe.write(FORMULA)


if __name__ == "__main__":
    main()
