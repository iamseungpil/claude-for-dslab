# Slide AI-slop markers

Markers that make a deck read as generated rather than written. Check every
title, caption, card and speaker note against both tables before a deck is
called done. The writing markers are the same list the `academic-poster`
skill uses (`academic-poster/references/poster-slop-markers.md` has the full
before/after examples from a NeurIPS poster); this file adds what is specific
to slides. When a writing marker is added or changed here, change the poster
list too, so the two copies do not drift.

Sources: Wikipedia "Signs of AI writing"; Colin Purrington, "Designing
conference posters"; MIT Communication Lab #betterposter critique.

## Writing markers

| Marker | Why it reads as AI | Fix |
|---|---|---|
| Colon slogan ("Autonomy is enough: models go broke") | One sentence plays ad line and explanation at once | One declarative sentence with a subject and verb |
| Pun or imperative title ("Hand over the choice", "Read it inside") | The title does not say what the slide is | A short noun phrase naming the experiment or object |
| Bold label + colon opener ("Read: … Write: …", "Key insight: …") | Cuts the prose into a form; the links between sentences vanish | Drop the label, start with the subject |
| Triads ("fast, robust and scalable") | Form shows before content | Keep what was measured; list three only if all three were |
| Stock contrast ("not X, but Y", "two tools, one goal") | Rhetoric in place of a result | State the measured result |
| Over-compressed noun stack | A first-time listener cannot unpack it | Put the verb back |
| Semicolon-joined claims | Mechanical rhythm, hard to say aloud | Two sentences |
| Template names ("Why it matters", "Key takeaways", "The big picture") | Fits any deck, so says nothing | Plain academic names (Motivation, Scope, Summary) or the question itself |
| Summary register in speaker notes (every note ends in a moral) | Notes sound recited, not spoken | End on the result or the next question; run `talk-script-clarity` |
| Undefined or drifting terms (one concept, three names) | The audience hears three concepts | One name per concept, from `term_ledger.md` |

## Layout markers (slides)

| Marker | Why it reads as AI | Fix |
|---|---|---|
| Tinted callout box with a thick left rule on every slide | The chat-UI "summary" box; on every slide it is decoration | No box, or one hairline rule; emphasis by weight |
| ALL-CAPS kicker labels (INSIGHT, EVIDENCE, KEY RESULT) | Template voice taking space without content | Delete; the title already names the slide |
| Every slide the same card grid (three cards with icon + heading + two lines) | Reads as a dashboard; nothing stands out | One visual per slide, chosen by the data's job (Phase 1.6) |
| Bullet wall | The speaker reads the slide | One visual plus at most two short sentences; the rest to the companion |
| ✓/✗ "is / is not" lists | Scope as a checklist, reasons missing | Two or three plain sentences |
| Big number with no comparison or unit | The audience cannot tell what it is a multiple of | Comparison and unit right under it; pick a unit people can read |
| Icon on every heading | Template feel | Icons only inside a method figure, pointing at a real element |
| Dark title / divider frames, gradients, glow | Theme defaults, prints badly | White background on every slide |
| Emoji | Never in an academic deck | Remove |

## How to apply

1. Grep the slide HTML/TeX and the notes for `:` inside titles, ALL-CAPS
   words, `✓`, `✗`, emoji ranges, and the template names above.
2. Read each slide once more for triads, stock contrasts and noun stacks
   (grep cannot find these).
3. Report the hits as a slide-by-slide before/after table and get approval
   before rewriting text the user wrote.
