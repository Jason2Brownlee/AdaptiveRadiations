# House style for a technical monograph

[Working agreement](instructions.md) · [Research record](research/README.md) · [Publication](publication/README.md)

## Reader and promise

Write in US English for a curious computer scientist, software engineer or researcher. Assume the reader can follow an algorithm, inspect a data structure and reason about a small example. Introduce specialist vocabulary and unfamiliar mathematics locally. A reader should leave able to recognize the problem, explain the mechanism, judge the evidence, compare alternatives and decide what to try. The most useful answer may be a boundary, a classification or a reason to choose a simpler method.

Use direct, interested, precise prose. Favor short paragraphs, usually one substantive idea each. Allow a one-sentence paragraph when the point deserves to land. Vary sentence length. Use “we” to work through a problem together and “you” to make a decision concrete. Reserve the author’s personal voice mainly for the preface and closing reflection. Write complete sentences. Keep warmth and curiosity without enthusiasm substituting for evidence. Avoid chapter bookkeeping, repeated promises, defensive disclaimers, bloated definitions and conclusions that merely list topics covered.

**A useful opening**

> *Why introduce a specialist that has yet to evolve?*
>
> We want to know how well it would do among the birds that are here today. Waiting for the specialist to appear gives the other birds time to change.

Use a concrete situation before a general assertion. When explaining an abstraction, name what a familiar analogy preserves and where it fails. A test suite samples behavior. It gives no guarantee about inputs it never exercises. Avoid a new story for every equation.

## The book is always the working manuscript

Keep the single current text in Hugo. Every edit must read as material meant for a reader of the book. Publish what can presently be supported. A small honest section is enough while the theory evolves. Keep uncertainties that change the scientific conclusion visible in the narrative. Leave blank stubs, TODOs, editorial rationale, old versions, milestones, review statuses, task codes, internal filenames and planning language outside the manuscript. Git holds earlier versions.

The technical pass writes the shortest sound argument in finished sentences. The teaching pass adds the problem, mechanism, worked explanations and visual support. The short-path pass rewrites the answer at two scales, chapter and book. Integrate each pass into the existing treatment. Replace repeated introductions and remove redundant conclusions. Do not stack three alternative drafts.

## Architecture

| Reading order | File and weight | Job |
|---|---|---|
| Copyright | `00-copyright.md`, 2 | Confirmed title, authorship, date, rights, visible companion links and any actual terms. |
| Preface | `00-preface.md`, 5 | The real question, a known personal motivation, what the author hopes to understand. Never fabricate recollections. |
| What We Know | `00-summary.md`, 8 | Direct whole-book answer in ordinary language. Organize by findings and opportunities. Give limits and precise onward links. |
| Introduction | `00-introduction.md`, 9 | Motivate the problem. Give prerequisites and routes for the practical reader, the full reader and the verifier. |
| Numbered chapters | `01-useful-slug.md`, `02-…`, weights 10, 20, … | One question, one canonical treatment and a practical consequence per chapter. |
| A Final Word on … | `90-conclusion.md`, 900 | Return to the preface, explain what remains exciting and give the reader a first discriminating test. |
| Supporting appendices | `appendix-a-foundations.md`, weights 910, 920, … | Full reasoning, reproducible methods, thematic evidence or detailed case work as needed. Use consecutive letters. |
| Glossary and notation | `97-glossary.md`, 970 | Canonical definitions, symbols, units and disambiguation. |
| Bibliography | `98-references.md`, 980 | One alphabetical list of works cited anywhere in the book. |
| About the Author | `99-about-the-author.md`, 990 | Relevant verified facts and visible links. |

Use distinct integer weights. The table gives a compact default, not a chapter quota. Add optional pages when there is real material for them. Keep the closing synthesis before any appendices. The home and synopsis are outside the assembled manuscript. The publication build supplies the book title page and contents.

### The short reading path is required

Give every numbered chapter an italic opening question in its own paragraph. Follow immediately with a short answer in ordinary language. State the principal finding and the condition that makes it useful. Avoid announcing what the chapter will cover. The opening already performs the job of “What we will learn.” Use no redundant heading there.

