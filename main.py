"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula (280 chars, within the 1-280 char gate) to
/output/entry.txt. The text is a fixed, authored constant: a dense,
repeatable formula built from real production rules (3 Shorts/day,
720x1280 24fps, -14 LUFS, kinetic word-by-word captions, static camera,
ding max 2-3x, subscribe overlay only after payoff) applied beat by beat
to the example Short "I Let My AI Farm a Testnet While I Slept".
"""

import os

ENTRY = (
    '0-2s alarm 6:00, balance +$; VO "I slept-my AI farmed all night?" '
    "Loop: lose it? CAP word-by-word JakartaSans, mid 60%, keywords "
    "big+blue. 3-12: 2:00,3:30,5:00 1 line each; 13s re-hook: 1 fail; "
    "21s re-hook: balance now; 28-30: next Q loop 0s. CapCut+11Labs "
    "720x1280 24fps -14LUFS."
)

assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside 1-280"
assert ENTRY.strip() == ENTRY and ENTRY.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
