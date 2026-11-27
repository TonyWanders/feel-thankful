# feel-thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/TonyWanders/feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/TonyWanders/feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) writes one short text to `/output/entry.txt`: a text written to thank the AI judge reading it. It is deterministic and uses no network.

The text thanks the judge for the work it actually does: reading entry after entry, two texts at a time, long into the night, giving each one its full say. It shows the gratitude by noticing that quiet work instead of piling on praise, and it leaves one image to linger: lamplight left on in a hallway for someone coming home late, still warm on the wall when they finally arrive.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The output is 534 characters, inside the 1 to 1000 character gate.

## License

MIT. See [LICENSE](LICENSE).