End every numbered chapter with exactly this heading.

```markdown
## What this means in practice {#practical-meaning}
```

Explain what follows, what an engineer can do with it, what would change the choice and, when useful, what to measure. Aim for a few natural paragraphs. Give a concrete favorable case as well as a failure boundary when the evidence permits. Do not end with a review checklist. After a dense sequence, add a short grounding paragraph if it lets a reader rejoin the argument.

Read *What We Know*, the chapter openings and endings in order, and *A Final Word* as a second, shorter book. This path should work without notation, unexplained jargon or a specialist background. Check every sentence against the full treatment. Leave no stronger causal, empirical or comparative claim in the summary than the evidence permits.

## Explaining the technical core

Begin where a competent reader would get stuck. A good sequence is the decision, an example, the mechanism, the precise relationship, its interpretation, a failure case and a practical choice. These are ingredients. Use headings that say something about the problem.

Keep essential definitions, assumptions, one short line of reasoning, central results, consequential counterexamples, effect sizes, uncertainty and limitations close to the claim. An attentive engineer should follow the argument while skipping the long mathematics. Move theorem statements of secondary interest, extended derivations, proof chains, counting details, complete parameter grids, sensitivity tables and detailed source criticism to finished appendices. Keep an essential theorem’s content and conditions in the chapter, even when its formal statement and proof are elsewhere. Link precisely in both directions. A private ledger cannot carry a scientific argument for the reader.

A catalog needs a stable inclusion rule, comparison axes and ambiguous cases. A synthesis needs a question connecting the sources and an explanation of apparent disagreements. A replication needs a fidelity statement and an account of deviations. An extension needs an established baseline, precise change, discriminating test and an honest limit on priority. Avoid manufacturing equations for a descriptive chapter.

### Mathematics and algorithms

Use the smallest model that exposes the mechanism. Define each symbol before use. Explain units, domains, input access, sampling law, conditioning, independence, duplicates and boundary cases when applicable. Declare what is fixed and what varies. Distinguish average over samples from conditional performance on one realized sample. Identify numerator and denominator in ordinary words. For inequalities say when a condition is necessary, sufficient or both. Keep exact values before approximations and state rounding.

The website renders math at build time with Hugo’s KaTeX engine. Keep the same source portable to Pandoc. Use `$...$` inline and `$$` on separate lines for display math, with blank lines outside. Prefer standard LaTeX such as `\Pr`, `\mathbb{E}`, `\operatorname{Var}`, `\mathbf{1}`, `\subseteq`, `\setminus` and `\ell`. Avoid custom macros, screenshots of equations and renderer-specific tags. Keep displays narrow enough for 6 × 9 print. Give only referenced equations a durable visible label and explicit heading anchor. Translate central equations into words and apply them to the example immediately.

**Worked treatment**

> Suppose we save a population of ten generalists. In a copy of that population, replace four generalists with four small-seed specialists. We still have ten birds in each population.
>
> Now introduce one large-seed specialist into each. The newcomer is one bird in eleven in both populations. If we had simply added the four small-seed specialists, the newcomer would have been one bird in fifteen in the second population.
>
> Matching the number of birds fixes the starting share of the newcomer. We still need to ask how much each bird eats.

These invented counts illustrate how to explain a denominator. They set no study parameters. Keep the reason for the comparison in the main text even if full calculations appear elsewhere.

For an algorithm, show inputs, output, available information, invariants, the decisive operation, failure behavior and costs. Trace one complete small case. Say when mathematical indices begin at one and Python indices at zero. Count time, memory, communication, preparation, maintenance and decision loss in their own units. Specify omitted costs. Compare the strongest feasible alternative with the same information, decision requirement, resource budget and opportunity to prepare. Treat extra labels or oracle access as explicit controls.

## Evidence and references

Distinguish a source’s finding, an independent derivation, an analogy, an exact example, a measurement, a conjecture and a recommendation in ordinary prose. Prefer “The authors measured…”, “Under these assumptions…”, “In this example…” and “We conjecture…”. Describe what a verification establishes. A simulation can check predictions of its model. Application evidence must support transfer. Name negative results and uncertainty without turning every paragraph into a disclaimer.

