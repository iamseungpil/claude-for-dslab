---
name: "academic-slides-iterative"
description: "Build or redesign research-talk decks (Beamer or Claude Slides artifact): research-question sections with a divider slide per question, white background, AI-slop check, term ledger and abbreviation legends, insight-first outline, deck diagnosis, chart form chosen by the data's job (no plain bars), prototype gate, render-verify, fact-drift audit, pre-send export check. Triggers: academic slides, seminar deck, slides look bad, too much text, better charts, 세미나 슬라이드, 슬라이드 시각화 개선, 글만 있는 슬라이드, 막대 그래프 말고, 한 슬라이드 한 개념, thesis defense, lab meeting slides, 학위 심사 발표, 연구 질문 단위 발표, 섹션 구분 장, 슬라이드 AI 티, 용어 통일, 약어 범례."
allowed-tools: [Read, Write, Edit, Bash, Glob, Grep]
license: MIT license
metadata:
  skill-author: DS-Lab Research
---

# Academic Slides Iterative

Build research-talk decks — LaTeX Beamer **or** a Claude Slides artifact —
through an iterative loop: **source → content → diagnose → form → prototype →
render-verify → fact-drift**, with a self-critic gate at each phase. Every
slide carries exactly one message, carried by a visual (chart, diagram,
flowchart, code, I-O example) — not by a wall of prose or a box of bullets.

The deck itself is **lean**: keywords + figures, captions shrunk to
one-liners. The depth lives in a **companion markdown** the speaker reads
off-stage.

## When to use

- User is preparing an implementation walkthrough, research talk, thesis
  defense, lab meeting, seminar, or weekly research update and wants a
  polished Beamer deck or Claude Slides artifact.
- User explicitly wants "one concept per slide" / "minimum prose" / "flowchart
  and code, not bullet lists" / "두괄식" / "lead with conclusion".
- User wants the slides to actually reflect their code — function names
  and real data examples — rather than generic bullet points.
- User wants to iterate until clipping / overflow / arrow overlap / stale
  claim issues are all resolved.
- User wants both (a) a lean deck and (b) a companion prose document with
  deeper explanations.
- User says an existing deck "looks bad", has too many text/box-only pages,
  or that the charts look low-effort ("막대만 있어서 성의없다"). Start at
  Phase 1.5 (diagnose) after Phase 0.
- User gives a reference deck whose look should be matched (copy its tokens:
  palette, fonts, kicker/tracker/takeaway-band layout).

## Non-goals

- Does not generate AI images (no external renders).
- Does not write survey papers or long-form manuscripts (see
  `academic-latex-pipeline`).
- Does not hand-build .pptx files. For PowerPoint output, build the Slides
  artifact (it exports .pptx/PDF) or Beamer → PDF.
- Does not invent data to fill a chart. No raw numbers → keep the original
  figure, cropped and annotated.

---

## Standing rules (apply in every phase)

