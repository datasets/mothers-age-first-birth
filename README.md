Women in the EU had their first child at 29.9 on average in 2024, a year later than in 2013 (28.8), and the age rose in every one of the 27 member states over that time. Within the EU, Italy has the oldest first-time mothers (31.9), followed by Luxembourg, Spain, Greece and Ireland; Bulgaria (26.9) and Romania (27.2) have the youngest. This dataset gives the mean age of women at the birth of their first child in European countries, from 1968 in Denmark and from the 1980s or 1990s in most others, from Eurostat.

## What stands out

- **In 12 EU countries the average first-time mother is 30 or older.**
- **The change has been fastest in central and eastern Europe**: in Czechia the age rose from 23.3 in 1995 to 29.0 in 2024, in Poland from 23.7 to 28.7, and the Baltic states and Poland have each added about two years since 2013.
- **Denmark has the longest record**: 23.5 in 1968, 30.3 in 2024.

## Data

- `data/mothers-age-first-birth.csv`: one row per country per year: the mean age of women at the birth of their first child, with Eurostat's notes on breaks in the series, estimates and provisional figures. It covers the EU, its 27 members, and other European countries where Eurostat has figures; series start in different years.

The mean age is calculated from births by the mother's age and birth order. The latest figures for some countries and the EU are estimated or provisional. A rising age at first birth usually goes with fewer children per woman, but this file has the age only.

## Source and licence

Eurostat, [Fertility indicators (demo_find)](https://ec.europa.eu/eurostat/databrowser/view/demo_find/default/table), indicator "mean age of women at birth of first child", via the Eurostat dissemination API. Eurostat data may be reused free of charge with acknowledgement of the source, under CC BY 4.0 ([copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)); this package is also CC BY 4.0. Please credit Eurostat. One exception: Eurostat's notice says data for countries outside the EU, the European Free Trade Association and the official candidates may not be reused for commercial purposes. Here that means the United Kingdom, Armenia, Azerbaijan, Belarus, Kosovo and San Marino.

## Upkeep

Updated annually. A GitHub Actions job checks Eurostat monthly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. Eurostat adds each year's figures in spring and sometimes revises earlier years.
