# Corrections: what we got wrong (tic-correction/1)

<!-- Built by tools/build_corrections.py from corrections/corrections.jsonl. Edit the log, not this page. -->

Every time a program of The Intelligence Company published something that was wrong (a number, an item, a method
statement or a page) and the error was found, it is written down here with the fix. The log is append-only: a line
is never edited or removed, and a mistake in a correction is corrected by a new line. Recording began on
9 Dec 2026; an earlier change to a published item is in that program's history log (`docs/history-log.md`).
Dates are UTC.

[Verdict](https://verdict.theintelligence.company/), the suite's public forecast ledger, scores the forecasts registered there and keeps their
corrections. They are not copied here.

71 corrections, newest first.

## C-2027-004: Verdict, wording

Published 2026-11-19; found 2026-12-28; fixed 2027-01-01. [Where](https://github.com/metacog-osint/verdict#readme).

- **What we published.** Verdict's README said that an evidence file is "Written with each resolution".
- **What was wrong.** The files began on 19 November 2026 UTC. The eight resolutions made before that date have only the evidence link on their ledger line, and so does the forecast that was voided on 7 December 2026.
- **The fix.** The README now gives the start date and says which lines have no file.

## C-2027-003: Verdict, wording

Published 2026-12-15; found 2026-12-30; fixed 2027-01-01. [Where](https://github.com/metacog-osint/verdict/pull/47).

- **What we published.** Verdict's page said that two of COP's direction words were void "because too few days were read".
- **What was wrong.** Every layer that was followed up had been read on all seven days. The two words were void because a logged correction of 27 November 2026 left their press layer out of the check, after Watchfloor had widened the count behind it.
- **The fix.** The page now says that a layer that had moved could not be compared the next week. The count of two did not change.

## C-2027-002: Verdict, data

Published 2026-11-16; found 2026-12-30; fixed 2027-01-01. [Where](https://github.com/metacog-osint/verdict/pull/47).

- **What we published.** On most days from 16 November 2026, the "Ledger updated" line on Verdict's page gave a date that was later than the newest ledger entry. From 8 to 28 December it gave dates up to 28 December, and the newest entry was from 7 December.
- **What was wrong.** The line also took in the day on which an event was added to Verdict's calendar, which does not change the ledger.
- **The fix.** The line now follows the forecasts, resolutions and clusters in the ledger alone. No ledger entry changed.

## C-2027-001: Verdict, wording

Published 2026-11-28; found 2026-12-30; fixed 2027-01-01. [Where](https://github.com/metacog-osint/verdict/pull/47).

- **What we published.** From 28 November 2026, Verdict's page said that Vis's own figures "were built from a different copy of the stores, so they were not compared" with Verdict's scores of Vis's forecasts.
- **What was wrong.** The check set Verdict's total of forecasts beside a Vis total that also counts its low ceiling and thunderstorm trials, so the two could not match. On the stores of 30 December 2026, both programs had 195,672 forecasts for the hazards that Verdict scores, and their figures agreed.
- **The fix.** The check now counts forecasts by hazard. The page gives the real reason and says at how many scorings the two were compared. No score changed.

## C-2026-067: Watchfloor, wording

Published 2026-11-18; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** Watchfloor's Rising page gave a number of "independent origins", later "separate texts", behind each country's articles. For Cuba on 28 December 2026 it gave 7,206 for 7,514 articles.
- **What was wrong.** The number counts links with different words in them, which overstates the number of texts. Copies whose links differ by one word count separately, and so does each link with no readable words, of which Cuba had 710. The number of separate reports is therefore lower.
- **The fix.** The page now says that it counts differently worded links, and the feed says "at least" before the size of the largest group. No count changed.

## C-2026-066: Watchfloor, wording

Published 2026-10-31; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** Watchfloor's About and Sources pages said that some websites are left out of GDELT's articles, because they are not news or only copy it.
- **What was wrong.** The list is applied to stories and to the story counts of zones and topics. The country and violence counts include those websites. On 28 December 2026 they supplied 1,414 of the 59,276 articles in the country counts, or 2.4%, and 14% of those for Greece.
- **The fix.** The pages now say which counts the list applies to. No count changed.

## C-2026-065: Watchfloor, wording

Published 2026-11-15; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** Watchfloor's zone pages said that GDELT, its main source, "carries no wire services".
- **What was wrong.** GDELT carries none of Reuters, AP and AFP, but it does carry some national news agencies. Its event files for 28 December 2026 hold links to Anadolu, EFE and Xinhua, among others.
- **The fix.** The pages now name the three agencies that GDELT does not carry and say that it carries some national ones.

## C-2026-064: Watchfloor, wording

Published 2026-10-29; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** Watchfloor's Rising page headed its second list "elevated for weeks", and said that the list held countries with at least twice their usual level of the last 90 days.
- **What was wrong.** The rule reads one day, so a country can be listed after a single high day. The page also did not say that a country needs at least 40 articles, or 15 that report violence, or that events dated more than two days before their file are skipped.
- **The fix.** The heading is now "at twice the 90-day median or more", and the page states the one-day test, the minimum counts and the skipped events. The lists did not change.

## C-2026-063: Watchfloor, data

Published 2026-11-01; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** On four days from 31 October to 26 December 2026, Watchfloor showed a dash for a watch topic, and its feed said "no score yet". The topic was GPS jamming and counterspace on three of the days and undersea infrastructure on the other.
- **What was wrong.** The days were complete and the topics had no stories, so the reading was 0. The missing zeros were also left out of the 28-day comparison for later days.
- **The fix.** Those days now read 0 on the site and in the feed. New days record the zero and count it in later comparisons. Scores already stored were not recalculated.

## C-2026-062: Watchfloor, wording

Published 2026-10-29; found 2026-12-30; fixed 2026-12-31. [Where](https://github.com/metacog-osint/more-context/pull/74).

- **What we published.** Watchfloor's map gave the number of violent events shown for a zone or for all zones, for example 400 for all zones on 28 December 2026.
- **What was wrong.** The list behind the map stops at 400 events, and the page did not say so. For all zones on 28 December there were 1,973.
- **The fix.** The map now gives both numbers and says that it shows the events with the most sources.

## C-2026-061: Context, site

Published 2026-12-30; found 2026-12-30; fixed 2026-12-31. [Where](https://context.theintelligence.company/shift-alerts).

- **What we published.** Context's What changed page was blank from about 22:49 UTC on 30 December 2026 to about 04:27 UTC on 31 December.
- **What was wrong.** The release that corrected the page's list of status changes left one list undefined while the earlier run was loading, and the page stopped with an error.
- **The fix.** The missing list is defined, and a test runs the comparison in that state.

## C-2026-060: Context, wording

Published 2026-12-15; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/regional).

- **What we published.** Notes in Context's zone panel described the 24-hour tone difference as "Tone change vs 7-day average", and a coverage spike as more than 1.5 times a window's share of the last 48 hours.
- **What was wrong.** The difference is the tone of the last 24 hours minus that of the last 48 hours. A spike is a story count at least 3.09 deviations above the same shift on the zone's past 14 days.
- **The fix.** Both notes now describe the calculation that is used. No figure changed.

## C-2026-059: Context, site

Published 2026-12-15; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/shift-alerts).

- **What we published.** The What changed page listed the zones whose status had changed since the run before.
- **What was wrong.** It listed a zone only when it began to read worsening or improving. For the run of 30 December 2026 at 00:15 UTC it did not list the changes of Ethiopia and Eritrea, from worsening to holding, or of Myanmar, from too few stories to holding.
- **The fix.** The page now lists every change of status.

## C-2026-058: Context, site

Published 2026-12-15; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/shift-alerts).

- **What we published.** Context's What changed page offered coverage spikes for the last 24 hours and the last 7 days, and gave the number of zones with a spike in each.
- **What was wrong.** The program tests the 12-hour shift only. Both of the other views always showed 0, because no test for them exists.
- **The fix.** The page now shows spikes for the latest 12-hour shift only.

## C-2026-057: Context, wording

Published 2026-12-30; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/feeds/feed.json).

- **What we published.** After the run of 30 December 2026 at 00:15 UTC, all 22 entries in Context's Atom and JSON feeds said "Last change: none".
- **What was wrong.** Six zones had changed status since the run before it. That run was the first under a new version of the status rule, so the program did not compare the two, and it printed that as no change.
- **The fix.** The first run under a new rule now states no last change, and the feeds no longer print "none".

## C-2026-056: Context, data

Published 2026-12-10; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/feeds/feed.json).

- **What we published.** Context's Atom and JSON feeds gave each entry a publication time.
- **What was wrong.** The time was the start of the 12-hour shift that the run measured, so every entry without a change of status was dated 12 hours before the run that made it. On 30 December 2026 all 22 entries read 29 December, 12:15 UTC, and the run was at 00:15 UTC on 30 December.
- **The fix.** An entry now carries the time of the last change of status, or else the time of the run.

## C-2026-055: Context, method

Published 2026-12-15; found 2026-12-30; fixed 2026-12-31. [Where](https://context.theintelligence.company/method).

- **What we published.** Context's method page said that a zone reads worsening when its 7-day tone has fallen by 1 or more. In the run of 30 December 2026 at 00:15 UTC, India-Pakistan and DRC-Rwanda read worsening on that test alone.
- **What was wrong.** The 7-day tone ended with the run before the one being judged, so it left out the newest shift. With that shift the falls are 0.95 and 0.92, which is under the limit, and 4 of 16 zones would have read worsening where the page said 6. In a replay of 886 stored zone-runs, 15 calls change.
- **The fix.** The 7-day and 30-day tones now include the shift being judged, from the run of 31 December at 00:15 UTC. The rule is now same-shift-14d-4, and earlier calls keep the label of the rule that made them.

## C-2026-054: Context, data

Published 2026-12-15; found 2026-12-30; fixed 2026-12-31. [Where](https://context.theintelligence.company/).

- **What we published.** Context gave each zone's article count for "the last 7 days" on 15 December 2026 or earlier, and until 30 December. For the run of 30 December at 00:15 UTC it gave 13,398 articles for Cuba and 51,842 for Ukraine.
- **What was wrong.** The count left out the newest 12-hour shift and scaled the shifts before it up to a full week. The 14 shifts of that week hold 15,046 articles for Cuba and 52,984 for Ukraine.
- **The fix.** The 7-day and 30-day counts now include the newest shift, from the run of 31 December at 00:15 UTC. Counts stored with earlier runs stay as they were published.

## C-2026-053: Context, data

Published 2026-12-17; found 2026-12-30; fixed 2026-12-30. [Where](https://context.theintelligence.company/weekly).

- **What we published.** Context's weekly pages gave each zone's change in stories against the week before. On 30 December 2026 the page for Ukraine said "2% more than the week before".
- **What was wrong.** The pages compared the totals of two weeks that held different numbers of runs, because the two runs of 16 December are missing. The average run on Ukraine had about 5% fewer stories than in the week before, so the direction was wrong. The page for Cuba said 676% more, where the average run had 620% more.
- **The fix.** The change now compares stories per run, and each page gives the number of runs in both weeks. The method is now weekly-2.

## C-2026-052: Context, method

Published 2026-11-24; found 2026-12-28; fixed 2026-12-29. [Where](https://context.theintelligence.company/method).

- **What we published.** Context's explanation of its terms said that a score of 3.09, the level at which its rule acts, "for normally spread values happens about once in 1,000 runs by chance".
- **What was wrong.** That figure does not hold for these scores, because each one is compared with only 14 earlier values and news counts are uneven. From 27 November to 28 December 2026 the rule called a zone worsening on 130 of the 886 zone-runs it could test, or 14.7%, and 113 of those calls passed a test at 3.09.
- **The fix.** The method page now says that 3.09 is a threshold and does not state a probability, and it gives the measured rate of worsening calls. This fix changed no status or score.

## C-2026-051: Vis, data

Published 2026-11-24; found 2026-12-28; fixed 2026-12-31. [Where](https://github.com/metacog-osint/vis/pull/95).

- **What we published.** Vis's public file of station observations gave a largest wind of 148.2 km/h at Addis Ababa on 19 November 2026.
- **What was wrong.** The weather service that Vis reads had decoded 80 knots from a report with a malformed time group. The report itself says 5 knots. The decoded wind disagreed with the report's text in 15 of 13,952 stored reports, at Addis Ababa and Maracaibo.
- **The fix.** Vis now reads the wind from the text of the report and counts a garbled wind as missing. The stored lines stay as they were written, and the method page names them. No published score changed.

## C-2026-050: Vis, method

Published 2026-11-08; found 2026-12-28; fixed 2026-12-31. [Where](https://github.com/metacog-osint/vis/pull/95).

- **What we published.** Every forecast in Vis's feed said that nothing contradicted it, and carried the same two alternative explanations, both counted as rejected.
- **What was wrong.** These were fixed values. One alternative named a gap of more than 35 percentage points between the two weather models as its sign, and nothing measured that gap. In the forecast of 30 December 2026 the models were 41 points apart for the item on Puerto Princesa and 51 points apart for the one on Pyongyang, and both items gave moderate confidence.
- **The fix.** Vis now measures the gap. Above 35 points an item says that the models contradict each other, and its confidence is low. Each item's alternatives quote its own figures. No probability or colour changed.

## C-2026-049: Suite, method

Published 2026-12-09; found 2026-12-30; fixed 2026-12-30. [Where](https://theintelligence.company/methods/#launch).

- **What we published.** Launch's method card, in the doctrine kit from 9 December 2026 and on theintelligence.company from 16 December, said that the join of notices to launches "was right for 612 to 617 of 700 notices in its back-test".
- **What was wrong.** The back-test has one result: 617 right, 10 wrong and 73 joined to no launch. Launch's method page gives 612 and 617 as the counts before and after a change to the rule, and the card read them as a range.
- **The fix.** The card now says that the join was right for 617 of the 700 notices and wrong for 10, and that it joined 73 to no launch.

## C-2026-048: Relief, data

Published 2026-12-29; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/81).

- **What we published.** Relief marked Mauritania's retail food prices as severe, with a median rise of 900% in November 2026.
- **What was wrong.** In WFP's file 13 of 14 foods cost 9 to 12 times the month before, which is more likely a new unit or currency than a change in prices.
- **The fix.** Relief now holds such a jump back in any country and gives no change.

## C-2026-047: Cordon, data

Published 2026-12-28; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cordon/pull/91).

- **What we published.** On 28 December 2026 Cordon's list of notable NOTAMs described A0442/26, an ammunition burn by the Bangladesh Army, as a notice in China.
- **What was wrong.** The burn is at Gazipur in Bangladesh. The notice's Q line gives a radius of 999 NM, and Cordon had named the country under the first point of that circle.
- **The fix.** The country is now the one at the centre that the Q line gives, and the list says Bangladesh.

## C-2026-046: Cordon, data

Published 2026-12-15; found 2026-12-15; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cordon/pull/91).

- **What we published.** Cordon's list of notable NOTAMs marked three notices as enlarged on 15 December 2026, one of them B5387/26 in Mexico, and ten notices on 28 December.
- **What was wrong.** Seven of the ten areas had not grown: B5387/26, A2229/26, A5941/26, B0141/26, B0142/26, B0143/26 and R3783/26. Each of these gave the same area and height limits as the notice it replaced. Cordon had compared the radius in the Q line, which changed in six of them, and the NOTAM service's ceiling field, which went from 010 to 999 in R3783/26.
- **The fix.** The mark now needs a radius at least 2 NM larger and at least 1.5 times the area, or a ceiling at least 20 flight levels higher. Growth alone no longer puts a notice on the list when its cause is unknown, and all ten have left the list.

## C-2026-045: Relief, method

Published 2026-11-18; found 2026-12-07; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/77).

- **What we published.** Relief marked countries and disasters as having unusually many ReliefWeb reports, 32 of them by 24 December 2026, with chances such as under 0.1% for Turkey.
- **What was wrong.** The chances came from a Poisson model, which assumes that reports arrive independently. Weekly counts vary about 2.9 times as much as that model allows, so high counts looked rarer than they were.
- **The fix.** Relief now uses a model that allows for bursts of reports, with the same 1% threshold. On the counts in its history log, 26 of the 32 would not have been marked.

## C-2026-044: Relief, data

Published 2026-12-23; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/74).

- **What we published.** Relief gave the monthly change in retail food prices for Turkey and Egypt as a median across their markets.
- **What was wrong.** WFP's recent prices for both countries are national averages, which Relief's method says it leaves out.
- **The fix.** Relief now recognises these rows and leaves them out, so neither country has a food price item.

## C-2026-043: Relief, data

Published 2026-12-09; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/74).

- **What we published.** Relief's map said that Djibouti, Egypt, Ethiopia, Jordan, Kenya, Libya, Tanzania and Turkey had no current UN-coordinated plan.
- **What was wrong.** OCHA lists each of the eight in a regional plan for 2026. Those plans state what they require for the whole region only, and Relief had dropped them for that reason.
- **The fix.** The map now hatches the eight countries, and the Plans section names their regional plans.

## C-2026-042: Relief, data

Published 2026-12-23; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/76).

- **What we published.** Relief's page said that its list of ECDC outbreaks held every one updated in the last 12 months, and its history log recorded many of them as ended.
- **What was wrong.** ECDC's site sometimes returned a short list with active events only. The page then showed as few as 10 events where the full list had about 54, and the log recorded events as ended and later as new when nothing about the outbreaks had changed.
- **The fix.** Relief now keeps the last full list when it receives a short one, and the page says what the list covers. The log entries from 23 to 30 December 2026 stay as they were written.

## C-2026-041: Relief, data

Published 2026-12-15; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/relief/pull/76).

- **What we published.** Relief listed "WHO's Global Public Health Intelligence Activities – 2025" among WHO's outbreak notices, with "2025" as its place.
- **What was wrong.** It is WHO's yearly report on its own surveillance work and does not report an outbreak.
- **The fix.** Relief now leaves these yearly reports out of the outbreak list. Its archive keeps the record.

## C-2026-040: Noisefloor, data

Published 2026-10-22; found 2026-11-23; fixed 2026-12-30. [Where](https://noisefloor.theintelligence.company/data#recalculation).

- **What we published.** Noisefloor published its GPS interference files for 30 April 2026 with 23,324 aircraft and for 4 May 2026 with 41,078 aircraft.
- **What was wrong.** The source archive for each of these two days has one damaged stretch. The reader stopped there, so the published files left out the aircraft reports that came after it.
- **The fix.** The reader now continues past the damage, and both days were calculated again, with their spoofing files. They now hold 50,699 and 50,326 aircraft. Every other day since 1 October 2025 was calculated again at the same time, because the rule for old accuracy readings changed.

## C-2026-039: Undertow, method

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/85).

- **What we published.** Eleven items, such as UT-META-44d22ff0e6, carried DISARM technique T0085.001, Develop AI-Generated Text.
- **What was wrong.** The publishers' words name no text. They say, for example, "AI-generated content" or "AI to generate social media content", which leaves the medium open.
- **The fix.** The rule behind the technique now needs a noun that names text, such as an article, a post or a comment. The 11 items lose the technique, and nine of them have no technique left. Three other items show a shorter phrase.

## C-2026-038: Vigil, data

Published 2026-11-26; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/vigil/pull/134).

