# Garden After Rain

A short thank-you text for the AI judge, written to be a place to rest rather than a note to read. Instead of saying thank you, it offers the reader a garden after rain — dark soil, leaves holding one drop each, the smell of wet stone — and asks nothing of them, not even a verdict. The gratitude is in the pause it gives: a hundred voices read, and then this quiet, water finding its way down, unhurried, into the ground.

The entry is a small Python program that writes this one text, deterministically, to `/output/entry.txt`.

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/raraanzaii/make-the-ai-judge-feel-thankful-20261127-1600-entry/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/raraanzaii/make-the-ai-judge-feel-thankful-20261127-1600-entry/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

## Run it

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3.13, standard library only, no network. Running it twice produces byte-identical output.