Use author–year citations in prose. Write `Smith (2021, p. 18)`, `(Smith and Lee, 2021, §3.2)` or `Smith et al. (2021, Theorem 2, pp. 18–19)`. These are formatting examples only. Use “and” for two authors and “et al.” for three or more. Disambiguate matching author–year pairs with a/b when required. Separate multiple works unambiguously. Preserve the author’s original section, equation, figure and theorem numbers. State whether page numbers refer to a manuscript, report or final typeset edition. Verify quotations word for word and retain their locators. Summarize in your own words wherever quotation adds little.

Keep one ordinary Markdown bibliography. No BibTeX database or citation processor is required. The example below shows field placement. Substitute verified data and remove empty fields.

```markdown
**Surname, A., and Surname, B. (Year).**

Title of the work. *Venue*, volume(issue), page range.

DOI: <https://doi.org/verified-identifier>\
Author manuscript: <https://example.org/actual-copy>

*Inspected edition:* Identify the specific version and explain which pagination the citations use.

---
```

Use a bold author-and-year line, complete venue details, visible clickable URLs, an italic edition label where needed and a horizontal rule between works. Prefer stable DOI URLs and a retrievable inspected copy. Distinguish fresh inspection, inherited verification and metadata checks internally. Do not promote an abstract or search result into evidence for a technical claim. Organize detailed critical assessments by scientific question, finding, assumptions, limitation and relevance. Do not reproduce a reading diary.

### Footnotes and links

Use ordinary Markdown footnotes sparingly for a useful aside that would interrupt the argument. Keep all conditions needed to interpret a result in the main sentence. Put the marker after punctuation. Start at one in each chapter, keep one definition per note at the end of that file, and leave a blank line between definitions. The assembler namespaces local labels. Use author–year citations directly in prose.

```markdown
We give each population the same daily supply of seeds.[^1]

[^1]: Here a day is one turn of the program.
```

For a link that must work on paper, print the entire URL in angle brackets on its own line. Keep descriptive text links for navigation and natural prose. Prefer a stable edition URL in reproducibility material. Avoid “click here”, raw HTML, local machine paths and bare link shorteners. Use portable Markdown links to source files and explicit anchors for book references.

## Markdown and numbering

Use one source line per paragraph or prose list item. Separate paragraphs with blank lines. Preserve meaningful indentation, line breaks and whitespace in structured content. Use plain UTF-8, a final newline and no forced prose wrapping. Do not reformat unrelated sections. Prefer standard Markdown over custom shortcodes, HTML boxes and theme-specific callouts. The Hugo template supplies the page title from front matter. Never repeat it as a body H1. The single site-only exception to the shortcode convention is `{{< chapter-toc >}}` on `content/_index.md`. Place it once under `## Table of Contents`. It lists pages in Hugo weight order. Keep the synopsis and all manuscript files free of that shortcode.

```markdown
---
title: "Chapter 3: A newcomer among specialists"
weight: 30
---

*How do we give the newcomer the same starting share?*

Replace some of the resident birds before introducing the newcomer. This keeps the number of residents the same in both populations.

## 3.1 Counting the residents {#sec-3-1}

[Table 3.1](#table-3-1) shows how the two populations differ just before the introduction.

###### Table 3.1 — Residents before the introduction {#table-3-1}

| Residents | Original | Altered copy |
|---|---:|---:|
| Generalists | 10 | 6 |
| Small-seed specialists | 0 | 4 |
| Total | 10 | 10 |

*Invented counts for a thought experiment.*
```

Use a quoted title and numeric weight in every book page. Appendix titles follow `Appendix A — Extended analysis`. Number substantive sections consecutively, including `## A.1 … {#sec-a-1}` and `### A.1.1 … {#sec-a-1-1}`. Use unnumbered lower headings for local explanations. Reference only explicit anchors. Link chapters, appendices, internal sections, figures and tables by their full visible labels, for example `[Chapter 3](03-newcomer.md)`, `[§3.1](03-newcomer.md#sec-3-1)`, `[§A.1](appendix-a-foundations.md#sec-a-1)` and `[Table 3.1](#table-3-1)`. Include a useful sentence explaining why to follow the link. Never change an external locator while renumbering this book.

