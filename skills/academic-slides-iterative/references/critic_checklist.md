# Critic Checklist

One-page gates for Phase 1 (content) and Phase 3 (fact-drift).

## Phase 1 — content gate (run before any LaTeX)

- [ ] 1. One concept per slide. No "and" joining two ideas.
- [ ] 2. Every slide has a real file / line / JSON path in the scratch note.
- [ ] 3. Takeaway sentence stands alone without the artefact.
- [ ] 4. Slide 2 is the 두괄식 TL;DR with `[added] / [worked] / [missing]`.
- [ ] 5. No filler slides (contributions, conclusion, acknowledgements) unless asked.
- [ ] 6. No taxonomies unless the code meaningfully splits on them.
- [ ] 7. Examples are real, not illustrative.
- [ ] 8. Slide body is abstract; file paths / line numbers / rev labels live in the companion.
- [ ] 9. Any "agent did X" example has been grep-confirmed NOT to be a seed.
- [ ] 10. Talks/defenses: term slide and question-map slide before the first result.
- [ ] 11. Every research question opens with a divider slide (question map, current one highlighted).
- [ ] 12. The deck ends with an answer slide that answers the title question.
- [ ] 13. `term_ledger.md` exists; one name per concept; metric names say rate/share; condition labels say what is fixed.
- [ ] 14. Every abbreviation is defined on the slide that shows it.
- [ ] 15. Zero markers from `slide-slop-markers.md`.

## Phase 3 — fact-drift audit (run before push)

- [ ] A. Every mechanism claim re-grepped: still true in current code?
- [ ] B. "Feature missing" claims rewritten as "wired but unused" if infrastructure exists.
- [ ] C. Every numeric claim re-read from the JSON source; newer run = newer number.
- [ ] D. External critic feedback: file-confirmed, not reflexively accepted or rejected.
- [ ] E. Seed-vs-discovered distinction preserved in every skill/example slide.

## Visual checks (Phase 2, per-page)

- [ ] V1. No text clipped at slide edge.
- [ ] V2. Arrows terminate on box borders, not through other boxes.
- [ ] V3. No arrow lands in empty space adjacent to a box.
- [ ] V4. Table columns do not run off page.
- [ ] V5. Verbatim blocks are not cut off at bottom.
- [ ] V6. White background on every page, title and dividers included.

## Export check (Phase 3.5, before sending)

- [ ] X1. PDF re-exported after the last edit (timestamp later than the edit).
- [ ] X2. `pdftotext` grep for banned and old terms returns 0.
- [ ] X3. Page count matches the deck.

## Exit criteria

- All 15 content gates pass
- All 5 fact-drift gates pass
- All 6 visual checks pass on every page
- All 3 export checks pass
- `pdflatex` RC = 0; no `LaTeX Error` / `Undefined control sequence`
- Only cosmetic overfull (e.g., Metropolis ~15pt title-page vbox) remains