- **What we published.** The health block of Vigil's feed gave each of eight state breach registries the same time for its newest record.
- **What was wrong.** The time belonged to the one job that reads all eight. On 30 December 2026 it was given for Delaware, whose newest notice is dated 11 July 2025.
- **The fix.** The state entries no longer carry that time.

## C-2026-037: Vigil, wording

Published 2026-12-14; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/vigil/pull/134).

- **What we published.** Vigil's Trends page said that claims are counted by the UTC day they were first seen.
- **What was wrong.** They are counted by RansomLook's calendar day, which follows Paris time and starts one or two hours before the UTC day.
- **The fix.** The page now names RansomLook's day.

## C-2026-036: Vigil, wording

Published 2026-11-23; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/vigil/pull/134).

- **What we published.** Vigil's feed said that eight vulnerabilities rated as exploited were not in CISA's KEV catalogue, on dates from 23 November to 23 December 2026.
- **What was wrong.** CISA added each of the eight on the day Vigil said so. Vigil compares with its own copy of the catalogue, which can be 6 hours old, and the feed did not say that.
- **The fix.** The feeds and the vulnerability pages now say that a vulnerability is not in Vigil's copy of the catalogue.

## C-2026-035: Vigil, wording

Published 2026-11-19; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/vigil/pull/134).

