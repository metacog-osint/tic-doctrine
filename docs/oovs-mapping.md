# Mapping to the OWASP OSINT Verification Standard (OOVS v0.1.0)

**Part of [tic-standards-1.1](standards.md), kit 0.6.35, 10 Dec 2026.** Where each of the ten requirements of the
OWASP OSINT Verification Standard is met by something in this kit or the programs' feeds, and where it is not.

**What this is, and is not.** A mapping, read requirement by requirement against OOVS v0.1.0 (released 5 Aug 2026,
assurance baseline L1, CC BY-SA 4.0; read at commit `42eed9d` of
<https://github.com/OWASP/OWASP-Open-Source-Intelligence-Standard>, file `oovs/v0.1/standard.md`). It is **not an
OOVS assessment**: no sample was drawn, no assessor recorded results, and no outcome is claimed. OOVS sets its own
format for a published result (section 4.4), and this page does not use it. The requirement titles are OOVS's; the
summaries are ours, shortened. Read the standard itself for its wording.

**Status words.** *Met by* means a rule or field in the kit does what the requirement asks for the published items.
*Partly* means some of it is in place and the rest is named under *Not covered*. Neither is an OOVS result state.

## The one that matters most: reliability apart from credibility

OOVS-v0.1.0-04 requires source reliability to be evaluated separately from the credibility of each claim, and its
informative confidence template (section 8) allows a controlled lexicon only when it keeps **source reliability,
information credibility, likelihood and confidence distinct**. The kit keeps all four apart, each in its own field:

| OOVS asks to keep apart | In the kit | Where it is defined |
|---|---|---|
| Source reliability | The letter of the Admiralty grade, A to F, on each `sources[]` entry | [`vocab/grading.json`](../vocab/grading.json) |
| Information credibility | The number of the same grade, 1 to 6: how believable the information that source gave for this item is | [`vocab/grading.json`](../vocab/grading.json) |
| Likelihood | `probability` and its ICD 203 likelihood term, on judgments only; the linter fails a term that disagrees with its probability | [Language key](language-key.md) |
| Confidence | `confidence` with `confidence_basis`, a separate field, never in the same sentence as the likelihood | [Confidence rubric](confidence-rubric.md) |

## Requirement by requirement

| OOVS requirement | Status | Met by | Not covered |
|---|---|---|---|
| **01 Authorised purpose and proportionality.** A record, made before collection, of the decision served, owner, authority, scope, necessity, harm, alternatives, retention and stop conditions. | Partly | Each program keeps written registers (requirements, warning problems, assumptions, method; `templates/doctrine/`), and every item names the requirement it answers in `requirement_ids[]` or `warning_problem_id`; `python tic.py registers` checks them. The suite collects publicly available information only. | No per-collection record of foreseeable harm, less-intrusive alternatives, retention intent or stop and escalation conditions. |
| **02 Collection boundary and data minimisation.** Defined and enforced source, technique and time boundaries; incidental and sensitive data minimised; no bypassing access controls or deception. | Partly | Each program's source register says how every source is used (ingested, shown, linked or excluded); sources whose terms forbid republishing are left out, and terms that forbid re-identifying people are followed ([Sources and withholding](sources-and-withholding.md)). Influence-operation reporting stays at operation level, never the individual account holder. | The suite **labels** data about US persons (`us_person_data`) rather than removing it, so a reader bound by those rules can filter. That is a deliberate difference from OOVS's minimisation default. Technique allow and deny rules are not written down in one place. |
| **03 Source provenance and integrity.** A provenance record per material item: source, observation time and zone, collector, method, original or derived, transformations, integrity check. | Met by, mostly | `sources[]` carries the ICS 206-01 citation fields with `accessed_at`, `descriptor` (provenance, collector or tool), `lineage_id` and `source_type`, which marks the suite's own readings and derived or model output apart from outside sources. `data_as_of` (when it was true) is kept apart from `published_at`; all times are UTC. `method_version` names the method; the [history log](history-log.md) records each change to a published item. Optional `evidence_hash` and `archive_url`. | Per-item transformation steps are described by the method, not logged per item. `evidence_hash` is optional. The kit does not yet say in words that a hash shows a copy is unchanged, not that its content is true, as OOVS requires. |
| **04 Source and claim assessment.** Reliability kept apart from credibility; each claim linked to evidence for and against; shared origins traced so reposts are not counted twice; metadata and detector results treated as signals. | Met by, mostly | The Admiralty grade (above). The [event ladder](event-ladder.md) counts origins, not outlets: wire copies and texts sharing 80% of their words are one origin, one government's outlets and officials are one origin, an aggregator is never an origin, and the suite's own readings, model output and machine summaries are never counted. A party's claims and state media never verify an item alone. `independence_group` and `lineage_id` carry the grouping. | No per-claim field for contradicting evidence or a gap log; contradictions are carried only as `alternatives[]` on judgments. |
| **05 Corroboration and confidence.** Confidence and its basis stated for every judgment; corroboration matched to consequence; claims without it labelled unverified. | Met by | Every judgment states `confidence` and `confidence_basis` under the written [rubric](confidence-rubric.md). The ladder labels a single-origin report a **lead**, to be read as "reported", and the [coverage table](event-ladder.md) says when a place has no independent source rather than calling it quiet. Like OOVS, the ladder sets no fixed source count for every case: an official source within its own remit or a published geolocation can verify. | The suite does not grade its items by consequence of error; every verified item meets the same rule. |
| **06 Analytic transparency and reproducibility.** Observation, inference, assumptions, alternatives and unknowns kept apart; methods recorded so a competent reviewer can rebuild the reasoning. | Partly | `kind` (observation, assessment, forecast) on every item, and the linter fails an observation that carries a probability. Judgments list `alternatives[]`. Each program publishes its method and assumptions register, and a [method card](method-cards.md) states what it measures, its baseline, its known failure modes and what it shows when a source fails. The code is public. | No independent reviewer has rebuilt a product's reasoning from the records, which is OOVS's test for this requirement. |
| **07 Rights, privacy and safeguarding.** Obligations identified for the context; minimisation, access, retention, accuracy review and a correction route; specialist review for high-consequence use. | Partly | A withholding rule modelled on the duty-to-warn trigger of ICD 191: a credible, specific threat to a person is not published, is referred, and only the monthly count is shown ([Sources and withholding](sources-and-withholding.md)). The `us_person_data` label. Source terms followed. A public [corrections log](corrections.md). | No written register of obligations or impact assessment; no stated retention or deletion schedule; no stated rule for material about minors. |
| **08 AI and automation assurance.** AI output treated as unverified until checked; system, version, inputs and reviewer recorded; AI never counted as independent corroboration. | Partly | Model output and machine summaries are never counted as an origin or an independent source (event ladder, coverage counting). `human_review` on every item says whether a person reviewed it (none, sampled or full). `method_version` names the method that made the item. Watchfloor codes stories with a language model (its README names it), and its items are observations at tier routine or anomaly, not judgments. | The feed contract has no field for the model's name, version or configuration, and no record of an accountable reviewer per AI-assisted item. |
| **09 Dissemination and action controls.** Each product states audience, confidence, caveats, validity and release authority; caveats kept downstream; report, lead, assessment and verified finding kept apart; a route to withdraw or correct. | Met by, mostly | Each item carries its caveats with it: `kind`, `tier`, `status_class` (assessed, reported or claimed), the ladder state (lead, confirmed, verified), `valid_until`, and a link to the [language key](language-key.md). This is the same split OOVS asks for between a report, a lead, an assessment and a verified finding. Withdrawal is a new item with `msg_type` `cancel` or `error` and `supersedes`; the history log and corrections log keep the record. | Every product is public, so there is no recipient list or handling marking. No release authority is named per item. |
| **10 Governance, audit and improvement.** Accountable roles, competence, an independent challenge route, periodic review, and a log of errors, corrections and improvements; high-consequence release not approved only by whoever made it. | Partly | The [corrections log](corrections.md) (append-only, started 9 Dec 2026), the history log, this set of standards with its versioned change log, a linter run over every live feed (`tools/lint_live.py`), and [Verdict](https://metacog-osint.github.io/verdict/), the public forecast ledger that scores forecasts after they resolve. | Programs publish on a schedule without a second person approving each release. Roles, competence and a challenge route are not written down. |

## OOVS's lifecycle gates

OOVS groups its requirements into six gates (section 6). Read against the rows above: **G0 Initiate** (01, 02, 07)
and **G5 Learn** (07, 10) are the thinnest here; **G1 Acquire** (02, 03) and **G2 Assess** (04, 05, 06) are the
strongest; **G3 Automate** (03, 06, 08) lacks a model record; **G4 Release** (07, 09, 10) carries its caveats but has
no second approver.

## Keeping it current

OOVS identifiers (`OOVS-v0.1.0-NN`) are stable within its 0.1 line. When OOVS publishes a new version, read it again
and update this page; when a kit change closes a gap named above, move it to *Met by* and record it in the standards
change log.
