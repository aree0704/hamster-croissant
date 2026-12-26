# I Thought You Said You’d Help
[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/aree0704/hamster-croissant/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/aree0704/hamster-croissant/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

![A tiny hamster digs two furrows through flour while hauling an enormous croissant with a laughing ladybird riding on top.](picture.jpg)

The hamster does all the pulling while the ladybird volunteers to steer.

## Making the picture

I made 22 pictures with OpenAI’s built-in image generation model across two rounds. In the first 14, the strongest picture had the ladybird pulling too. I tried three new scenes and five edits to see if the joke could land even faster. I compared the pictures at 200 pixels in both orders. What sold me on this one was the hamster looking up the rope at the only member of the rescue team having a wonderful time.

[The sketchbook](NOTES.md) includes the prompts, comparisons and final inspection.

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