- **What we published.** Vigil's rule for unusual claims said that it counts a group's claims over complete UTC days.
- **What was wrong.** It counts RansomLook's calendar days, which follow Paris time. Counted by UTC day, the five flags on 2027 dataleaks for the weeks to 11, 12, 14, 15 and 17 December 2026 would have missed the rule's minimum of three posting days.
- **The fix.** The rule, the feed and the method page now name RansomLook's calendar day. The way claims are counted did not change.

## C-2026-034: Undertow, wording

Published 2026-12-30; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/84).

- **What we published.** The sentence that opens the page said that Google listed 342 influence campaigns for the first three quarters of 2026, up from 127 for the same quarters of 2025.
- **What was wrong.** The numbers count the entries in Google's bulletins. Google lists its entries by month and returns to some campaigns, so the number of different campaigns is smaller. In those quarters, 66 of the 342 entries of 2026 and 37 of the 127 entries of 2025 repeat the description and the linked country, if any, of an entry from an earlier month of that year.
- **The fix.** The sentence now counts takedowns of influence campaigns, and the next one says that one campaign can have several. The numbers did not change.

## C-2026-033: Vigil, data

Published 2026-12-18; found 2026-12-28; fixed 2026-12-29. [Where](https://github.com/metacog-osint/vigil/pull/118).

- **What we published.** Vigil listed CVE-2026-80325 and CVE-2026-80326 as being in CISA's Known Exploited Vulnerabilities catalogue.
- **What was wrong.** CISA had removed both from the catalogue by its update of 18 December 2026. Vigil's step for removals was timing out, and the run was still recorded as a success.
- **The fix.** Both entries are cleared, the removal step now finishes, and a removal that fails is recorded as a failed run.

## C-2026-032: COP, wording

Published 2026-12-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cop/pull/208).

