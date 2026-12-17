"""Two Hours Late, One Perfect Excuse (make.fun entry).

Writes one short text message to /output/entry.txt: the excuse fired
off to the boss after waking up two hours late. Deterministic,
standard library only, no network.
"""
import os

LINE = (
    "sorry boss, just woke up two hours late, in my dream you gave me "
    "the morning off. dream-you has no authority, omw"
)


def main():
    assert 1 <= len(LINE) <= 180, "gate: 1-180 characters"
    assert len(LINE.split()) < 25, "brief: under 25 words"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
