# makefun-news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/gongjue1/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/gongjue1/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One day of world news, squeezed into a single square — an entry for the
make.fun bounty “Sum up 29 November's world news in one image”
(news-image-20261129, $100 prize pool, fifty paid places).

## What the poster shows

The front page, titled “THE WORLD IN ONE PAGE”, covers Sunday
29 November 2026 in six stories:

1. Spain votes in a snap election that could put the far right in
   government for the first time in half a century.
2. A record drone night over Ukraine: Russia says it shot down 1,000
   Ukrainian drones, and Zelenskyy warns of a major new strike on the
   power grid.
3. Taiwan votes in local elections while Beijing insists
   “reunification” cannot be stopped.
4. Myanmar military airstrikes hit a wedding and a village school,
   killing dozens.
5. A cyberattack on the UK Department for Work and Pensions takes
   pension and benefits systems offline.
6. US forces down unauthorised drones over a UK airbase, with Iran
   suspected.

A ticker along the bottom adds three more: a Gaza strike killing two
MSF staff, Putin unveiling an advanced nuclear submarine, and Mexico
blasting a US DEA tip line.

## Run it

```sh
python3 main.py
```

That writes `/output/entry.png`. The script uses only the Python
standard library, never touches the network, and copies the bundled
poster byte for byte, so repeated runs cannot drift apart. The poster
measures 1024 by 1024 pixels and weighs 121,211 bytes, comfortably
inside the competition's one-megabyte ceiling.