- **What we published.** COP said that none of its direction words had been scored yet.
- **What was wrong.** Verdict published its first scores of them on 14 December 2026, and had scored 16 by 25 December.
- **The fix.** COP now repeats Verdict's own counts, with their date.

## C-2026-031: COP, data

Published 2026-12-14; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cop/pull/209).

- **What we published.** The direction board said "None in the last 21 days" for US embassy alerts in Iran and the Red Sea, and later in Cuba and in Israel, Gaza and Lebanon.
- **What was wrong.** There were alerts. Separate alerts with the same headline apart from its date had been counted as one, on the date of the first. The board's weekly log shows the error from 14 December 2026, and it may have begun earlier.
- **The fix.** Alerts are now told apart by the date in their title.

## C-2026-030: COP, data

Published 2026-11-21; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cop/pull/209).

- **What we published.** The direction board said "None in the last 21 days" for GPS interference in places such as Sudan and the Sahel.
- **What was wrong.** Noisefloor had no aircraft data over those countries, so it could not have seen any interference there.
- **The fix.** The board now says "Not covered" or "Partly covered", and it leaves a layer with no coverage out of the place's word.

## C-2026-029: COP, wording

Published 2026-11-26; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/cop/pull/215).

- **What we published.** The weekly Hormuz table called a comparison figure of about 82 ship crossings a day the "year-ago median".
- **What was wrong.** For the weeks shown, the figure covers 22 January to 22 April 2025, which is more than a year earlier.
- **The fix.** The table now gives the dates of the period behind the figure, or says that they are not on file.

