# Method cards (`tic-method-card/1`)

One file per live program. A card is the short form of the program's own method page: a reader can see what the
program measures and how it is known to fail without reading the whole method. `tools/build_cards.py` joins the cards
with the suite registry and writes [`docs/method-cards.md`](../docs/method-cards.md).

## Fields

- `program`: the program's id in `vocab/programs.json`. Name, family, site, refresh hours and licence are read from
  that row, never repeated here.
- `read_on`: the date the method page was read for this card. A card is as old as this date.
- `method_page`: the public address of the program's method page, or `null` when the page is not public.
- `measures`: what the program measures or records, and from which sources.
- `judgments`: which analytic judgments the program publishes (forecasts, assessments), or that it publishes none.
  Measurement and judgment are kept apart in every feed (`kind`), so the card says which a reader will find.
- `baseline`: what a reading is compared against before it is called unusual, and whether that is rolling or fixed.
- `failure_modes`: ways the measure is known to mislead, as the program has written them down, with the id of the
  assumption in the program's register where there is one and that assumption's state (holds, strained, broken,
  untested).
- `no_data`: what the program shows when a source fails or a reading is missing.

## Rules

- A card restates the method page. It never adds a claim the method page or the program's registers do not make.
- Where the method page is silent, the card says so in plain words. It is not filled in from memory.
- When a program changes its method, its card is read again and `read_on` moves.

`python tools/build_cards.py --check` fails when the page is out of step with the cards or the registry, and
`python tests/test_cards.py` fails when a live program has no card or a card is malformed.
