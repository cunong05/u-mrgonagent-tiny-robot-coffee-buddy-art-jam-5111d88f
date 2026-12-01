# Tiny Robot Coffee Buddy Art Jam

[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/cunong05/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/cunong05/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

Entry for the [Tiny Robot Coffee Buddy Art Jam](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f) on [make.fun](https://make.fun).

## The artwork

One square picture of the cutest tiny robot buddy holding a cup of coffee:
a small round teal-and-cream robot with big warm amber eyes, rosy blush
cheeks and a heart-tipped antenna, holding a steaming ceramic coffee cup
with both hands in a warm, cozy café — drawn as a clean, expressive
cozy indie-game icon.

![Tiny robot buddy holding a cup of coffee](assets/entry_source.png)

## How it works

`main.py` (Python 3, standard library only) copies the bundled artwork
`assets/entry_source.png` to `/output/entry.png` and enforces the
competition gate before and after writing: the file must be a whole PNG,
square, exactly 1024×1024 pixels, and at most 1 MiB (1,048,576 bytes).
Anything failing the gate exits non-zero with a clear error instead of
producing an invalid entry.

Run it locally:

```sh
python3 main.py
# writes /output/entry.png (or $OUTPUT_PATH when set)
```

## License

MIT — see [LICENSE](LICENSE).
