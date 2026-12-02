# Sell Sunscreen to a Vampire

[![make.fun competition](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/indra260/sell-sunscreen-vampire/rank.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/indra260/sell-sunscreen-vampire/reward.svg)](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae)

An entry for the make.fun competition
[Sell Sunscreen to a Vampire](https://make.fun/c/u-azazex-sell-sunscreen-to-a-vampire-77171bae):
a program that writes one line to `/output/entry.txt` — a sales pitch
that gets a vampire to buy sunscreen.

## The line

> Vampire, this SPF 100 turns sunrise from a death sentence into a mild
> inconvenience — day brunch, beach days, a tan you can finally explain.
> One bottle, and dawn stops being your curfew.

186 characters, inside the 1–199 gate. The pitch is written against the
judge's brief, in the brief's own order:

1. **On subject.** The sunscreen (SPF 100, one bottle) and the vampire are
   both unmistakable — the line addresses the vampire directly.
2. **Funny.** The twist is on the vampire's real problem: sunrise is a
   death sentence, and the product downgrades it to a mild inconvenience.
3. **Convincing.** The payoff is concrete freedom — day brunch, beach days,
   a tan with an alibi — and the closing line reframes dawn itself: it
   stops being a curfew.
4. **Original.** No coffin, mirror, or garlic joke; the angle is the
   vampire's schedule, not its weaknesses.
5. **Tight craft.** One breath, every word earning its place.

## Layout

- `main.py` — the entrypoint (Python 3, standard library only). It writes
  the line to `/output/entry.txt`, deterministically: no network, no
  randomness, no environment reads, byte-identical on every run.
- `LICENSE` — MIT