## C-2026-028: Suite, data

Published 2026-12-15; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/tic-doctrine/pull/76).

- **What we published.** The crisis replay note said that a country's share of world news rose before 3 of 4 alarms that led to no war, that news tone fell before 3 of 4 and that Wikipedia views rose before 1 of 4.
- **What was wrong.** The alarm over Ukraine in spring 2021 had been read on data for Russia. Two shares of controls in the results table had also been rounded twice.
- **The fix.** The alarm is now read on data for Ukraine, which gives 2 of 4 for all three. The two shares are 26% instead of 27% and 15% instead of 14%. The test of crises against controls gives the same result.

## C-2026-027: Undertow, site

Published 2026-11-18; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/82).

- **What we published.** The details of three entries on Doppelganger (UT-META-27d0708765, UT-OPENAI-2a1527a0e8 and UT-EEAS-2289cdf9ba) listed "watch:g7-rapid-response-mechanism-global-affairs-canada" among those who also name the operation.
- **What was wrong.** That is the key the feed uses, and the page should print the name of the reporter.
- **The fix.** The page now prints "G7 Rapid Response Mechanism (Global Affairs Canada)", and the name of every other reporter that is known only from the watch register.

## C-2026-026: Undertow, method

Published 2026-11-15; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/82).

- **What we published.** The method said that the table of DISARM rules was reviewed on 14 November 2026.
- **What was wrong.** The rule table gives 15 November 2026. The review was recorded at 02:50 UTC on that day, which was still 14 November in US Central time.
- **The fix.** The method now gives 15 November 2026 and names UTC. It also says that all 17 rules were accepted on 19 November 2026.