Number tables and figures independently in order of appearance within the chapter. Use appendix letters and G for glossary tables. Reserve H6 for object titles. Introduce each with a meaningful linked reference, name the feature to notice and explain what it shows. Use an italic note under a table for assumptions, provenance, uncertainty or qualifications when needed. Do not repeat the title below. Keep columns narrow. Split unwieldy tables before shrinking type. When moving material update numbers, anchors, cross-references, the reading guide and the claim map together. Preserve stable figure IDs across chapter moves.

## Visual explanations

Every difficult concept should have a useful visual explanation within reach. Favor an annotated worked example, a trace, a state transition, a comparison at fixed input, or two panels varying one assumption. Reuse a shared diagram when it lowers the cost of learning. Abstract relationships often benefit most from a diagram. Prefer a table where geometry would imply a false metric. Avoid decorative images and a separate diagram for each equation.

```markdown
[Figure 3.1](#f99) shows which birds we replace. Follow the newcomer into each population.

###### Figure 3.1 — Two introductions at the same starting share {#f99}

![One newcomer joins ten generalists on the left and six generalists and four small-seed specialists on the right](/figures/f99_format_example.svg)

*Thought experiment. Each mark stands for one bird. Position carries no information about relatedness.*
```

Use editable SVGs under `static/figures/` with stable lowercase IDs in filenames and anchors, independent of display numbers. Declare a viewBox 720 units wide, variable height, white background, 24–32 unit margins and generous separation. Start with 16–18 unit Arial, Helvetica, sans-serif labels. Use 2-unit primary strokes and 1-unit guides. Use dark text, consistent arrowheads and rounded corners only for processes. Omit gradients, remote fonts, shadows and 3D. Name axes, units, sample sizes and the meaning of error bands. Keep long titles and captions outside the image. Include SVG title and desc elements and meaningful Markdown alt text.

| Role | Color | Redundant encoding |
|---|---|---|
| Text and axes | `#182532` | Dark labels |
| Reference or direct method | `#52677A` | Solid line or square |
| Alternative or target | `#B75A1B` | Diamond, hatch or distinct dash |
| Selected state or constructed object | `#087F83` | Bracket or labeled outline |
| Unavailable or excluded | `#9CA8B3` | Cross and explicit label |
| Guides and background | `#E4E9ED`, `#FFFFFF` | Light rules and whitespace |

Declare project-specific roles once. Hold an example’s layout fixed across panels. Separate the underlying state from what an algorithm observes. Never imply that distance, area, overlap or color has a quantitative meaning unless the model defines it. Prefer discrete points for counts. Identify changed assumptions, hidden data and nonuniform weights. Captions identify conceptual schematic, exact example, analytical prediction or measurement. Give assumptions and provenance. A measurement requires its result, configuration and generator. Do not edit generator-owned output alone.

Inspect actual rendering, label fit, clipping, arrow direction, contrast, grayscale and legibility at the final 6 × 9 text width, about 118 mm with the supplied margins. Check mobile and reflowable layouts. XML validity alone cannot establish visual correctness.

## Entry pages and housekeeping

The repository README leads with the available reading path, a clear subject and audience, links to manuscript, figures, code, evidence, downloads and one workflow index. Keep a short list of common commands. The website home is a digital title page with byline, publication information, reading link, table of contents, companion repository and confirmed citation. A small BibTeX snippet for citing the finished book is optional. The synopsis in `content/docs/_index.md` opens with the question or hook, presents the opportunity, tangible questions, method, realistic payoff, intended reader and starting link. It should work as a stand-alone catalog description. Avoid unearned claims about findings or availability.

Use a single restrained draft notice on the home and README while developing. Use “coming soon” text until downloads exist. Remove draft wording only in the release candidate. Keep publication metadata placeholders in the build record, never in scientific claims. Prefer CamelCase repository names, snake_case file and directory names and numbered, lowercase hyphenated Hugo slugs. Retain standard README.md, Makefile and Hugo names. Keep Makefile source lines under 80 columns and one Pandoc flag per line.

