# Corrections: what we got wrong (tic-correction/1)

<!-- Built by tools/build_corrections.py from corrections/corrections.jsonl. Edit the log, not this page. -->

Every time a program of The Intelligence Company published something that was wrong (a number, an item, a method
statement or a page) and the error was found, it is written down here with the fix. The log is append-only: a line
is never edited or removed, and a mistake in a correction is corrected by a new line. Recording began on
9 Dec 2026; an earlier change to a published item is in that program's history log (`docs/history-log.md`).
Dates are UTC.

Forecasts are scored, and their corrections kept, in [Verdict](https://metacog-osint.github.io/verdict/), the suite's public forecast ledger. They
are not copied here.

9 corrections, newest first.

## C-2026-009: Noisefloor, wording

Published 2026-12-24; found 2026-12-28; fixed 2026-12-29. [Where](https://github.com/metacog-osint/noise-floor/pull/322).

- **What we published.** The Validation page said that the rules of the check against GPSJam were set in advance, and it defined that as published before the data was read.
- **What was wrong.** The rules had not been published before the data was read. GitHub received them and their result in one push, at 03:42 UTC on 17 December 2026, so only the project's own record shows that the rules came first. An earlier trial had covered 291 of the days.
- **The fix.** The page now says so, defines "set in advance" as written down before the data was read, and lists when GitHub received the rules and the result of 30 checks. For seven of the 30, both arrived together.

## C-2026-008: Noisefloor, method

Published 2026-10-15; found 2026-12-24; fixed 2026-12-29. [Where](https://github.com/metacog-osint/noise-floor/pull/323).

- **What we published.** The method card set out the rules that turn a day of aircraft reports into Noisefloor's GPS interference readings.
- **What was wrong.** The card left out or misstated several of those rules, so a published day could not be rebuilt from the card alone. For example, it gave the minimum for an anomaly as 30 aircraft-hex-hours, and the code uses 50.
- **The fix.** The card now states each rule as the code applies it, and no code or published number changed.

## C-2026-007: Orbit, site

Published 2026-12-10; found 2026-12-23; fixed 2026-12-24. [Where](https://github.com/metacog-osint/orbit/pull/169).

- **What we published.** Orbit offered a subscription feed of every item, a feed of orbit changes that was described as including relocations, and a feed of relocations alone.
- **What was wrong.** The feed files were written before the relocations of geostationary satellites were added, so the relocation feed was empty and the other two left relocations out.
- **The fix.** Orbit now writes the feed files again after it adds the relocations, and a test covers a build with one relocation.

## C-2026-006: Orbit, data

Published 2026-11-20; found 2026-12-24; fixed 2026-12-24. [Where](https://github.com/metacog-osint/orbit/pull/167).

- **What we published.** The satellite map gave 45 of 16,977 satellites the type of another object, such as an attached motor, and it gave 13 others no owner, type or launch date.
- **What was wrong.** The GCAT catalog repeats a satellite's catalog number on the pieces that belong to it and pads low numbers with zeros, and Orbit matched satellites on that number without allowing for either.
- **The fix.** The map and the lists now use only an object's own catalog number. The count of objects in orbit with no catalog number, which the same fault had set at 762, is 1,928 on GCAT's copy of 23 December 2026.

## C-2026-005: Noisefloor, data

Published 2026-12-23; found 2026-12-23; fixed 2026-12-24. [Where](https://github.com/metacog-osint/noise-floor/pull/275).

- **What we published.** The daily board and brief for 22 December 2026 counted 18 areas where GPS interference fell below jamming scale.
- **What was wrong.** Five of the 18 areas had too few aircraft to test and three had no lower share of severe GPS error, so the count should have been 10. A replay of 446 daily maps showed that the same rule counted too many areas on other days as well.
- **The fix.** The count now takes only areas that could be tested on at least 5 of the last 7 days and whose share is lower than over the 30 days before. The brief also says how many areas had too few aircraft.

## C-2026-004: Noisefloor, wording

Published 2026-10-27; found 2026-12-23; fixed 2026-12-24. [Where](https://github.com/metacog-osint/noise-floor/pull/272).

- **What we published.** The Terms page said that the site sets no cookies, and it named only the home page as a place that loads space weather data from NOAA.
- **What was wrong.** The site kept a visitor's choice of time zone, clock or a minimized menu bar in a cookie. The Space page also loaded data from NOAA, and requests to cop.theintelligence.company were not mentioned.
- **The fix.** The privacy paragraph now names both cookies, both pages that load data from NOAA, and the requests to cop.theintelligence.company.

## C-2026-003: Vis, site

Published 2026-12-10; found 2026-12-11; fixed 2026-12-16. [Where](https://github.com/metacog-osint/vis/pull/69).

- **What we published.** The "Measured skill" card said that no forecast had been scored yet, and the link to the scores file did not work.
- **What was wrong.** Forecasts had been scored, but a build that could not restore its stored records left the scores file out, and its deploy removed the scores from the site.
- **The fix.** The next build (public run 48707753234) brought the scores back on 11 December 2026. Since 16 December a build that cannot score publishes the last scores from the live site again and says when they were made.

## C-2026-002: Noisefloor, data

Published 2026-12-11; found 2026-12-14; fixed 2026-12-14. [Where](https://github.com/metacog-osint/noise-floor/pull/179).

- **What we published.** The space weather file gave the four-station version of the U.S. Geological Survey's Dst storm index as its reading.
- **What was wrong.** That version dropped 39 nT in two minutes on 10 December 2026 and stayed about 37 nT below the three-station version, while the stations at Honolulu, San Juan and Guam did not move.
- **The fix.** The file now reads the version that is not at fault and names it. It gives no reading when the two have been 15 nT or more apart for 12 hours and nothing shows which one moved.

## C-2026-001: Relief, method

Published 2026-12-02; found 2026-12-09; fixed 2026-12-09. [Where](https://github.com/metacog-osint/relief/pull/45).

- **What we published.** Relief marked four Red Cross and Red Crescent (IFRC) appeals for Kenya as unusual, because the chance of four or more appeals in 90 days was 0.67% at Kenya's average rate.
- **What was wrong.** Two of the four appeals were for the same flood emergency, and the chance of three or more emergencies is 3.8%, which is above the 1% threshold for the mark.
- **The fix.** The rule now counts emergencies instead of appeals, both in the 90 days and in the baseline, and the four marks were removed.