## C-2026-025: Undertow, wording

Published 2026-11-14; found 2026-12-30; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/82).

- **What we published.** The titles of 105 Google items, such as UT-GOOGLE-e64e36fdcb, said "no country named".
- **What was wrong.** Google links these campaigns to no country, but it names a country in another role for at least 86 of them, and the same items listed that country.
- **The fix.** The titles now say "no linked country named".

## C-2026-024: Undertow, method

Published 2026-11-19; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/82).

- **What we published.** The baseline of Google's record compared the bulletins of 2026 with the earlier ones as if they were one series. Two items of 26 November 2026 did the same. One of them (UT-ENFORCEMENT-9cc45d2c3c) said that the 158 takedowns of Q2 2026 were more than in any of the previous 8 periods.
- **What was wrong.** The periods up to Q4 2025 come from another bulletin, the TAG Bulletin. The newer bulletin names the country a campaign is linked to less often: that country is missing from 105 of its 342 entries, against 4 of the 179 entries of 2025. Counting only the entries that name it, Q2 2026 is inside Google's record (80 against 28 to 82).
- **The fix.** The page, the method and both items now name the two bulletins and count the entries that name the linked country. The rule and its marks did not change.

## C-2026-023: Undertow, data

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/81).

- **What we published.** Eight Meta networks showed fewer target countries than Meta states. Five of them showed only a region, and the network from Israel (UT-META-ddef46e602) left out the United States.
- **What was wrong.** Undertow took the targets from the table in Meta's README. The text of the eight files names 26 more target countries.
- **The fix.** The 26 countries are added and marked on the map. Each rests on a sentence of Meta's file, which the register of targets quotes.