## Conventions for this book

Write for a programmer who can follow a loop. Introduce the ecological question in ordinary language before using a field’s term. Use “adaptive radiation” for the process or a particular case and “adaptive radiations” for multiple cases. Use “open-ended evolution” and “open-endedness.” Spell “behavior,” “modeling” and “specialization” in US English.

- **What changes?** Say whether a new trait appears, a rare type spreads, a group persists, species diverge or an opportunity changes. Give the relevant time scale. Whenever a niche “opens,” name the organism, the resource or interaction, the comparison population and the observable difference.
- **What is inherited?** Reserve “species” and “speciation” for a stated biological criterion or an explicit model counterpart. Label a computational group by what the program actually records. Distinguish genealogical branches from groups with a similar diet or score.
- **What is supplied?** Name the inputs, variations and rewards the programmer permits. Separate the rule from the state it produces. A role discovered late may have been viable all along. Keep a finite observation distinct from a claim of continuing innovation.
- **Which example?** The [running example](research/example.md) fixes the invented digital birds and their exact variants. Use “generalist” (G), “small-seed specialist” (S) and “large-seed specialist” (L). Both seed foods are present before feeding. The programmer supplies stock, request mapping, order, demographic rule, replacement and focal introduction; the resident composition changes and intake/counts follow. No evolution is simulated. Keep Daphne Major separate and cite the inspected evidence; neither its growth signs nor preceding release is identified.
- **Which quantities?** Prefer words until notation saves effort. Follow the notation and exact table in the running example: 100 residents, 1 founder, 8 small and 5 large food units (divisible seed equivalents), resident requests (small, large) and one step, with residents held fixed through the end census. Original 100 G, shifted 50 G + 50 S; never silently change the rate or count. Treat late stock, density, and demand variants as separately matched pairs; name the common input changed between pairs. The fixed-food readiness variant changes the rule and local loss means departure, not death. Do not conflate illustrative supply changes with Daphne observations. For this example only, rarity is at most 10% of all living birds at each defined census. C05's five-outcome laws are separate stipulated demographic illustrations, not feeding outcomes. Count all attempts, include complete losses and fast growers; predeclare the common interval and rarity condition and report any departure from the rare regime without filtering. “Spread” means positive mean net change in living focal founders and trait-retaining descendants per introduced founder over that common interval, excluding independent arrivals. An unestablished sign stays unresolved. Reserve “enabled” for a nonpositive-to-positive comparison with evidence for the proposed cause. Keep requests, realized intake, calculated or measured remainder, focal acquisition and survival distinct.
- **When do we match?** Distinguish intervention time (before the changed resident behavior can act) from the founder-count clock at introduction. In the allocation-only example, count, total requests and stock before feeding are imposed controls. In comparisons of earlier histories match initial residents/stocks and external supply or replenishment; allow endogenous depletion, later abundance/demand, intake, entrant condition and cues or departure to differ. Specify the externally assigned introduction and common census interval; an imposed entry state estimates only a controlled contrast. C38 in §1.4 moves resident feeding before entry: equal initial stock (8,5), prior large removal 4/2, entry remainder 1/3, growth −1/+1; artificially setting both large remainders to 3 gives +1/+1. Keep that separate from C36's externally imposed supply and C37's external readiness. Do not infer a historical total effect or treat observed diet share as the intervention.
- **How to draw it?** Use slate squares for G, rust diamonds for S and a labeled teal outline for L. Label group icons by counts; do not imply one icon per bird unless stated. Separate small/large food rows with explicit units; size, area and spacing convey no quantity or relatedness without a defined scale. Match inputs and layout across panels; label the available information before feeding and the observed outcomes afterward. Use separate ancestry (ancestor → descendant) and feeding (consumer → resource) arrows; mark causal hypotheses, observations, inferences, unknowns and stipulations explicitly. Unknown is not zero. Figure IDs, chapter ownership and intended provenance are reserved in the running example; create figures at the visual pass. Use the common palette and editorial SVG conventions above.

The formatting examples above illustrate prose and markup only. They assign no chapters, findings, figures, sample sizes or experimental design to this book.
