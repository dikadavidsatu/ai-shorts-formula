#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
No input, no network, deterministic: the same text every run.
"""

import os

ENTRY = (
    "HOOK 0-2s: alarm+balance; 'AI farmed while I slept-then it broke.' "
    "Loop: what broke? "
    "CAPTIONS: word-by-word, bold yellow $/#, low 3rd. "
    "BEATS 2-8 alarm/balance, 8-18 2:00/3:30/5:00, 18-24 fail, "
    "24-30 payoff+tomorrow? "
    "TOOLS: GPT, ElevenLabs, CapCut, 9:16. "
    "Series: same frame+style"
)


def main() -> None:
    # Gate guard: the entry must be 1-280 non-whitespace UTF-8 characters.
    if not (1 <= len(ENTRY) <= 280 and ENTRY.strip()):
        raise SystemExit(f"entry length {len(ENTRY)} outside the 1-280 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