- **White background.** Every slide, including title and section dividers,
  sits on pure white (#FFFFFF). Dark title or divider frames read as a
  template and print badly. Beamer: `\metroset{background=light}` and a
  white `frametitle`/section page; Slides artifact: `BG = #FFFFFF`.
- **No AI slop.** Check every title, caption, card and speaker note against
  `references/slide-slop-markers.md` (shares its writing markers with the
  `academic-poster` skill). A marker found is a fix, not a style choice.
- **Edit a copy.** When the user has an original deck they want kept, edit
  only the copy and say which one you changed.
- **Keep the user's illustrations.** Shorten text first; never drop a
  picture the user put in, AI-drawn or not.

---

## Phase 0 — gather grounded source material

Before writing any slide, collect concrete artefacts the talk needs to
reference.

1. Read the user's intent message verbatim. Extract which acts / parts
   they want covered.
2. Read the code / data the talk is about. For every claim that will land
   on a slide, open the actual file and cite `path:line` in a scratch
   note. A scratch note reference is private to the author; **slides
   themselves usually do not show file:line** (see Phase 1 rule 8).
3. If the talk cites experimental numbers, load the JSON logs and extract
   the exact counts. Never paraphrase a number.
4. If the talk cites function signatures or code bodies, copy them
   verbatim from the source.
5. If real example prompts / skills / responses exist in run artefacts,
   pull at least 3 concrete examples and decide which diversity axis you
   want to show.
6. **Seed vs agent-discovered check.** If the example is a skill / prompt /
   hypothesis that could have come from a hard-coded seed library or
   prompt scaffold, verify its origin before calling it "what the agent
   did". A slide that says "look at this skill the agent found" but shows
   a seed is a factual error. Grep the seed files (e.g., `seed_library.py`,
   `initial_goals.json`) and exclude any example found there.

Write the findings to `slides_source_notes.md` alongside the eventual
`.tex`. Every slide you later draft must cite back to a source note entry.

---

## Phase 1 — insight-first prose outline (content gate)

Produce a Markdown outline where each slide is a heading with ≤ 80 words
of prose describing the one idea, the supporting artefact, and the
takeaway sentence. **Do not start LaTeX until this outline passes the
self-critic gate below.**

### Mandatory structural skeleton

The outline must start with a **두괄식 TL;DR slide** (slide 2, right
after title) shaped as three pillars:

- `[added since <baseline>]` — what mechanisms are new
- `[worked]` — what measurable effect they had
- `[missing]` — what is still failing, honestly

Paper-digest style: the three pillars chain together as a **one-sentence
narrative** ("before X → added Y → got Z → still missing W"). The
baseline can be a commit hash ("since Friday's commit 1bcf2b5"), a
previous release, or a described prior state.

For a seminar, paper talk or thesis defense, use the **research-question
skeleton** below instead of the three-pillar TL;DR.

### Research-question skeleton (talks and defenses)

The deck is built from research questions, not from experiments. Each
question is one section, and every section opens with a divider slide.

1. Title
2. Hook / motivation (one slide)
3. **Term slide**: the few terms the talk depends on, each defined by what it
   does in this study rather than by its dictionary sense, with units for
   every metric. Everyday words the audience might read loosely (the
   field's loaded words, such as "reasoning", "understanding", "robust") are
   defined here or not used at all. A worked example is in
   `references/style_guide.md`.
4. **Question-map slide**: how the questions follow from the motivation, as
   one chain (generic shape: "does the effect happen? → is our factor really
   the cause? → can we see it inside? → does changing it change the
   behaviour?"). This answers "how were the RQs derived and how do they
   connect?" before the first result.
5. Per question, one section:
   - **Divider slide**: the question map again with the current question
     highlighted and the others greyed, so the audience knows where it is.
   - Why this question needs this experiment (the logical necessity).
   - Method figure (the experiment visible without reading).
   - Result (one chart form from Phase 1.6).
   - Interpretation, ending in the sentence that opens the next question.
6. **Answer slide**: the title question answered in one sentence, with the
   per-question answers under it (this slide is required; Phase 1 gate 5
   does not apply to it).
7. Limits and next steps.

Slide titles inside a section stay short noun phrases (gate 10); the
question itself lives on the divider and in the speaker note.

Body slides should be sequenced:

1. Title
2. **TL;DR** (the three-pillar slide)
3. Structural overview (per-turn loop / phases / architecture)
4. Module or component maps
5. Per-module deep-dive slides, each with one real I-O example
6. "What worked" — headline structural numbers
7. "What is missing" — the honest gap
8. Minimal fixes (not new architecture)
9. Appendix slides — real traces, time series, lifecycle tables

### Per-slide outline template

```markdown
### Slide N — <title>
*One concept:* <one sentence>
*Artefact:* <flowchart | verbatim code | table | example box>
*Source:* <file:line or run JSON path (private — do not print on slide)>
*Takeaway sentence:* <one sentence the speaker will say>
```

### Phase-1 self-critic gate

Loop the following checks until all pass:

1. **One concept per slide.** If a slide's *one concept* line reads like
   two ideas joined by "and", split or drop the second idea.
2. **Source grounded.** Every slide must name a real file, line, run
   namespace, or JSON path in the scratch note. "In the world model" is
   not a source.
3. **Takeaway readable alone.** If the speaker's takeaway needs the
   artefact to make sense, rewrite the sentence to stand alone.
4. **Opening present.** Progress-update decks: slide 2 is the three-pillar
   added/worked/missing TL;DR. Talks and defenses: the term slide and the
   question-map slide come before the first result, every question section
   opens with a divider, and the deck ends with the answer slide.
5. **No filler slides.** No "what this talk contributes" /
   "acknowledgements" slides unless the user explicitly asked. The answer
   slide of the research-question skeleton is not filler.
6. **No fake taxonomies.** No five-kind / taxonomy slides if the
   implementation does not meaningfully split on them. Show flat lists
   of real examples instead.
7. **Real examples over illustrations.** If the talk is about a system
   that has produced actual artefacts (skills, prompts, run responses),
   the slide must show a real one — not a made-up one.
8. **Abstract on the slide, concrete in the companion.** The slide body
   itself should describe principles, not file paths / line numbers /
   rev labels / plan codes. These belong in the companion talking-points
   markdown. Exception: a short \texttt{path/file.py} citation on a
   side-note for a trace slide is acceptable.
9. **Seeds excluded from "agent did X" slides.** Any example framed as
   "what the agent discovered" must not be a hard-coded seed. Verify via
   grep of seed files before inclusion.
10. **Short noun titles, no subtitles.** A title names the slide
    ("선택 사다리", "Matched cap", "기여: 분리 · 이유 · 확장"); it is not
    a declarative sentence and has no grey subtitle under it. The message
    lives in the visual's annotation and in the speaker note.
11. **Visual named for every body slide.** Each outline entry names its
    chart form from the Form table (Phase 1.6). "Text card" is not a form.
12. **No filler sequence.** Agenda/contents only as a section divider that
    carries the section's question (RSP style), never as a standalone list.
13. **Term ledger.** Keep `term_ledger.md` beside the outline: fixed terms,
    banned terms (with the replacement), the unit of every metric, and every
    abbreviation. One concept has one name across slides, notes and the
    companion. A metric that is a share or a rate says so in its name
    ("error rate", "refusal rate"), so it never reads as a count.
    A condition label names what is held fixed ("fixed budget", not
    "fixed").
14. **Abbreviation legend.** Any slide that shows an abbreviation (G, M, GM,
    SAE, R², AUC, condition codes in a figure) defines it on that slide, in
    a one-line legend or the axis label. Do not rely on an earlier slide.
15. **No slop markers.** Titles, captions and notes pass
    `references/slide-slop-markers.md`.

Only when all checks pass, proceed.

---

## Phase 1.5 — diagnose an existing deck (redesign requests)

Render every page, then classify each slide into exactly one bucket and
count them:

| Bucket | Test |
|---|---|
| text-only | no img/svg/chart; body is prose, cards, or boxes |
| plain bars | any bar chart, esp. 1–2 bars, saturated blocks, a number on every bar |
| pasted figure | original paper/matplotlib image (small type, clashing colours) |
| native visual | chart/diagram drawn in the deck's own grammar |

Also log: empty bottom halves, hero numbers that repeat the chart, every-point
labels, captions < 24px, red used as a series colour. Report counts and the
worst examples before proposing anything.

## Phase 1.6 — pick the form by the job the data does

Colour comes last. Plain bars are banned; a bar is acceptable only for a
stacked part-of-whole decomposition.

| The data's job | Form |
|---|---|
| same unit before → after (fixed → variable, base → trained) | dumbbell, CI whiskers when CIs exist |
| many effects with intervals | forest plot with a 0 line; rows that clear 0 in accent, others grey |
| 2–3 paired conditions | slope chart, values at both ends |
| 2×2 factorial (does factor B matter?) | interaction plot (two lines; overlap = no effect) |
| ordered levels of a permission/autonomy | step (staircase) chart, jump bracket with CI |
| scores that reset when a new test appears | sawtooth timeline on a real time axis |
| a count is the message (77 of 109; 2.9%) | unit/waffle grid |
| dose → response vs controls | lines, accent for the handle, grey for controls, z in end labels |
| one run over time (a game, a trajectory) | annotated step/line + small-multiple of a derived ratio |
| indicators across tasks | sequential one-hue heatmap, n.s. cells hatched/grey |
| prior work | lineage track with thumbnails + chips, ours as the highlighted last node |
| method | token strip / pipeline diagram (what is cut, what the teacher sees) |
| definitions that drift | swimlane timeline by actor type |
| conclusion | three mini versions of earlier charts + one takeaway band |

Grammar for every chart: hairline grid and axes; one accent (deck teal) for
the thing that matters, grey for context; red only for risk/danger; labels
direct and selective (start/end/highlight, not every point); legend only for
≥ 2 series; one axis (never dual-axis); thin marks, ≥ 8px dots.

Data rules: numbers verbatim from the source; draw CIs only where the source
reports them; a derived value (e.g. a quantity back-computed from two logged ones) is
named in the footnote; nothing estimated to fill a gap.

Merge/cut pass: contents/background/definition cards fold into the chart
slide they explain (e.g. "two clinical axes" + "four indicators" become the
annotations of one game-trajectory chart); question/approach/finding card
triples become one question line + one hero visual.

Write a mapping table `slide → bucket → job → new form → merge/cut` and get
it approved before building.

## Phase 1.7 — prototype gate

Build 5–6 representative slides (one per new form) at full fidelity, send a
contact sheet, and roll out only after the user approves the grammar.

---

## Phase 2A — Beamer backend, with a render-verify loop

### Per-slide generation rules

- Use Metropolis theme: `\usetheme{metropolis}` with
  `\metroset{background=light}`. Aspect ratio 16:9. Keep title and section
  pages white too.
- Load `booktabs`, `fancyvrb`, `tikz`, and the TikZ libraries
  `positioning, arrows.meta, shapes, shapes.geometric, calc, fit,
  backgrounds`.
- A slide is at most one of:
  - a pgfplots chart in a Phase 1.6 form (not `ybar` unless stacked)
  - a TikZ flowchart
  - a `\begin{Verbatim}` block with the real code / prompt / skill
  - a `booktabs` table with ≤ 6 rows
  - a single labelled I-O box with input on top, output below
- Minimum font in code blocks: `\scriptsize`. Drop to `\tiny` only if
  the code exceeds 16 lines.
- Slide captions ≤ 2 short sentences. Delete adverbs and hedges. If a
  caption runs > 2 sentences, either move content to the companion
  markdown or split the slide.
- Titles are short noun phrases (Phase 1 gate 10), no subtitle, no emoji.
- Every TikZ diagram is wrapped in
  `\resizebox{0.98\textwidth}{!}{ ... }` or
  `\resizebox{!}{0.8\textheight}{ ... }`.
- Arrows use `\tikzset{arr/.style={-{Latex[length=1.6mm]}, thick}}`.
- Cross-module / long-range TikZ links route **below** (or above) the
  boxes through explicit coordinate via-points. Never bend through the
  centre of a labelled box.
- When two boxes may end up horizontally overlapping (common when you
  place two memory / mem-L / mem-R boxes under a module row), prefer a
  **single wide bar** spanning the full width instead.

### Render-verify loop

After every compile:

1. Run `pdflatex -interaction=nonstopmode` twice. Record the return code.
2. Grep the log for `Overfull .* too wide`, `Overfull .* too high`,
   `LaTeX Error`, `Undefined control sequence`.
3. Render each page to PNG (via `pdftoppm -r 110`) and visually inspect:
   a. no text is clipped at the slide edge
   b. arrows terminate on box borders, not through other boxes
   c. arrows do not land in empty space next to a box
   d. table columns do not run off the page
   e. verbatim blocks are not cut off at bottom
4. For every issue found, record `slide N : <issue>` in a scratch list.
5. Apply the smallest fix that removes the issue:
   - horizontal clipping → wrap TikZ in `\resizebox{0.98\textwidth}{!}`
   - vertical overflow → shrink fontsize one step or split the slide
   - arrow crossing a box → route via explicit coordinate below the row
   - arrow hitting empty space → attach to `(node.south) -- (node.south
     |- target.north)` patterns
   - two mem boxes overlapping → collapse into one wide bar
   - title with underscores rendering wrong → `\texttt{\_underscored\_}`
6. Recompile and loop until all five visual checks pass on every page.

Exit the loop only when:

- every `pdflatex` pass exits with `RC = 0`
- no `LaTeX Error` or `Undefined control sequence` in the log
- overflow warnings are either absent or explicitly within the title page
  frame (Metropolis reports a known cosmetic ~15 pt vbox)
- visual inspection of every page found no clipped / overlapping / badly
  aligned content

---

## Phase 2B — Claude Slides artifact backend

Use when the user wants an editable/shareable deck (Slides type; exports
.pptx/PDF). Follow the type's own SKILL.md for file layout
(`project/deck.json` + one `<section>` per `project/slides/<id>.html`,
inline styles, notes in a trailing `<aside>`).

Build from a small Python kit rather than hand-writing HTML:

- `kit.py` — tokens (BG #FFFFFF, DARK #10161A, INK #171D21, TEAL #2F8F9D,
  MUTED #5E6B72, RULE #C3CDD1, RED #B0413E for risk only), IBM Plex Sans KR +
  IBM Plex Mono faces, `section/head/tracker/footer/band/panel/figure`.
- `charts.py` — `xyplot` (lines, steps, slopes, interaction, sawtooth),
  `rowplot` (dumbbell, forest, dot rows with CI, `lab/lab_top/lab_bot`),
  `unit_grid`, `legend_inline`, lineage `node`, token strip.
- `render.py` — Playwright renders each section at 1920×1080 into PNGs and
  contact sheets and prints any element past the slide edge or with
  horizontal scroll.

Format constraints that shape chart code:

- SVG marks only; **no `<text>` inside SVG** — labels are `<p>` pinned
  (`position:absolute`) over the SVG inside a `position:relative` host.
- ≤ 24 pinned children per host → put x-tick labels in a flow row or thin
  the ticks; split rows of a row-plot into one host per row.
- ≤ 200 elements per slide; SVG ≤ 52 KB; images only as uploaded `/_blob/…`.
- A label with a larger inline `<span>` is taller than its computed box —
  anchor it from the top (`va='t'`) and leave room.
- Page-number rewriting must target only the footer element; a broad
  `N / M` regex also rewrites in-chart counts like "10 / 12".

Tokens: use `BG = #FFFFFF` (white) for every slide; keep the other tokens.

Layout rules: visual ≥ 60% of the body area; body text ≥ 24px (28+ for the
main read); one takeaway band at most; the footer carries source/n/CI method.

Publishing: rebuild page numbers after merges; when updating an existing
artifact, publish the full `files` map and map every removed slide to
`null`; merge the removed slides' speaker notes into the slide that absorbed
them; grep notes and labels for stale part numbers after restructuring.

### Render-verify loop (both backends)

After each build: render all pages, read the contact sheets, then open
full-size every changed slide. Fix in this order: overflow → label
collisions (move labels to the free side, shorten, stack value/name on two
lines) → empty half-slides (enlarge the visual, not the text) → colour
misuse. Count text-only slides and visual area each round.

---

## Phase 3 — fact-drift audit (re-ground against live code)

After Phase 2 closes, the deck is visually correct but may contain
stale claims. Research code moves fast; a claim that was true when the
outline was drafted may be false an hour later. Run this phase **before**
pushing.

Audit each slide against the current code:

1. For every slide that names a mechanism ("X is blocked by whitelist"),
   grep the current source. If the mechanism has been relaxed / renamed /
   moved, update the slide.
2. For every slide that says "the agent does not X" or "feature X is
   missing", grep for `X` in the codebase. If the feature is actually
   wired end-to-end but silently under-used at runtime, rewrite the
   slide as **"infrastructure exists but unused"**, not "missing".
3. For every numeric claim, re-read the JSON source (planner_state.json,
   world_model.json, etc.) and confirm the number has not shifted. If a
   newer run has a different number, prefer the newer one and name the
   run namespace in the companion markdown.
4. When an external critic (another agent, a reviewer) challenges a
   claim, do not simply accept or reject. Open the cited file, confirm
   or refute with actual lines, and amend the slide accordingly. Always
   write the amended framing so it survives the next drift too.

### Companion markdown (talking points)

Produce alongside the `.tex` a `<deck>_talking_points.md` that:

- Opens with a 3-line TL;DR matching slide 2's three pillars
- Has top-level sections for: Before state, Additions, Measured effects,
  Honest remaining gap, Minimal fixes
- Includes a **"Slide ↔ section roadmap" table** near the end: one row
  per slide with (slide number, one-line message, which section carries
  the deep version)
- Adds a **time budget** block: e.g., "For a 20-minute talk, spend 2 min
  on TL;DR, 5 min on structure, 8 min on module examples, 3 min on
  results-and-gap, 2 min on fixes; appendix only in Q&A"
- Gives per-slide speaker script with "what to show / what to say / how
  it is implemented" for each slide
- Runs the per-slide speaker script through `talk-script-clarity`
  (thesis callback, one master metaphor, one number per claim, plain
  first-use terms, short sentences) before the deck is called done
- Lists 2–4 expected questions with draft answers

The companion markdown is the place for file paths, line numbers, rev
labels, and long prose. The slides stay abstract; the markdown is concrete.
Convert the markdown to a PDF via `scripts/md2pdf.py` (weasyprint + Korean
CJK fonts baked in).

---

## Phase 3.5 — export check (before anything is sent)

A deck sent to a committee or a co-author is the exported file, not the
artifact. A stale export carries every term the deck has since removed.

1. Re-export the PDF from the current version after the last edit.
2. Grep the PDF text (`pdftotext`) for every banned term in the term ledger
   and every old metric or condition name. The count must be 0.
3. Check the PDF's timestamp is later than the last edit, and that its page
   count matches the deck.
4. Tell the user which file to send and where it is.

---

## Phase 4 — push (only when the user asks)

When the user asks, push to:

- git (if a repo is available locally or via `gh`): commit with a
  descriptive message that cites which slides changed and why, then
  `git push`.
- Hugging Face datasets (if `hf auth whoami` succeeds): upload the
  `.tex`, `.pdf`, and companion `.md` and `.pdf`.

Always return both URLs to the user.

---

## Paper-digest-style principle

Borrowing from the `paper-digest` skill: every slide and every sentence
should answer "**why does this matter?**" before "what does it do?".
Pair every module with the motivation that explains its existence.
Chain cause-and-effect explicitly: "we added X **because** Y; the
consequence was Z". The slides carry the chain compressed; the
companion markdown carries it in full.

Abstract principles over file:line: on the slide say
"Trust gate: simulator must earn accuracy before driving real actions",
not "Trust gate: `planner.py:220-231` checks `transition_accuracy >=
gate_threshold`". Move the latter into the companion.

---

## Visual exit gate (run with the fact-drift audit)

- [ ] No plain bar charts; every chart's form matches its data job (1.6).
- [ ] Text-only body slides ≤ 10% of the main deck.
- [ ] Every chart: one accent, grey context, red only for risk, selective
      direct labels, hairline axes, CIs only where the source has them.
- [ ] Titles are short noun phrases; no subtitles.
- [ ] No label collisions, no clipped text, no half-empty slide.
- [ ] Derived numbers are named as derived in the footnote.
- [ ] Every slide is on a white background, dividers included.
- [ ] Talks: term slide, question-map slide, a divider per question, answer slide.
- [ ] Every abbreviation is defined on the slide that shows it.
- [ ] Zero markers from `references/slide-slop-markers.md`.
- [ ] Exported PDF re-made after the last edit; banned-term grep is 0.

---

## Supporting files

- `references/style_guide.md` — concrete examples of the "one concept,
  one artefact" rule with good vs bad slide pairs.
- `references/tikz_recipes.md` — proven TikZ patterns for decision
  flowcharts, module maps with via-points, and commit loops.
- `references/critic_checklist.md` — the Phase-1 and Phase-3 critic
  gates as a one-page checklist.
- `references/slide-slop-markers.md` — AI-writing and AI-layout markers for
  slides, with fixes and before/after examples.
- `scripts/render_and_check.sh` — the compile + overfull-grep + page
  count helper used in the render-verify loop.
- `scripts/md2pdf.py` — companion markdown → PDF converter (weasyprint,
  Noto Sans CJK KR + Noto Sans Mono CJK KR, palette matching the deck).
- Slides-artifact kit (`kit.py`, `charts.py`, `render.py`) — described in
  Phase 2B; if not present in `scripts/`, rebuild it from that description.