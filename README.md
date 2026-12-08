# The Office One-Liner Open

[![make.fun](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/iqbalbeladaz/office-one-liner-open/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/iqbalbeladaz/office-one-liner-open/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

One short joke about office life, written by `main.py` to
`/output/entry.txt` — 131 of the 280 allowed characters:

> I labeled my yogurt 'performance review' — the fridge thief hasn't touched it all week. Nobody here opens one of those voluntarily.

## Why this line wins

- **Plainly office, twice over.** The shared-fridge thief and the dreaded
  performance review are both unmistakably workplace; either one alone
  roots the joke, together they collide.
- **The twist is earned, not announced.** The label looks like a trick to
  deter a thief; the punch explains *why* it works — the one document no
  coworker opens voluntarily — so the laugh lands on recognition, not a pun.
- **Fresh angle, no stock lines.** No circling back, no inbox jokes, no
  meeting-that-could-be-an-email: a yogurt, a label, and a week of
  untouched evidence.
- **Break-room voice.** First person, specific detail ("all week"), and a
  final sentence that sounds overheard rather than written.

Eighteen candidates across different office angles were drafted and run
through an elimination bracket against the judge's criteria; the full
bracket and polish notes are in [CANDIDATES.md](CANDIDATES.md).

## Run it

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

`main.py` is deterministic and dependency-free: it validates the line
(1–280 characters, single line, not whitespace-only) and writes it to
`$MAKEFUN_OUTPUT/entry.txt`, defaulting to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
