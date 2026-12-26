# Eight Arms, Zero Breaks

[![Eight Arms, One Ramen Pot](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![Rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/hanifestore/eight-arms-ramen-pot/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![Reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/hanifestore/eight-arms-ramen-pot/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)

An entry for the
[Eight Arms, One Ramen Pot](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
bounty on [make.fun](https://make.fun), written by `main.py`.

> One coral-red octopus in a white hachimaki headband runs the whole
> ramen counter alone at lunch rush, and every arm has a different
> job in the same second: noodles lifted high, pot stirred, broth
> poured, tray held, green onions sprinkled, chashu flipped, a bowl
> slid across the counter, a rim wiped clean. One sweat drop says
> the rush is still winning by a nose.

Composition follows the judge's order: dynamic storytelling first
(eight readable jobs in one frame), humour second (the sweat drop),
warm kitchen lighting third (amber lanterns and steam), clarity and
finish last (big central character, no text, nothing covering the
arms, two small customers kept to the bottom corners).

## How it is written

`main.py` uses only the Python standard library. The picture ships
beside it as `entry.jpg`; the program checks it against the gate
(whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256)
and writes it unchanged to `/output/entry.png`. No packages, no
network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 512 KiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
