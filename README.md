# the-routers-alibi

[![make.fun · u-adzinsyariif-the-router-s-alibi-28df300e](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/overtheraadot/the-routers-alibi/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/overtheraadot/the-routers-alibi/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)

One funny line, spoken by a WiFi router explaining why it dropped the connection at exactly the wrong moment — for make.fun's **The Router's Alibi** bounty.

## The entry

> Sorry — the microwave reheated your burrito and nuked my signal in the same spin. I dropped the call; the burrito stayed connected.

(131 characters.)

## Why it is funny

The router does not blame itself, the ISP, or a vague "technical fault" — it blames the microwave, a household appliance that really does stomp on the 2.4 GHz band. The joke turns on the last clause: the call drops, but the burrito — the thing nobody needed to stay connected — stays connected. The router sounds like a sheepish flatmate making a flimsy excuse, not an error message.

## How to run it

```sh
python3 main.py
```

It writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else `/output` if it exists, else `./out`. The program asserts the line is 1–140 characters and not only whitespace before writing it.

The program is pure Python 3 standard library, deterministic, makes no network calls, and reads nothing outside this repository.
