# Readings behind the crisis replay

These files hold the derived readings behind the method note
[Did open sources move before major crises?](../crisis-leadup-replay.md). The note compares the run-up to 11 crises
with matched control periods. `python tools/crisis_replay.py` rebuilds the note's results tables from these files, and
with `--check` it compares them with the note. The folder holds numbers worked out from the sources and no source data.

## Files

| File | What it holds | Source and terms | Pulled (UTC) |
|---|---|---|---|
| `windows.csv` | The 108 windows that were read, which are 18 cases with five control periods each | The case list in the note | |
| `gdelt.csv` | News share, violent events, protest events and news tone | [GDELT Project](https://www.gdeltproject.org/about.html) 1.0 event files, open use with citation and link | 21 Nov 2026 |
| `wikipedia.csv` | Views of the country's article on the English Wikipedia | [Wikimedia](https://dumps.wikimedia.org/legal.html) pageviews, CC0 | 21 Nov 2026 |
| `heat-detections.csv` | Heat detections by the MODIS sensors | [NASA FIRMS](https://www.earthdata.nasa.gov/engage/open-data-services-software/data-information-policy) country files, NASA open data | 21 Nov 2026 |
| `uk-travel-advice.csv` | Updates to the UK's advice on travel to the country | GOV.UK [foreign travel advice](https://www.gov.uk/foreign-travel-advice). Contains public sector information licensed under the Open Government Licence v3.0 | 21 Nov 2026 |
| `us-travel-advisories.csv` | Levels of the US travel advisory for the country | US State Department [travel advisories](https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html), public domain by the [Department's statement](https://www.state.gov/copyright-information), read from captures held by the [Internet Archive](https://archive.org/) | 27 Nov and 7 Dec 2026 |
| `plan-2026-11-21.md` | A copy of the study's plan with 13 of its 378 lines removed. [The note](../crisis-leadup-replay.md#the-plan-and-its-date) gives the hash of the full file and says what a reader can check | Written for this study | |
| `crises-and-controls.svg` | The chart in the note, drawn by `python tools/crisis_replay.py --chart` | The five sources above | |

## Columns of `windows.csv`

| Column | Meaning |
|---|---|
| `case` | The case, named as in the note |
| `group` | `crisis-named`, `crisis-surprise`, `alarm` (no war followed) or `election` |
| `window` | `case` is the run-up to the event. `earlier-1` and `earlier-2` are the same dates in two earlier years. `elsewhere-1` to `elsewhere-3` are the same dates in three other countries |
| `country_code`, `country` | The country that was read, with its two-letter ISO code. Kosovo has the user-assigned code XK |
| `day0` | The UTC date that the days are counted back from. It holds the start of the event or, where the hour is uncertain, the local midnight before it. Sudan counts from the midnight before 14 April 2023, because sources differ on whether fighting began that evening |

## Columns of the indicator files

| Column | Meaning and unit |
|---|---|
| `case`, `window` | The window, as in `windows.csv` |
| `indicator` | One of the eight indicators below |
| `scale` | `days`, `weeks` or `months`, as set out in the note |
| `read_days`, `base_days` | Days with data in the period read, and in the earlier period that it is compared with |
| `read_median` | Median of the daily values in the period read, in the indicator's unit |
| `base_q1`, `base_median`, `base_q3` | First quartile, median and third quartile of the daily values in the comparison period, in the same unit. Quartiles are interpolated, with both ends included |
| `read_total`, `base_total` | Number of detections or updates in the period read, and in the comparison period |
| `level_before` | Last advisory level seen in the comparison period, from 1 to 4 |
| `read_highest`, `read_lowest` | Highest and lowest advisory level seen in the period read |
| `reading` | `up`, `down`, `steady` or `not-read` |

| Indicator | Value for one day | Direction expected before a crisis |
|---|---|---|
| `news-share` | Articles GDELT counts for events in the country, as a share of the articles it counts for all events | Up |
| `violent-share` | Share of the country's events coded as assault, fighting or mass violence (CAMEO 18, 19 and 20) | Up |
| `protest-share` | Share of the country's events coded as protest (CAMEO 14) | Up |
| `news-tone` | Median of GDELT's average tone for the country's events. Zero is neutral, and coverage below zero is negative | Down |
| `wikipedia-views` | Views of the article, as a share of all views of the English Wikipedia, both without known bots | Up |
| `heat-detections` | Number of detections in the country | Up |
| `uk-advice-updates` | Number of updates | Up |
| `us-advisory-level` | Level from 1 to 4 | Up |

Shares are fractions from 0 to 1. From 1 April 2013 a GDELT day is the day on which GDELT added the event. Before then it
is the day of the event.

## Rules for a reading

- **Enough data.** At least five sevenths of the period read and half of the comparison period must have data. A window
  with less is marked `not-read`.
- **Levels** (news and Wikipedia). A reading is `up` when the median read is at least 1.25 times the comparison median
  and above the third quartile. It is `down` when 1.25 times the median read does not exceed the comparison median, and
  the median read is below the first quartile.
- **Counts** (heat detections and UK updates). One period's daily rate must be at least 1.5 times the other's, and the two
  periods need at least four events together. If the rate had been the same in both, the chance of a split at least that
  uneven must be 0.10 or less (exact binomial).
- **US advisory.** A reading is `up` when a day in the period read shows a higher level than the last level seen in the
  comparison period. It is `down` when no day is higher and one is lower.

**News tone.** In 215 of the 324 tone rows the comparison median is below zero. Multiplying a negative number by 1.25
lowers it, so any fall then meets the first half of the rule for levels. The fall only has to leave the middle half of the
comparison period. The script also prints the tone rows under a stricter rule, in which tone has to change by a quarter of
its size. No comparison passes the test under either rule.

## Gaps in the data

- Wikimedia counted views in another way before 1 July 2015, so no Wikipedia window starts earlier. The Philippines has no
  Wikipedia readings, because the pull used a title that returned data for only 17 days.
- FIRMS had no country file for 2026, so the days and weeks before February 2026 are not read. No file was found for North
  Korea or North Macedonia.
- The change history of UK travel advice begins between November 2018 and June 2019, depending on the country.
- US advisory levels begin with the capture of 16 February 2018. Days without a capture are missing, and so are the days in
  2023 when the list gave no single level for Israel.

## Readings left out

- **Internet interference tests.** OONI's licence, CC BY-NC-SA 4.0, asks that adapted data carry the same licence, and
  this repository carries another one.
- **Routed internet address blocks.** The note did not read this indicator.
- **GPS interference.** The source states no terms for reuse.
- **Aircraft over Iran, exchange rates, the oil price and the last 72 hours.** The note describes them, and its tables do
  not use them.

## Correction of 30 December 2026

The first text of the note, of 14 December, read the alarm over Ukraine in spring 2021 on data for Russia. The plan named
Ukraine, and the files here hold the readings for Ukraine. The note lists the three counts that this changed. The test of
crises against their controls does not use the alarms.