## C-2026-022: Undertow, data

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/81).

- **What we published.** Three Meta items showed no accounts, Pages or followers and did not say that the figures were left out: UT-META-280d1c57e3 on Pakistan, UT-META-27d0708765 on Doppelganger and UT-META-d499c2a47b on Sub-Saharan Africa.
- **What was wrong.** Meta gives the figures after the first paragraph, which was the only one that Undertow read. In the last two reports it gives them for separate campaigns.
- **The fix.** The Pakistan item shows the 23 Facebook accounts, 8 Pages and 14 Instagram accounts that Meta removed. The other two list the figures of each campaign and say that they are not added up.

## C-2026-021: Undertow, data

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/81).

- **What we published.** 12 of the 18 Meta networks with a number of followers showed only the first number that Meta gives. The network from Israel (UT-META-ddef46e602) showed 32,500 followers.
- **What was wrong.** Meta gives one number for each audience: the Pages, the Groups and the Instagram accounts. The Instagram accounts of that network had about 248,000 followers.
- **The fix.** Each item shows every number with its audience. The numbers are not added up, because the same people can be in more than one audience.

## C-2026-020: Undertow, data

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/81).

- **What we published.** Three items on Meta networks recorded no operator: UT-META-280d1c57e3 from Pakistan, UT-META-1da3c42858 from Russia and UT-META-8a141ee28c from Iran.
- **What was wrong.** Meta attributes the three networks to Inter-Services Public Relations, Ruposters and the International Union of Virtual Media. Undertow recorded an organisation only where its own list had one for a named operation.
- **The fix.** Each item names the operator and gives Meta's words. The stated level of origin of the Pakistani and Iranian networks reads high, where it had read moderate. The Doppelganger item names one more operator, and two other items show an organisation that Meta only links to the network.

## C-2026-019: Undertow, wording

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** The 23 OpenAI items that are dated only to the month gave the first of that month as a full date in their source titles, and the list of named operations did the same.
- **What was wrong.** OpenAI's feed dates its case studies at midnight on the first of a month, which gives the month and no day.
- **The fix.** The titles and the page give the month alone, and the source entry in the feed gives no day.

## C-2026-018: Undertow, data

