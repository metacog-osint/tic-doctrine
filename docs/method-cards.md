# Method cards: one per program

<!-- Built by tools/build_cards.py from cards/*.json and vocab/programs.json. Edit those, not this page. -->

A method card says, for one program: what it measures, which judgments it makes, the baseline it compares
against, how it is known to fail, what it shows when a source fails, and the licence its content carries. Each
card restates the program's own method page, read on the date the card gives; the method page is the authority
and the card is the short form. Licence and refresh hours come from the suite registry (`vocab/programs.json`).

A card lists failure modes the program has written down. It is not a list of every way a measure can mislead.

| Program | Family | Judgments | Refreshed within |
|---|---|---|---|
| [Watchfloor](#watchfloor) | Conflict | None. | 36 h |
| [Context](#context) | Information | None. | 18 h |
| [Vigil](#vigil) | Networks | None. | 12 h |
| [Noisefloor](#noisefloor) | Spectrum and space | None. | 36 h |
| [Elements](#elements) | Natural hazards | None. | 12 h |
| [Cordon](#cordon) | Notices and advisories | None with a probability. | 6 h |
| [Vis](#vis) | Weather | Forecasts. | 20 h |
| [Blackout](#blackout) | Networks | One kind. | 12 h |
| [Headwind](#headwind) | Economy | None. | 24 h |
| [Orbit](#orbit) | Spectrum and space | None with a probability. | 24 h |
| [Launch](#launch) | Spectrum and space | Observations, and Launch's own scored calls on them. | 24 h |
| [Undertow](#undertow) | Information | None, and no probability. | 24 h |
| [Wake](#wake) | Maritime | None. | 240 h |
| [Verdict](#verdict) | Scoring | The forecasts are the judgments. | 48 h |
| [COP](#cop) | Combined picture | None of its own. | 4 h |
| [Relief](#relief) | Society | None. | 12 h |

## Watchfloor

**Measures.** News attention to each conflict zone and topic. GDELT articles are grouped into stories so reprints count once, and kept only when the headline names the zone. Beside attention: articles carrying a violent event (CAMEO 18 to 20) placed in the zone's countries, every country's article and violent-event counts, and coverage split by source group.

**Judgments.** None. Every item is an observation, tier routine or anomaly. Warnings wait for the zone charters; until then an anomaly sets no watch condition.

**Baseline.** Each measure against the entity's own previous 28 complete days (a z on a log scale, adjusted for weekday) and against its 90-day median. Both are rolling. The 90-day ratio is published beside every z, because a long war can sit inside the 28-day window.

**Known failure modes.**

- Attention can rise because the news cycle turned to a zone, not because something changed there (assumption WF-AS-1, strained).
- The headline filter scored 82% precision and 78% retention on the labelled set, which likely flatters it (WF-AS-2).
- GDELT's geocoder can misplace single events, so Watchfloor reads country counts, not single events (WF-AS-3, strained).
- A steady signal can come to look normal inside a rolling window (WF-AS-4, strained).
- Some outlets' feeds refuse cloud addresses, and GDELT does not recover all of them (WF-AS-5, broken).

**When a source fails.** A partial day gets no attention z and no alarm. A missing day turns its layer grey and reads no data, never quiet.

**Refreshed.** Expected within 36 hours; COP marks the feed stale after 72.

**Licence and terms.** Watchfloor terms of use

**Where.** Site <https://watchfloor.theintelligence.company>; method page <https://github.com/metacog-osint/more-context/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Context

**Measures.** Twice a day, 48 hours of GDELT's Global Knowledge Graph assigned to 16 conflict zones and 5 watch topics. For each: story volume and tone over 12, 24 and 48 hours, articles that mention deaths, and how coverage splits by outlet group, original language and the site's country.

**Judgments.** None. Every item is an observation. Framing describes coverage and changes no status and no tier.

**Baseline.** Each 12-hour shift against the same shift on the zone's past 14 days, by median and median absolute deviation; a trigger fires at 3.09 robust standard deviations. Stories that mention people killed count only when both their number and their share are high, one of them at 3.09 or more and the other at 2 or more. Tone is also compared over 7 days against 30. Both comparisons are rolling. A shift with fewer than 20 stories is not judged, and the test waits for 10 earlier runs of the same shift.

**Known failure modes.**

- About half of the stories its rules assign to a zone are about that zone. The share was 50.3% of 209 labelled stories from 26 Oct 2026, under the rules of 29 Dec 2026 (90% range 35% to 66%; assumption CX-AS-2).
- Tone measures the language of coverage, not events (CX-AS-1, strained).
- Whether articles that mention deaths track lethal violence in a zone is untested (CX-AS-3).
- The rule called a zone worsening on 14.7% of the runs it could test from 27 Nov to 28 Dec 2026. Nobody has checked each call against events, so the share of false alarms is unknown.

**When a source fails.** Ukraine is the health check: if it reads dormant, the run failed. A zone the run did not see reads no data, never quiet.

**Refreshed.** Expected within 18 hours; COP marks the feed stale after 48.

**Licence and terms.** Context terms

**Where.** Site <https://context.theintelligence.company>; method page <https://context.theintelligence.company/method>. Card read on 2026-12-30.

## Vigil

**Measures.** Victims that extortion groups claim on their leak sites, each published as a criminal's claim and never as fact. Beside them: each group's claim trend, and CISA's Known Exploited Vulnerabilities with FIRST's EPSS scores.

**Judgments.** None. Every item is an observation. A group whose claims are unusual for it, or a known-exploited vulnerability that meets the EPSS alert rule, is an anomaly.

**Baseline.** A group's claims in the last 7 complete UTC days against its own 8 weeks before: at least 5 victims on at least 3 different days, and a count that a negative binomial fitted to the group's weekly counts puts below 1 in 100. The EPSS alert is a fixed rule: in the KEV catalog with known ransomware use, a score of at least 0.5, dated within 3 days.

**Known failure modes.**

- A leak-site post is a claim; it does not show that the group attacked that victim (assumption VG-AS-1, strained).
- One brand name is not always one operation (VG-AS-2, strained).
- How soon a claim follows an attack is untested, so a week's claims can describe earlier intrusions (VG-AS-3).
- A group with no claims in the 8 weeks has no baseline, and the feed says so.
- Victim countries arrive later than claims, so a new claim is often listed without a map point.
- A source whose terms forbid re-serving its data is left out of the feed, so the feed is not every claim Vigil has read.

**When a source fails.** A feed that misses its expected interval is flagged. A missing day reads no data, never quiet.

**Refreshed.** Expected within 12 hours; COP marks the feed stale after 48.

**Licence and terms.** Vigil terms of use

**Where.** Site <https://vigil.theintelligence.company>; method page <https://github.com/metacog-osint/vigil/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Noisefloor

**Measures.** The share of aircraft in each H3 cell whose ADS-B reports show position error worse than 93 m (severe GPS error), from the adsb.lol daily archive. Beside it: aircraft heard by multilateration but sending no position, ADS-B spoofing episodes, the CYGNSS reflectometry noise floor, Sentinel-1 interference flags and declared notices. Also military aircraft seen on ADS-B, by role, against their own usual level.

**Judgments.** None. Every item is an observation, tier routine or anomaly. A region that newly reaches jamming scale is an anomaly.

**Baseline.** Each region and named area against its own previous 30 days (rolling), with the validated reference days as the fixed reference. Long-running regions are counted and shown separately, so a steady signal is not absorbed into the baseline.

**Known failure modes.**

- Jammed aircraft can stop reporting position, so a fall in the severe share is read with position loss beside it and does not alone mean interference eased (assumption NF-AS-3, strained).
- Feeder coverage over an area may change from week to week; that it does not is untested (NF-AS-2).
- The adsb.lol archive has known gaps: none for 31 Dec 2025 or 6 May 2026, and about 6 hours for 7 May 2026.
- Aircraft counts are a lower bound: an aircraft that does not broadcast, or flies outside feeder coverage, is not seen.

**When a source fails.** A missing day or source turns its layer grey and reads no data, never quiet.

**Refreshed.** Expected within 36 hours; COP marks the feed stale after 72.

**Licence and terms.** ODbL 1.0 for derived data; text CC BY 4.0

**Where.** Site <https://noisefloor.theintelligence.company>; method page <https://github.com/metacog-osint/noise-floor/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Elements

**Measures.** Natural-hazard alerts, hourly, from the authorities that issue them: USGS earthquakes with their PAGER impact alert, GDACS multi-hazard alerts, NOAA National Hurricane Center storms, Copernicus EMS rapid-mapping activations, NASA FIRMS fire and heat detections, weather warnings for the US and Europe, and the US Nuclear Regulatory Commission's event notifications and daily reactor status.

**Judgments.** None. Every item is an observation of what an authority said, carrying that authority's own alert ladder.

**Baseline.** For most lanes, the issuing authority's own ladder (fixed): an alert above the bottom rung is an anomaly. Fire and heat detections are judged against two baselines for the country, a seasonal one and a rolling median, and are an anomaly only when high against both.

**Known failure modes.**

- PAGER and GDACS alerts are model estimates published within minutes and then revised; whether they are a fair first estimate of impact is untested (assumption EL-AS-1).
- A revision replaces the earlier value, so an alert level can be an artefact of the first estimate.
- Not covered: weather warnings outside the US and Europe, volcanoes outside the US beyond GDACS's alerts, and radiation dose-rate monitoring.
- US drought has no baseline yet: week-on-week change is reported, not judged.

**When a source fails.** A missing source turns its layer grey and reads no data, never quiet.

**Refreshed.** Expected within 12 hours; COP marks the feed stale after 48.

**Licence and terms.** Elements code GNU AGPL-3.0; content per source

**Where.** Site <https://elements.theintelligence.company/>; method page <https://github.com/metacog-osint/elements/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Cordon

**Measures.** Official warnings that tell people to stay away: travel advisories and embassy departure status from the US and other governments, CDC travel health notices, EASA conflict-zone bulletins, FAA flight prohibitions for foreign airspace, NGA navigational warnings for ships, and the FAA's ground stops, delay programs, airport closures and temporary flight restrictions. It also lists international NOTAMs, Defense Department releases that name an event with a public footprint, EPA response sites, Coast Guard temporary zones and official space weather notices.

**Judgments.** None with a probability. Every item is an observation of what an authority said. By published rules, Cordon rates how far a US flight restriction affects air traffic, ranks international NOTAMs by the cause it reads in their text, and marks counts that are unusual against its own record.

**Baseline.** The previous value: a level change or a departure order in the last 30 days is an anomaly against it. A navigational warning of a security incident, mines, piracy, GNSS interference, a launch or an exercise is an anomaly for 72 hours against the warnings in force before it. FAA ground stops are judged against Cordon's own 30 days of counts: one more than the 99th percentile, never under 3.

**Known failure modes.**

- Cordon's phrase set may miss a departure order or suspension written in an advisory's text (assumption CD-AS-2, strained).
- US embassy alert feeds were down on 31 Oct 2026 and the assumption that they are reachable is recorded as broken (CD-AS-4), so that layer may be empty.
- A single ground stop on a normal day, every ground delay program and every closure is routine, so short local disruption does not show as unusual.

**When a source fails.** A source that fails keeps its last good data, marked with its age. Each list goes stale on its own clock (FAA programs after 3 hours, flight restrictions after 6, most advisory lists after 48) and a stale list is withheld.

**Refreshed.** Expected within 6 hours; COP marks the feed stale after 24.

**Licence and terms.** Cordon code GNU AGPL-3.0; content per source; Japan Ministry of Foreign Affairs overseas safety open data: Government Standard Terms 2.0, compatible with CC BY 4.0 (free to reuse including commercially, with the source line “出典：外務省 海外安全情報オープンデータ” and the page URL, and a note that the content was edited or processed; never presented as made by the State; terms page ezairyu.mofa.go.jp/html/opendata/support/terms.html, read 25 Nov 2026); Netherlands travel advice: CC0 1.0 as listed on data.overheid.nl (dataset Reisadviezen op nederlandwereldwijd.nl, read 25 Nov 2026), credited to the Ministerie van Buitenlandse Zaken

**Where.** Site <https://cordon.theintelligence.company/>; method page <https://github.com/metacog-osint/cordon/blob/main/doctrine/method.md>. Card read on 2026-12-30.

## Vis

**Measures.** For each of Watchfloor's 16 conflict zones over the next 7 days: how likely weather is to degrade air, ISR, maritime or ground operations, and which hazard drives it. The probability is the share of members of two global ensembles (NOAA GEFS, 31 members; ECMWF IFS, 51) that reach an Amber or Red threshold, each model weighted equally. Also when it is dark, and how much of the night has the moon down or under a quarter lit.

**Judgments.** Forecasts. Each carries the probability as a number, its ICD 203 likelihood term, a separate confidence, alternatives and a resolution rule. The stoplight follows the UK Met Office likelihood-by-impact matrix. Thresholds are indicative: these are not official forecasts and not fit for flight planning.

**Baseline.** None: a forecast is not an anomaly against a baseline. Forecasts of wind, visibility, heat, cold, low ceilings and thunderstorms are checked against the station's METAR reports once the UTC day has ended plus 6 hours. Heavy rain and snow, low cloud cover and icing are not scored.

**Known failure modes.**

- Raw ensemble member shares are used as probabilities before any calibration; whether they fit the ICD 203 bands is untested (assumption VS-ASM-2).
- 11 of the 31 stations returned no METAR reports on 24 Nov 2026; their forecasts count as unresolved and are never filled.
- One named airfield or port stands for each zone's weather: a point, not the whole zone (VS-ASM-1).
- Both ensembles are 3-hourly, and a transient hazard must hold on two consecutive steps, so a shorter hazard is not counted.

**When a source fails.** A model whose newest run is more than 24 hours old is left out and named in the feed and on the page, so a forecast can rest on one model and says so.

**Refreshed.** Expected within 20 hours; COP marks the feed stale after 48.

**Licence and terms.** Vis code GNU AGPL-3.0; Open-Meteo ensemble data CC BY 4.0 (free for non-commercial use), carrying NOAA NCEP GEFS (US public domain) and ECMWF open data (CC BY 4.0); NOAA Aviation Weather Center METARs (US Government work)

**Where.** Site <https://vis.theintelligence.company>; method page <https://github.com/metacog-osint/vis/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Blackout

**Measures.** Internet connectivity by country and by provider network (IODA, Georgia Tech): BGP visibility, /24 blocks answering active probes and darknet traffic. OONI's confirmed and anomalous censorship measurements; drops that coincide along submarine cable corridors; Cloudflare Radar's outages, BGP hijacks and route leaks; the incidents providers list on their own status pages; satellite networks' traffic; US power and ground stops; and public, news and NetBlocks reports of outages.

**Judgments.** One kind. A cable-corridor outage, when drops coincide along a submarine cable corridor, is an assessment with a probability, its likelihood term and a separate confidence. Everything else is an observation with no probability; a country outage says whether censorship measurements rose in its own hours.

**Baseline.** A country drop is the median during the incident against the median of the same hours of the 7 days before (rolling), and needs 25% or more in BGP, or in active probing while BGP did not hold within 5%, for at least 30 minutes. An outage that has met that rule keeps its status and its largest reading until it ends, with the present reading beside it. A provider-network drop needs at least 5% under the 7-day median for at least 30 minutes.

**Known failure modes.**

- A drop alone does not say why: an ordered shutdown, a cable or power fault and a collector artefact can look the same.
- One signal down while BGP holds reads as a measurement artefact on its own, but a power failure looks the same. The item takes no side when Cloudflare Radar or NetBlocks reports the country within 24 hours.
- IODA sometimes lists events on one signal in 20 or more countries within one half hour, which is a fault in its collection. Blackout lists such a burst once and measures only an event that outlasts it.
- Throttling, a platform block or a mobile-only cut can leave all three IODA signals unchanged, and a cut confined to a city or district may not move its country's signal.
- OONI probe counts in a country can be too few to tell nationwide blocking from local network errors (assumption BO-ASM-3, strained).
- An empty provider status feed is not proof the provider is up: providers post late or not at all (BO-ASM-4, strained).
- Outage onsets at several providers within 2 hours do not alone show a shared cause or a cascade.

**When a source fails.** A source that fails on a run publishes no items: nothing is kept from the last run or filled in. The failure is listed in the snapshot's collection problems, the page names the source beside the time stamp (or in a red "Incomplete collection" notice for IODA, OONI or Cloudflare Radar) and the feed's health marks the source failing, so an item that disappears then has not been shown to have ended. A country signal that was not read is unknown, not zero, and an outage whose OONI hours were not read says so.

**Refreshed.** Expected within 12 hours; COP marks the feed stale after 48.

**Licence and terms.** Blackout code GNU AGPL-3.0; OONI data CC BY-NC-SA 4.0; IODA (Georgia Tech) states no data licence, so it is credited, not relicensed; providers' status feeds quoted and linked; Cloudflare Radar data CC BY-NC 4.0; IAEA Ukraine updates: IAEA content: reuse allowed with acknowledgement of the IAEA as the source and no IAEA endorsement stated or implied (iaea.org/about/terms-of-use, read 13 Nov 2026); Access Now STOP: No licence stated by Access Now for the STOP dataset; credited as the source, counts only (its Creative Commons Attribution notice covers original media material on its website, not data; accessnow.org/trademarks-copyright-and-media-usage, read 13 Nov 2026); Citizen Lab test lists: CC BY-NC-SA 4.0 (“All data is provided under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International”, the repository's README, read 13 Nov 2026); cited as Citizen Lab and Others, URL Testing Lists Intended for Discovering Website Censorship; ODIN: No licence stated by ODIN (Oak Ridge National Laboratory for the US Department of Energy) for its public outage data; credited to ODIN and the reporting utilities (API docs at odin.ornl.gov/v3/api-docs, site and Feb 2026 webinar, read 13 Nov 2026); Census Gazetteer county points: US Government work, public domain; NASA Black Marble: NASA Earth science data: “there are no restrictions on the use of these data”, citation requested (earthdata.nasa.gov/learn/find-data/near-real-time/citation); near-real-time data provided as is under the LANCE disclaimer (earthdata.nasa.gov/data/projects/lance/disclaimer); both read 13 Nov 2026; EIA-930: U.S. government publications are in the public domain and are not subject to copyright protection (eia.gov/about/copyrights_reuse.php, read 13 Nov 2026); acknowledged as Source: U.S. Energy Information Administration, with the date read; EAGLE-I outage history (base rates): CC BY 4.0 (creativecommons.org/licenses/by/4.0), as the figshare record states (doi:10.6084/m9.figshare.24237376, read 13 Nov 2026); Brelsford et al., Oak Ridge National Laboratory EAGLE-I; reduced by Blackout to state totals and episodes; FAA ATCSCC ground stops: US Government work (Federal Aviation Administration), public domain; credited to the FAA's Air Traffic Control System Command Center; GitHub status: No licence stated; Blackout republishes only the incident title, status, times and a link; Bluesky post counts: No data licence stated; Blackout keeps and republishes only post counts and a link to Bluesky's own search, never a post, its text or its author (Bluesky's developer guidelines ask apps to honour deletions); GDELT GKG headlines: GDELT Project datasets: unlimited and unrestricted use and redistribution, citing the GDELT Project with a link to https://www.gdeltproject.org/; Blackout republishes counts, outlet domains and article links, never headline text; NetBlocks reports: NetBlocks' posts: copyright NetBlocks, all rights reserved, no reuse licence published (netblocks.org, read 20 Nov 2026); Blackout keeps the time, link and fields it parses, quotes a short excerpt credited to NetBlocks with the link, and never republishes a post's full text; ITU internet use (World Bank WDI): World Bank WDI, CC BY 4.0 (IT.NET.USER.ZS and SP.POP.TOTL); ITU's terms allow non-commercial use with the source acknowledged (api.worldbank.org series metadata and itu.int/en/about/Pages/terms-of-use.aspx, read 14 Nov 2026); Viasat MSS status: No licence stated; Blackout republishes only the incident title, status, times and a link

**Where.** Site <https://blackout.theintelligence.company>; method page <https://github.com/metacog-osint/blackout/blob/main/doctrine/method.md>. Card read on 2026-12-30.

## Headwind

**Measures.** Economic stress: currencies, energy and food prices that move outside their own normal range; changes to official sanctions and US screening lists; new export-control and sanctions rules; US tariff actions; US import reliance for mineral commodities; and the dates on which economic decisions and figures are published. Kept apart from these, legal events: decisions of highest national courts as each court publishes them.

**Judgments.** None. Every item is an observation, tier routine or anomaly.

**Baseline.** Each series' latest change against the same series' earlier changes, by median and median absolute deviation: an anomaly at a z of 3.5 or more either way with a move of at least the lane's floor (1% currencies, 5% energy, 2% FAO indices, 10% local food). Food lanes are also an anomaly above the 95th percentile of the baseline, or after six monthly rises in a row.

**Known failure modes.**

- The baseline is rolling only: a long slide becomes the new normal, and a fixed baseline beside it is not built.
- Official exchange rates understate stress where a parallel market exists; the ECB quotes about 30 currencies and none for the rouble (assumption HW-ASM-2).
- Whether the markets and commodities WFP reports for a country are steady enough from month to month to compare is untested (HW-ASM-3).
- The International Criminal Court is not carried, because its terms bar redistributing or compiling its material without written permission.

**When a source fails.** The feed carries a health entry per source. A source not read this run is marked failing and the page shows the last good copy; a reading under half the usual size fails the lane and keeps the last good copy.

**Refreshed.** Expected within 24 hours; COP marks the feed stale after 72.

**Licence and terms.** Headwind code GNU AGPL-3.0; ECB reference rates free to reuse with credit; EIA data US public domain; FAO CC BY 4.0; WFP food prices CC BY-IGO; OFAC list, Consolidated Screening List and Federal Register US public domain; UN Security Council list, no licence stated; EU financial sanctions list, European Commission reuse notice; UK Sanctions List, Open Government Licence v3.0; USGS data CC0 1.0

**Where.** Site <https://headwind.theintelligence.company>; method page <https://github.com/metacog-osint/headwind/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Orbit

**Measures.** What changed in Earth orbit: orbital launches as GCAT lists them, and the objects it catalogs from them; reentries and predicted reentries; satellite catalog changes, as the difference between two of Orbit's own readings of GCAT; orbit changes in watched objects; and objects near geostationary orbit, their moves and their close approaches. It also lists navigation satellites' health flags (IGS), manoeuvres that CODE and NOAA list, and Secure World Foundation's records of anti-satellite tests and rendezvous operations. Scheduled launches and launch hazard warnings moved to Launch on 25 Nov 2026.

**Judgments.** None with a probability. Every item is an observation. Orbit gives what was measured or reported, flags behaviour by published rules, and does not say why a satellite moved. It makes no warnings.

**Baseline.** Counts from GCAT's own history: the last 30 days against each of the 24 thirty-day windows before them, about two years. Above or below means outside every prior window, not a threshold of Orbit's choosing.

**Known failure modes.**

- Public element sets may not update often enough on a watched object to tell a thruster burn from drift (assumption OR-ASM-1, untested).
- The newest window fills in late for payloads and reentries, because GCAT adds them as it learns of them, so a low count there can be lag (OR-ASM-3, untested).
- A new catalog entry from an old launch can be a release from a host, a breakup or an object only now identified; Orbit does not say which.

**When a source fails.** A catalog reading with under 90% of the previous reading's objects fails the lane and is not read as a change. The feed carries health per source.

**Refreshed.** Expected within 24 hours; COP marks the feed stale after 72.

**Licence and terms.** GCAT data CC BY 4.0 (J. McDowell, planet4589.org/space/gcat); Space-Track element sets and TIP messages redistributed under USSPACECOM's blanket approval for basic SSA data, with citation; CelesTrak element sets from the 18th Space Defense Squadron's GP data; Secure World Foundation data CC BY-NC 4.0

**Where.** Site <https://orbit.theintelligence.company>; method page <https://github.com/metacog-osint/orbit/blob/main/doctrine/method.md>. Card read on 2026-12-30.

## Launch

**Measures.** The airspace and sea areas that states close for launches, stage drops and reentries, read from NOTAMs, navigational warnings and FAA space-operations flight restrictions; their history; scheduled launches, from Launch Library 2 and RocketLaunch.Live, and which of them coincide with a closure in time, or in time and place; the launches flown in the last 7 days, at the pad; and anti-satellite tests.

**Judgments.** Observations, and Launch's own scored calls on them. A call is a forecast and is never an alert. A match is a coincidence of time, place or words, and none says an area is for a launch. Patterns are counted, not predicted.

**Baseline.** For FAA space-operations flight restrictions, the ones the FAA listed 72 hours earlier: a restriction issued within 72 hours is an anomaly. For closures, each pad's own charted history: closure azimuths in 5-degree bands, drop zones used by three or more events, window lengths and notices per year.

**Known failure modes.**

- A notice announces intent, not a launch: some are cancelled or never used, and some may be issued as decoys (assumption LA-ASM-3).
- A drop zone's bearing from the pad only approximates the launch azimuth, so the implied inclination is good to a few degrees and fails for a dog-leg (LA-ASM-1, untested).
- Whether the charted history groups each closure with the launch it was issued for is untested (LA-ASM-2). In its back-test of 700 notices, the notice-to-launch join was right for 617 and wrong for 10, and it joined 73 to no launch.
- Coordinates the parser cannot read are listed as unread and never guessed, so an area can be missing from the map.

**When a source fails.** The method page read for this card does not say what the feed shows when a source fails; unreadable notices are listed, not dropped.

**Refreshed.** Expected within 24 hours; COP marks the feed stale after 72.

**Licence and terms.** FAA TFRs and NGA warnings: US Government works (archived copies through the Internet Archive). GCAT CC BY 4.0. NotamForChina Apache-2.0. Joey0609/notams MIT. Launch Library 2 data from The Space Devs (free access, no licence stated). RocketLaunch.Live free tier: no licence stated, credit "Data by RocketLaunch.Live". Spaceflight News headlines as links only. Orbit's items keep their sources' terms.

**Where.** Site <https://launch.theintelligence.company>; method page <https://github.com/metacog-osint/launch/blob/main/doctrine/method.md>. Card read on 2026-12-30.

## Undertow

**Measures.** Influence operations that platforms and governments have publicly disrupted or named (Meta, Google, OpenAI, Anthropic, TikTok, the EEAS): who published the takedown, when, which country the publisher ties the operation to, whom it targeted, at what scale, and which DISARM techniques the publisher's own description shows. Also organisations that the US and EU sanctions lists name for election interference or information manipulation, and reports on tracked operations by DFRLab, CheckFirst and CORRECTIV. Operation level only: no account handles, URLs, domains or names of individuals.

**Judgments.** None, and no probability. The publisher's judgment of which country the operation is tied to is kept in its own words with its stated level. Origin is never read as sponsorship.

**Baseline.** Each platform's takedown count per period against its own trailing 8 periods. A count outside them is unusual enforcement against the publisher's own record, never a reading of activity. There is no other anomaly rule.

**Known failure modes.**

- It does not judge whether an operation worked, how far it reached or who sponsored it.
- A platform's report of its own takedown is taken as accurate about the takedown, which cannot be tested from outside (assumption UT-ASM-1).
- Origin can be faked, so a stated origin is the publisher's judgment of which country the operation is tied to, and confidence in it is capped (UT-ASM-2). Google says only that a campaign is "linked to" a country, which is not where its operators worked.
- OpenAI's report pages and tiktok.com are not read, so OpenAI's Breakout Scale and TikTok's monthly list are missing; TikTok's Code of Conduct reports run 3 to 8 months behind.
- The filter that withholds the names of individuals publishers quote can miss one (UT-ASM-4, strained).

**When a source fails.** The method page read for this card does not say what the feed shows when a source fails; each publisher's page layout is parsed, so a layout change can stop a lane (UT-ASM-3).

**Refreshed.** Expected within 24 hours; COP marks the feed stale after 72.

**Licence and terms.** Meta threat-research repository MIT (network summaries quoted with Meta's notice); Google facts and counts only, no bulletin text republished; OpenAI news RSS feed only, post titles and one-line summaries quoted with credit, report pages never read; TikTok via the EU Code of Conduct Transparency Centre (no terms stated), counts and TikTok's own network descriptions quoted with credit, tiktok.com never read; EEAS reuse authorised with acknowledgement, short quotes with pages; DISARM framework CC BY-SA 4.0

**Where.** Site <https://undertow.theintelligence.company>; method page <https://github.com/metacog-osint/undertow/blob/main/doctrine/method.md>. Card read on 2026-12-30.

## Wake

**Measures.** Daily counts of vessels crossing 28 maritime chokepoints and calling at ports, from IMF PortWatch, which publishes them weekly; AIS gaps and slow spells near subsea cables and pipelines; vessels broadcasting an IMO number that is on a sanctions list; UKMTO's maritime incident reports; and, from Global Fishing Watch, AIS-off events worldwide, the activity of ships broadcasting a sanctions-listed IMO number, and vessels present and radar detections at the chokepoints.

**Judgments.** None. Every item is an observation, tier routine or anomaly, with no probability, no likelihood term and no forecast.

**Baseline.** The mean daily count over the newest 7 days against the 7-day means ending on each of the 91 days before: a robust z from their median and median absolute deviation, tripping at 3.5 or more either way with a change of at least 25%. A standing shift is judged against the same weeks of the year from before it began.

**Known failure modes.**

- PortWatch counts transits seen in AIS. A ship crossing with its transponder off is not counted, so a fall can be a fall in AIS-visible traffic and not in traffic (assumption WK-ASM-1, untested).
- PortWatch updates weekly; its newest day is 2 to 9 days old in ordinary weeks.
- A thin baseline has no usable scale: under one vessel a week there is no z, and the page says too thin to score.
- An AIS gap or slow spell near a subsea line says nothing alone about what the vessel did (WK-ASM-2, untested).

**When a source fails.** A chokepoint with any of its newest 7 days missing is listed on the page and left out of the feed.

**Refreshed.** Expected within 240 hours; COP marks the feed stale after 408.

**Licence and terms.** Wake code GNU AGPL-3.0; IMF PortWatch data under the IMF's terms of use (reuse with attribution, a transformation stated; automated bulk download needs the IMF's permission); Digitraffic AIS (Fintraffic) CC BY 4.0; OpenStreetMap subsea lines ODbL 1.0; sanctions list entries as joined by Headwind (OFAC SDN, a US government work; UK Sanctions List, OGL v3.0; France's Registre national des gels, Licence Ouverte 2.0; Canada's consolidated list, Canada.ca terms, non-commercial reproduction); Global Fishing Watch API v3 data CC BY-NC 4.0, non-commercial use only, credited Powered by Global Fishing Watch

**Where.** Site <https://wake.theintelligence.company>; its method page is not public. Card read on 2026-12-09.

## Verdict

**Measures.** Every forecast registered in the suite's public ledger, scored when it resolves: the Brier score with Murphy's decomposition (reliability, resolution, uncertainty), by program. Kept apart from that score, the record of COP's weekly direction words.

**Judgments.** The forecasts are the judgments. Each has a probability, its ICD 203 term and a separate confidence, with the resolution rule, source and deadline written before the outcome can be known. Nothing registered is edited or deleted; a correction is a new line.

**Baseline.** Each question's own reference probability, written at registration from a plain rule (a base rate, a market, no change), so a forecast is scored against what could have been said without judgment. Questions that one decision settles together are a cluster, and each member of a cluster of k weighs 1/k.

**Known failure modes.**

- With fewer than 30 resolved forecasts in a program, the base rate comes from the same few outcomes, so no skill figure is given.
- Forecasts registered before 15 Nov 2026 carry no reference probability.
- A resolution source may publish late or become unreachable (assumption VD-AS-1, untested).
- A rule written at issue time may need judgment to apply later (VD-AS-2, untested). A forecast whose own void condition is met is voided, shown on the scorecard and never scored.

**When a source fails.** A forecast is not due before its rule's earliest check time and cannot be resolved before it; until then it stays open.

**Refreshed.** Expected within 48 hours; COP marks the feed stale after 168.

**Licence and terms.** Verdict ledger (public)

**Where.** Site <https://verdict.theintelligence.company/>; method page <https://github.com/metacog-osint/verdict/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## COP

**Measures.** The latest items of every live program merged into one snapshot every two hours, each item keeping its program's sources and licence. Each Monday it also locks one direction word per place in a hash-chained, append-only log, from data through Sunday.

**Judgments.** None of its own. An item keeps the kind its program gave it. A direction word is not a forecast and carries no probability, so its record is kept apart from the Brier score.

**Baseline.** For direction words, the frozen 14-day baseline logged with the word. The following week each layer that moved is put through the same move test, and the word held, reversed or faded. The method page linked here is Verdict's, where that rule is written.

**Known failure modes.**

- A layer read on fewer than 5 of the 7 days voids the direction call.
- Skill per word is given only from 30 independent scored calls, and words from before 23 Nov 2026 are never scored.
- The snapshot inherits each program's limits: an anomaly is unusual against that program's own baseline and is not a warning.

**When a source fails.** A program whose feed has not been refreshed within its stated hours is flagged stale, and its items are shown as a last good copy, not as current.

**Refreshed.** Expected within 4 hours; COP marks the feed stale after 12.

**Licence and terms.** Each item keeps its program's licence

**Where.** Site <https://cop.theintelligence.company>; method page <https://github.com/metacog-osint/verdict/blob/main/doctrine/method.md>. Card read on 2026-12-09.

## Relief

**Measures.** Four publishers' own records: IFRC emergency appeals and DREF allocations, with amounts requested and funded and people targeted; WHO Disease Outbreak News notices; OCHA's funding and needs figures for response plans; and counts of ReliefWeb reports.

**Judgments.** None. Every item is an observation, tier routine or anomaly.

**Baseline.** For each country, the emergencies that drew their first IFRC appeal in the last 90 days against that country's own average per 90 days over the ten years before, with the Poisson tail probability published beside it. Regional and global appeals count toward no country's baseline.

**Known failure modes.**

- An IFRC appeal shows where the Red Cross and Red Crescent asked for money. Crises the ICRC, the UN or a government leads may have none: no appeal does not mean no need (assumption RL-ASM-1).
- IFRC keeps many appeals marked Active long after their end date: 205 of 366 on 16 Nov 2026 (RL-ASM-2, strained).
- A WHO notice dates WHO's publication, often weeks after the member state's notification, not the outbreak (RL-ASM-3).
- Funding given outside a plan, or not reported, is not counted, so a low funded share can understate what reached a response (RL-ASM-5).
- A count of ReliefWeb reports measures reporting attention, not need or severity (RL-ASM-6).

**When a source fails.** A lane that fails keeps its last good items, marked as such, and the feed's health block says the source is failing. It never reads as nothing new.

**Refreshed.** Expected within 12 hours; COP marks the feed stale after 36.

**Licence and terms.** Relief code GNU AGPL-3.0; IFRC GO data non-commercial with attribution, analyses allowed, no copying of the data bank (counts and links only from the ten-year read); WHO Disease Outbreak News: titles, dates, countries and links with acknowledgement, notice text never kept or republished; HDX HAPI funding and needs rows only where the dataset licence is open (OCHA FTS and HPC, CC BY-IGO 3.0, credited); ReliefWeb: counts, ids, dates and links only, no ReliefWeb names or text

**Where.** Site <https://relief.theintelligence.company>; method page <https://github.com/metacog-osint/relief/blob/main/doctrine/method.md>. Card read on 2026-12-09.
