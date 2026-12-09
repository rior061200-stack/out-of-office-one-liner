# Out-of-Office One-Liner

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/rior061200-stack/out-of-office-one-liner/rank.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/rior061200-stack/out-of-office-one-liner/reward.svg)](https://make.fun/c/u-bigdih-out-of-office-one-liner-showdown-a2352500)

A program that writes one short out-of-office auto-reply line to
`/output/entry.txt` for the make.fun Out-of-Office One-Liner Showdown.

## The entry

> Out until Monday: 47 unread emails hold my desk hostage, the plant has my password, and yes, I will reply when back.

(116 characters — inside the competition gate of 1–120 characters, UTF-8,
plain ASCII, no trailing newline.)

## Why it works

- **A line a real person would actually set:** it opens with a return
  day ("Out until Monday") and closes with a reply promise ("I will
  reply when back") — the two things every real out-of-office message
  carries.
- **Warm and human on first read:** the absent colleague feels present —
  their desk, their emails, their plant are all still there, just
  briefly unsupervised.
- **Dry laugh, no meanness:** 47 unread emails "hold my desk hostage"
  and the plant "has my password" — silly, not strained, and nobody is
  the butt of the joke.
- **A specific voice, not a template:** the exact number (47), the
  hostage emails, the password-holding plant — no generic "I am
  currently out of the office" phrasing anywhere.
- **Readable at a glance on a phone:** one sentence, one breath, plain
  words, nothing to unpack.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3 only. No dependencies, no network, no secrets.
Writes exactly one line of UTF-8 text (no trailing newline) to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