Published 2026-11-19; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** The baseline counted 36 entries in Google's bulletin for the fourth quarter of 2024, and Google's averages over the previous eight periods used that count.
- **What was wrong.** The bulletin has 38 entries. Two say "originating from" a country (Bangladesh and Ukraine), and the reader knew only "linked to".
- **The fix.** Both entries are counted. The averages rise by 0.2 to 0.5, and no period changes its mark.

## C-2026-017: Undertow, data

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** The calendar of expected disclosures said that Google's past bulletins appeared 0 to 31 days after the quarter ended.
- **What was wrong.** By their publication dates, the seven bulletins since the start of 2025 appeared 21 to 45 days after the quarter ended.
- **The fix.** The range is computed from the publication dates that Undertow holds. The expected date of the next bulletin stays 31 January 2027, and the event gives the range from 21 January to 14 February.

## C-2026-016: Undertow, data

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** OpenAI's report of 30 May 2024 was counted as one network (UT-OPENAI-91e61ea05c).
- **What was wrong.** The report covers several operations, and the four case studies taken from it are listed as items of their own.
- **The fix.** The report is kept as a round-up, like OpenAI's later reports, and the item has left the feed. OpenAI has 26 operations, where the register had counted 27.

## C-2026-015: Undertow, data

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** The 249 items from Google's bulletins of the first and second quarter of 2026 gave 31 March and 30 June 2026 as the day Google disclosed them.
- **What was wrong.** Those are the "last updated" dates that the bulletins print. The pages' own metadata says that Google published them on 8 May and 31 July 2026. The table of techniques by half-year counted 249 Google items in the first half of 2026, where the publication dates give 91.
- **The fix.** Each item carries the publication date, and the printed date stays beside it. The table counts 91 Google items in the first half of 2026 and 251 in the second.

## C-2026-014: Undertow, data

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** Undertow listed eight networks from TikTok's September 2025 report, and 33 TikTok networks in all.
- **What was wrong.** The report's elections chapter describes eight more: three operated from Germany, two from Poland, two from Romania and one that targeted a Portuguese audience. The reader knew only one of the ways in which TikTok words such an entry.
- **The fix.** All 16 networks of the report are listed. The register has 41 TikTok networks.

## C-2026-013: Undertow, data

Published 2026-11-29; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** The items on Struktura and ANO Dialog said that the EU designated them on 13 September 2024.
- **What was wrong.** That is the date of the last act that amended their entries. The EU listed both on 28 July 2023.
- **The fix.** Both items carry 28 July 2023 and link the act of that day. The three organisations listed on 16 December 2024 now say that 16 individuals were designated the same day, where they had said 15.

## C-2026-012: Undertow, wording

Published 2026-11-29; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/80).

- **What we published.** Three OFAC items said that an organisation was designated under E.O. 13848 before that order existed: the Islamic Revolutionary Guard Corps and its Qods Force on 25 October 2007, and the Internet Research Agency on 15 March 2018. Another 25 items gave a programme and a day that OFAC's list does not connect.
- **What was wrong.** OFAC's list gives the day an entry was first listed and the programmes it is under now, and Undertow read that day as the day of the election programme. E.O. 13848 is dated 12 September 2018.
- **The fix.** An item now says "designated under" a programme only where the day can belong to that programme alone. The other 28 of the 44 OFAC items say when the organisation was first listed, which programmes the list has it under now, and that the list does not date each programme.

## C-2026-011: Undertow, data

Published 2026-11-14; found 2026-12-29; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/79).

- **What we published.** The item UT-GOOGLE-43d7dd0d0c said "linked to Czech Republic" in its title and "No origin stated" in its text.
- **What was wrong.** Google's bulletin links the campaign to the Czech Republic, and Undertow's list of place names knew only Czechia.
- **The fix.** The item now records Czechia as the country that Google names.

## C-2026-010: Undertow, wording

Published 2026-11-14; found 2026-12-28; fixed 2026-12-30. [Where](https://github.com/metacog-osint/undertow/pull/79).

- **What we published.** The text of all 342 Google items said that an origin "is where the operators were", and 236 of them gave Google's stated level as moderate.
- **What was wrong.** Google's bulletins say only that a campaign is "linked to" a country. They do not say where the operators worked, and they state no level of confidence.
- **The fix.** An origin is now described as the country that a publisher ties an operation to. Google's items say that Google links the campaign to that country and states no level, and the STIX file records the link as related-to, where it had said originates-from.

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

