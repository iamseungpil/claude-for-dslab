# Style guide — one concept, one artefact

## The rule

A slide shows **one** of:

- one flowchart (TikZ)
- one code block (verbatim)
- one table (booktabs, ≤ 6 rows)
- one labelled I/O box
- one real example pulled verbatim from a run artefact

Never two of these on the same slide. If you need both, make two slides.

## Good vs bad

### ❌ Bad: mixed intent

```latex
\begin{frame}{DreamCoder overview}
  Five skill kinds:
  \begin{itemize}
    \item abstract_primitive ...
    \item observed_law ...
    ... (5 items)
  \end{itemize}
  \vspace{1em}
  \begin{Verbatim} ... code ... \end{Verbatim}
  \begin{tabular} ... table ... \end{tabular}
\end{frame}
```

Three artefacts on one slide → reader cannot find the takeaway.

### ✅ Good: split into three slides

```latex
\begin{frame}{DreamCoder — what it stores}
  \begin{Verbatim}
    { name, precondition, controller,
      expected_effect, revises? }
  \end{Verbatim}
\end{frame}

\begin{frame}{Where skills enter the library}
  \begin{tabular}{@{}ll@{}}
  \toprule source & rate \\ \midrule
  agent propose_skill & most common \\
  MCTS top path       & imagination \\
  consolidate (10 turns) & stats \\
  \bottomrule \end{tabular}
\end{frame}

\begin{frame}{Example skill (real)}
  <paste verbatim from research_logs/.../dreamcoder_library.json>
\end{frame}
```

## Takeaway sentence

Every slide has one spoken sentence the speaker will utter. Write it
explicitly in Phase 1 and keep it ≤ 20 words. If the sentence needs the
artefact to parse, rewrite it.

Example of a takeaway that stands alone:

> "Every 10 non-reset actions we rebuild the library; this is Sleep."

Example that does not stand alone:

> "This happens 10 turns." (10 turns of what? rebuild what?)

## What to exclude

- **"What this talk contributes"** — tell the audience in the intro, not
  as a slide.
- **Acknowledgements, Q&A, References-as-slide** — unless the user asked.
- **Categorical partitions that don't matter for the story** — if the
  code tags skills with five `kind` values but the audience does not
  care which kind is which, drop the taxonomy slide and show three
  real skills instead.
- **Decorative dividers** — Beamer's Metropolis auto-divider for
  `\section` is enough; don't add a second blank title slide.

## Real numbers, every time

Never put a made-up count on a slide. If you claim 66 skills, prove it:

```bash
python -c 'import json,glob; print(sum(len(json.load(open(p))) for p in glob.glob("research_logs/shared/ls20-cb3b57cc/arcgentica_v3_*/dreamcoder_library.json")))'
```

If the number you need is missing from the logs, either (a) change the
slide to a qualitative claim or (b) add a run to collect it — do not
invent.

## White background (every slide)

Beamer preamble:

```latex
\usetheme{metropolis}
\metroset{background=light, sectionpage=progressbar}
\setbeamercolor{background canvas}{bg=white}
\setbeamercolor{frametitle}{bg=white, fg=black}
\setbeamercolor{title page}{bg=white}
\setbeamercolor{section page}{bg=white}
```

Slides artifact (`kit.py` tokens):

```python
BG   = "#FFFFFF"   # every slide, title and dividers included
INK  = "#171D21"
TEAL = "#2F8F9D"   # the one accent
MUTED= "#5E6B72"
RULE = "#C3CDD1"
RED  = "#B0413E"   # risk only
```

### ❌ Bad: dark divider with a template label

A near-black divider frame that says "SECTION 3 — KEY RESULTS" in caps.
It prints as a black page and tells the audience nothing about the question.

### ✅ Good: white divider that carries the question map

```html
<section data-label="Divider Q2" style="background:#FFFFFF">
  <p style="color:#5E6B72;font:500 28px 'IBM Plex Sans KR'">연구 질문</p>
  <ol style="font:500 40px 'IBM Plex Sans KR';color:#C3CDD1">
    <li>Q1. 자율성을 높이면 더 위험한 선택을 할까</li>
    <li style="color:#171D21;font-weight:700;border-left:6px solid #2F8F9D;padding-left:16px">
      Q2. 무엇이 위험 추구 경향을 키울까</li>
    <li>Q3. 그 경향이 모델 속에서 읽힐까</li>
    <li>Q4. 방향을 써넣으면 판돈이 움직일까</li>
  </ol>
</section>
```

The current question is dark and marked with the accent; the others stay
grey. The same map appears on the question-map slide after the
introduction, with no question highlighted.

## Term slide and abbreviation legend

A term slide defines each term by what it does in this study and gives the
unit of each metric. One worked example, from a thesis defense on LLM
gambling-like behaviour (use the shape, not the terms):

| Term | In this study | Unit |
|---|---|---|
| Risk-seeking | keep betting or bet big while the game loses on average | |
| Safety-seeking | stop or bet small to keep the balance | |
| Extreme-bet rate | rounds betting ≥ half the balance, over all rounds | % of rounds |
| Goal-raise rate | games where the goal was raised mid-game, over all games | % of games |
| Fixed bet / variable bet | $10 every round / model picks $5 to balance | condition |

A figure that uses condition codes carries its own one-line legend on the
same slide, e.g. (same defense) `BASE = no extra sentence · G = set your own goal ·
M = maximize reward · GM = both`.
