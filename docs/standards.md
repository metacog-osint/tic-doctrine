# Analytic standards (tic-standards-1.1)

**Version 1.1, 10 Dec 2026 (kit 0.6.35).** The analytic standards every program of The Intelligence Company works
to, gathered in one place. Each part below is its own page with its own format or method version; this page gives
the set one version number and one change log, so a reader can cite the standards as they stood on a given date.

**Claim.** The suite takes as its checklist the analytic tradecraft standards that ICD 203 publishes, but the directive
binds Intelligence Community elements only, and nobody has certified or assessed the suite against it. Everything is
built from publicly available information.

## The parts

| Part | What it settles | Its own version |
|---|---|---|
| [Tradecraft](tradecraft.md) | Each of ICD 203's nine analytic tradecraft standards, the feed fields that carry it and what the linter checks | kit 0.6.31 |
| [How to read our judgments](language-key.md) | Measurement kept apart from judgment; the likelihood terms and their probability ranges; confidence kept apart from likelihood | follows the kit |
| [Confidence rubric](confidence-rubric.md) | How confidence is set: by written rules over named factors, not by statistics | `tic-confidence-1.0` |
| [Event ladder](event-ladder.md) | When an event is a lead, confirmed or verified, and how independent sources are counted | kit 0.6.13 |
| [Sources and withholding](sources-and-withholding.md) | How sources are named and graded (Admiralty reliability kept apart from credibility), and what is withheld and why | follows the kit |
| [Feed contract](feed-contract-v2.md) | The fields every published item carries, so each standard can be checked by a machine | `tic-feed/2`, revision 2.2 |
| [History log](history-log.md) | How a change to a published item is recorded, so a judgment's history can be read back | `tic-history/1` |
| [Method cards](method-cards.md) | Per program: what it measures, its baseline, its known failure modes, what it shows when a source fails, its licence | `tic-method-card/1` |
| [Corrections](corrections.md) | What the suite published that was wrong, and the fix | `tic-correction/1` |
| [OWASP OSINT Verification Standard](oovs-mapping.md) | Where each of the ten OOVS v0.1.0 requirements is met in the kit, and where it is not. A mapping, not an assessment | OOVS v0.1.0 |

[Significance of closures and official warnings](significance.md) is a draft and is not part of this version.

## How the version moves

- **Major** (2.0): a rule changes, so an item published under the old version could be read differently under the
  new one. Examples: a likelihood term's probability range, the rule that keeps likelihood and confidence apart, what
  counts as an independent source.
- **Minor** (1.1): a part is added, or a part gains a rule that changes no earlier reading. Examples: a new method
  card, a new optional feed field.
- Wording, links and examples change without a version step.

Each change is a line in the log below, with the kit version that carried it.

## Change log

| Version | Date | Kit | Change |
|---|---|---|---|
| 1.0 | 9 Dec 2026 | 0.6.34 | First versioned set: tradecraft, language key, confidence rubric, event ladder, sources and withholding, feed contract, history log, method cards and the corrections log. |
| 1.1 | 10 Dec 2026 | 0.6.35 | Added the mapping to the OWASP OSINT Verification Standard v0.1.0 (OOVS), which names the gaps as well as what is met. |
