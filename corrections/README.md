# Corrections log (`tic-correction/1`)

`corrections.jsonl` holds one JSON object per line, oldest first. It is append-only: a line is never edited or
removed. A mistake in a correction is corrected by a new line whose `amends` names the earlier id.
`python tools/build_corrections.py` writes [`docs/corrections.md`](../docs/corrections.md) from it; `--check` fails
on a malformed line or a page out of step.

Keys, in this order:

| Key | What it holds |
|---|---|
| `correction` | `tic-correction/1` |
| `id` | `C-<year>-<nnn>`, the year of `fixed_on`; ids rise down the log |
| `program` | A live program's id in `vocab/programs.json`, or `suite` for something that is no one program's |
| `kind` | `data` (a number or an item), `method` (a method statement or a rule), `wording` (text that said more or other than the data), `site` (a page that showed something wrong) |
| `published_on`, `found_on`, `fixed_on` | Dates, `YYYY-MM-DD`, in that order |
| `where` | An https link to the page, the item or the commit that fixed it |
| `published` | What was published, in a sentence |
| `wrong` | What was wrong with it, in a sentence |
| `fix` | What changed, in a sentence |
| `amends` | The id of an earlier line this one corrects, or `null` |

A forecast that resolves the other way is not an error to record here: forecasts are scored in Verdict's ledger,
which keeps its own corrections as new lines. A routine change to a published item (a new reading, an update) is in
the program's history log, not here.
