# Did open sources move before major crises? A replay with controls

*Method note, The Intelligence Company. Text of 14 Dec 2026, corrected on 30 Dec 2026 (see
[Data and code](#data-and-code)). Every reading here is a **replay** of past data, not a forecast record. It describes what
moved against its own earlier level. It makes no claim about cause or intent, and it sets no probability for any future
event.*

## Bottom line

- **No signal separated crises from ordinary periods.** We compared the run-up to 11 crises with matched control periods,
  across ten public indicators and three time scales. None of the 30 comparisons passed the test set in advance.
- **This is "no difference shown", not "no effect".** With 11 crises in nine places, only a strong and regular signal could
  have passed.
- **The closest signal was reader attention.** Wikipedia views of the country's article rose in the days before 3 of 8
  readable crises and in none of their 40 control periods. That fell short of the test, and three windows
  that need older data are still unread. It could change the result.
- **Press attention also rose before scares.** At the days scale, a country's share of world news rose before 2 of 4 alarms
  that led to no war, and before 3 of 11 crises. A rise in coverage alone did not tell the two apart.

## Why controls matter

Look back from any war and something will have been rising. The question is whether it also rises when nothing follows.
So each case here is read beside five control periods, and a separate group of alarms with no war is read the same way.

## What was compared

**18 cases in four groups.**

| Group | Cases |
|---|---|
| Crisis, named (6) | Ukraine 2014 and 2022, Tunisia 2010, Egypt 2011, Iran June 2025 and February 2026 |
| Crisis, surprise (5) | Israel October 2023, Sudan April 2023, Myanmar February 2021, Afghanistan August 2021, Niger July 2023 |
| Alarm, no war (4) | Ukraine spring 2021, Taiwan August 2022, Iraq January 2020, North Korea September 2017 |
| Election (3) | Romania 2024, Brazil 2022-23, Taiwan 2024 |

**Five controls per case:** the same dates in two earlier years at the same place, and the same dates in three other
countries within reach, drawn by a fixed rule and not by hand. A control that held its own crisis stayed in.

**Three tested time scales,** counted back from the start of the event:

| Scale | Period read | Compared with |
|---|---|---|
| Days | 10 to 4 days before | 24 to 11 days before |
| Weeks | 38 to 11 days before | 122 to 39 days before |
| Months | 128 to 39 days before | 493 to 129 days before |

**What counts as a move.** A level has to change by at least a quarter and leave the middle half of its baseline. A count
has to change by at least half, and by more than chance would explain (exact binomial p of 0.10 or less, at least four
events). A travel advisory has to change level. Each indicator's expected direction was written down first.

**The test.** For each indicator and scale we took the share of crises that moved as expected, minus the share of their
controls that did. We then asked how often that gap would appear if the crisis label were dealt at random among each case
and its controls. Two cases at one place count as half each. Thirty comparisons invite lucky hits, so the results are
corrected together (Benjamini-Hochberg, false discovery rate 0.10). A comparison needs at least 6 readable crises; one
without them counts as not passing.

The cases, controls, indicators, scales and test were fixed in writing on 21 Nov 2026, before any series was opened. The
plan was not publicly registered, and its author knew how every case ended.

## Results

Shares are weighted as described above. p is the exact probability of a gap at least this large under random labels.

| Indicator | Scale | Crises read | Crises that moved | Controls that moved | p | Passed |
|---|---|---|---|---|---|---|
| Wikipedia views of the country article | Days | 8 | 31% | 0% | 0.005 | no |
| | Weeks | 8 | 31% | 3% | 0.009 | no |
| | Months | 8 | 23% | 3% | 0.07 | no |
| Protest events, share of the country's events | Days | 11 | 33% | 7% | 0.03 | no |
| | Weeks | 11 | 0% | 4% | 1.00 | no |
| | Months | 11 | 11% | 3% | 0.21 | no |
| Country's share of world news articles | Days | 11 | 22% | 18% | 0.45 | no |
| | Weeks | 11 | 28% | 16% | 0.25 | no |
| | Months | 11 | 22% | 4% | 0.05 | no |
| Violent events, share of the country's events | Days | 11 | 39% | 27% | 0.29 | no |
| | Weeks | 11 | 17% | 12% | 0.40 | no |
| | Months | 11 | 0% | 6% | 1.00 | no |
| News tone (expected to fall) | Days | 11 | 39% | 23% | 0.20 | no |
| | Weeks | 11 | 0% | 9% | 1.00 | no |
| | Months | 11 | 0% | 7% | 1.00 | no |
| Satellite heat detections | Days | 10 | 35% | 26% | 0.31 | no |
| | Weeks | 10 | 29% | 23% | 0.35 | no |
| | Months | 11 | 44% | 18% | 0.07 | no |
| UK travel advice updates | Days | 8 | 0% | 3% | 1.00 | no |
| | Weeks | 8 | 8% | 0% | 0.17 | no |
| | Months | 8 | 0% | 13% | 1.00 | no |
| US travel advisory level | Days | 7 | 0% | 2% | 1.00 | no |
| | Weeks | 7 | 0% | 8% | 1.00 | no |
| | Months | 7 | 9% | 15% | 0.67 | no |
| Internet interference tests (OONI) | All three | 4 | not tested | | | no |
| Routed internet address blocks | All three | 0 | not read | | | no |

The smallest p had to be at or below 0.0033 to pass alone, and the two smallest at or below 0.0067 to pass together. They
were 0.0046 and 0.0093.

**Crises beside alarms, days scale** (plain counts; four alarms are too few for a test):

| Indicator | Crises | Alarms with no war |
|---|---|---|
| Share of world news up | 3 of 11 | 2 of 4 |
| News tone down | 5 of 11 | 2 of 4 |
| Violent events share up | 5 of 11 | 2 of 4 |
| Protest share up | 3 of 11 | 2 of 4 |
| Wikipedia views up | 3 of 8 | 2 of 4 |

**The Wikipedia rises** came before Ukraine 2022, Iran 2026 and Afghanistan 2021, at both days and weeks. They did not come
before Iran 2025, Israel 2023, Sudan 2023, Myanmar 2021 or Niger 2023. The five surprise cases gave one rise between them.

**The last 72 hours** were read for six cases and described, never tested. The country's share of world news rose before
Ukraine 2022 (2.2 times its usual level) and before the August 2022 alarm over Taiwan (6.8 times). It was steady before Iran
2025, Iran 2026, Israel 2023 and North Korea 2017.

**Too few cases to test.** Aircraft seen over Iran were steady in the days before both Iranian cases. At the weeks scale they
were steady before June 2025 and lower before February 2026, when the volunteer receiver network was also changing.
Exchange rates and the oil price read flat at every readable days and weeks window before a crisis, but the 25% threshold is
too coarse for either.

## Data and code

![Dot plot of how often each of eight sources moved before crises and before control periods, at three time scales. No difference passed the test.](crisis-leadup/crises-and-controls.svg)

The folder [`crisis-leadup/`](crisis-leadup/README.md) holds the derived readings for all 108 windows, with their sources,
terms and dates. The script [`tools/crisis_replay.py`](../tools/crisis_replay.py) works out each reading again from its
numbers and rebuilds the two results tables above. It also draws [the chart](crisis-leadup/crises-and-controls.svg).

Two rows of the results table cannot be rebuilt from the folder. The OONI readings are not published here, because OONI's
licence asks that adapted data carry the same licence, and this repository carries another one. The routed address blocks
were not read for this note, so they have no readings.

**Correction, 30 Dec 2026.** The alarm over Ukraine in spring 2021 was first read on data for Russia. The plan named
Ukraine, and the alarm is now read on data for Ukraine. At the days scale, news share rises before 2 of the 4 alarms
instead of 3, news tone falls before 2 instead of 3, and Wikipedia views rise before 2 instead of 1. Two shares of controls
had also been rounded twice. Heat detections at days are 26% instead of 27%, and US advisories at months are 15% instead of
14%. The test gives the same result as before.

## What this cannot show

- **Small numbers.** If one control in ten moves by chance, a signal has to appear before about five of nine independent
  places to pass. A real but occasional signal would be missed.
- **Missing pieces, counted as not passing.** Wikipedia readings before July 2015 are unread, which leaves out Ukraine 2014,
  Tunisia and Egypt. Routed address blocks are unread. OONI reached 4 crises.
- **A ceiling on US advisories.** Iran and Afghanistan were already at the highest level, so no rise was possible. Israel had
  no single published level in 2023.
- **News tone followed a looser rule.** The rule for levels multiplies by 1.25. Most tone baselines are below zero, where any
  fall meets that rule, so tone only had to leave the middle half of its baseline. If tone had to change by a quarter of its
  size, it would have moved before 22% of crises and 22% of controls at the days scale. Nothing passes either way.
- **Older press data was filled in later.** GDELT entries before April 2013 are a backfill, not what a reader saw at the time.
  This affects Tunisia, Egypt and part of Ukraine 2014.
- **These indicators only.** Nothing here tests imagery, shipping, closed sources or an analyst's reading of what officials said.

**One check changed the p-values, not the result.** The plan estimated each p from 10,000 random draws. Two of those
estimates sat close to the limit (0.0036 and 0.0075), so we calculated all 24 exactly, after seeing the results. Nothing
passes either way. Nor does anything pass if the exact values are corrected over only the 24 comparisons that could be read.
The random-draw estimates would have passed two Wikipedia comparisons under that looser count, which is why the exact
values are shown.

## What it means for reading our sites

A measure that is high against its own baseline is a reason to look, not a warning. This study gives no support for
treating any one of these measures, alone, as a sign that a crisis is coming.

## Sources and licences

Only derived readings are given here, not source data.

- [GDELT Project](https://www.gdeltproject.org/about.html), events and 15-minute files: open use with citation and link.
- [Wikimedia](https://dumps.wikimedia.org/legal.html) pageviews: CC0.
- [NASA FIRMS](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-information-policy), MODIS heat detections: NASA open data.
- UK [foreign travel advice](https://www.gov.uk/foreign-travel-advice), update history: Open Government Licence v3.0.
- US State Department [travel advisories](https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html), public domain by the [Department's statement](https://www.state.gov/copyright-information), read from captures held by the [Internet Archive](https://archive.org/).
- [OONI](https://ooni.org/) measurements: CC BY-NC-SA 4.0.
- [adsb.lol](https://www.adsb.lol/docs/open-data/historical/) contributors, aircraft history: ODbL 1.0.
- [European Central Bank](https://www.ecb.europa.eu/) reference rates, and Brent spot price from the [US Energy Information Administration](https://www.eia.gov/).

GPS interference readings were made for a few cases and are left out, because their source states no terms for reuse. They had
too few cases to test.

*Prepared with AI assistance (Claude, Anthropic).*
