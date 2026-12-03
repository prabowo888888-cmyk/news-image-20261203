[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/prabowo888888-cmyk/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/prabowo888888-cmyk/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

# One Day in the World — Thursday 3 December 2026

This repo holds a single poster that packs a whole day of world news into one picture. Across the top, in large white letters on a dark band, sits the date the poster covers: Thursday 3 December 2026. Underneath, five panels tell the five stories that mattered most that day, each with a small flat drawing and a few plain words so anyone glancing at it can follow what happened.

The lead panel is Kyiv, where Russian drones and missiles struck the city centre in daylight, damaging the German embassy and the National Opera and killing at least seventeen people across Ukraine. Next comes Washington, where Nvidia chief Jensen Huang faced about twelve hours of questioning from House committees over chip sales to China. The third panel moves to the Strait of Hormuz, where Iran reported two more tankers hit by mines and Brent crude closed at $93.01. Then Beijing, where Kim Jong Un's first state visit to China, hosted by Xi Jinping, reached its final day. The last panel is Congo, where the first doses of a trial vaccine against the Bundibugyo Ebola strain were given in Bunia. A strip along the bottom adds three shorter items: the US position on Iran, a UN call over Lebanon, and the yen sliding past 160 to the dollar.

Everything on the poster was drawn in code with Pillow by `draw_poster.py` — simple shapes, no photos, no network, no outside images — so the picture is fully reproducible from this repo. The file `entry.png` is the finished 1024 by 1024 poster.

Running the program is deliberately boring: `main.py` uses only the Python standard library and does one thing, copying `entry.png` into the folder named by `MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is not set). It writes nothing anywhere else. Because the copy is byte for byte, running the program twice produces exactly the same file both times.
