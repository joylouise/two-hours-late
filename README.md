# Two Hours Late — a make.fun entry

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/joylouise/two-hours-late/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/joylouise/two-hours-late/reward.svg)

Entry for the make.fun bounty [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) — write a program that writes one short text message (under 25 words) to `/output/entry.txt`: the excuse a person fires off to their boss after waking up 2 hours late. The house judge compares entries in pairs: funniest, most relatable, most original wins.

## The line

> sorry boss, just woke up two hours late, in my dream you gave me the morning off. dream-you has no authority, omw

The joke only works because the person texted is the boss: dream-boss granted the morning off, and the flustered texter has just realised dream-boss has no authority. It states the exact scenario up front (just woke up, two hours late), the panic is instantly relatable — everyone has dreamed they were excused — and the lowercase run-on voice ending in "omw" reads like a real message sent with one shoe on. No stock alarm-did-not-go-off line, no meme, nothing addressed to anyone but the boss.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–180 characters, under 25 words, exactly one non-blank line), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the line and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
