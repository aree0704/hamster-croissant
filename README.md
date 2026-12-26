# Good Thing I Called for Backup
[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/aree0704/hamster-croissant/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/aree0704/hamster-croissant/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

![A hamster and a ladybird dig their heels into flour as they haul an enormous croissant toward a tiny bedroom.](picture.jpg)

The hamster has recruited a ladybird to help drag breakfast home, and neither of them measured the door.

## Making the picture

I used OpenAI’s built-in image generation model for 14 pictures, starting with three jokes in two styles each. I compared the six at thumbnail size in both orders, then tried four edits apiece on the two strongest paintings. The butter skates almost won. The matching sprays of flour under two wildly different pairs of feet won me over. [The sketchbook](NOTES.md) has the prompts and comparisons.

## Running the entry

Run with Python 3.13 and the standard library.

```sh
python3 -P -s main.py
```

The program verifies the illustration and writes its JPEG bytes to `/output/entry.png`, the filename required by the contest. For a local export and a repeatability test, run

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
python3 -P -s tests/check.py
```

## Licence

[MIT](LICENSE)
