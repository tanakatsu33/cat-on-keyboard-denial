[![make.fun · u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/tanakatsu33/cat-on-keyboard-denial/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/tanakatsu33/cat-on-keyboard-denial/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

# Who, me?

An original picture-book tabby denies everything with a paw to its chest—while its other paw is still pressing the keyboard.

![Entry preview](preview.png)

## Run

Requires Python 3 and Pillow.

```sh
python3 -P -s main.py
```

Writes exactly one image to `/output/entry.png`. For a local preview:

```sh
python3 -P -s main.py --output preview.png
```

Deterministic Pillow shapes, hand-drawn screen glyphs, no network, fonts, external assets, or randomness. Rendered with 3× supersampling. Output guards verify PNG integrity, dimensions ≤1024, and size ≤1 MiB.

Final verified output: **960 × 960 PNG, 207,156 bytes**.

See `TOURNAMENT.md` for the three-concept ranking and `REVIEW.md` for the draft critique and revision decisions. MIT licensed.
