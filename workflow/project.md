# Adaptive Radiations

*Where Does the Next Niche Come From?* · Jason Brownlee

[Research brief](research/brief.json) · [Introduction](../content/docs/00-introduction.md) · [Next task](next.md) · [Working agreement](instructions.md)

## The question

What can adaptive radiations teach us about how one specialist might open a niche for another in a digital population?

Write a short **synthesis** for a computer scientist, engineer or interested programmer who could implement a population update but may never have studied ecology. A researcher in open-ended evolution should be able to trace the assumptions, identify an alternative explanation and see what would be worth testing.

The reader has a design decision. Should we make a population’s own activities affect which ways of life can succeed, use an existing method for maintaining diversity, or drop the analogy? Specify what each choice would achieve before comparing it with the others.

## Why this question

Jason’s master’s work on niching genetic algorithms led him to read about population ecology. The thesis synthesized crowding approaches. The question of how to put an ecological idea into an algorithm stayed with him, especially the prospect of understanding rapid diversification through adaptive radiations. He would like to see a process he could follow in code.

The author supplied the recollections in `preface_notes` in the [brief](research/brief.json). Use those for the eventual preface. Keep the submitted notes outside the repository. Treat the appeal of the idea as motivation only.

## Keep the biology central

Begin with the computational ambition of continued innovation. Give readers enough orientation to see which sense of open-endedness is at stake. Ask what speciation would explain, then examine adaptive radiations closely. Let the evidence change that route. In particular, ask whether anything about **radiation** is needed to explain the proposed effect.

Use documented lineages, competing accounts and clear diagrams to distinguish ancestry, ecological divergence, species formation and changes in opportunity. Ask what observation supports each link. Preserve disagreements and limits. Translate a supported mechanism into the smallest state change a programmer could inspect. Show what would be lost in translation. A diagram, worked trace or pseudocode can carry the explanation. Use mathematics to settle a precise point and keep longer arguments available to the verifier.

## First example and its limits

The digital birds in the [introduction](../content/docs/00-introduction.md) are invented. A small-seed specialist becomes common. A large-seed specialist appears later. Could it have spread earlier? Keep both seed supplies fixed. Compare the prospects of the same rare newcomer in different resident populations. Consider late arrival and differences in bird numbers before crediting a change in resource use.

Treat this as a candidate example of **changed access to an existing resource**. The programmer supplied both seed sizes. Changes in access, the production of a new resource and the origin of a new trait are different questions. Feeding groups alone supply no criterion of species membership. Even a persuasive account of one transition leaves the next transition unexplained.

The named assumptions in the brief are reversible. Replace the example if it obscures the biological question. Do not turn the book into a study of digital birds at the expense of adaptive radiations.

## What would make a useful book

A reader should be able to point to a biological observation, a candidate explanation, the corresponding rule in a model and a comparison that could expose a mistake. If any link fails, show where and why. A compact account of what existing work already explains, the limits of the analogy and a better question to ask next would satisfy the research aim.

Limit the surveys to distinctions that change the answer. Leave out a universal account of speciation, proof of endless innovation, a new optimizer and performance studies on unrelated problems. Commit to computation only when it can change a stated conclusion. Never turn the desire for a working program into a claim of novelty.

## Research and handoff

- During the evidence phase, consider books and primary studies as well as reviews, regardless of access model. A paywall alone is no reason to omit decisive work. Request the exact edition or relevant pages when needed. Keep source texts without redistribution rights out of the working ZIP.
- Treat crowding and other niching methods, computational speciation, novelty detection, novelty search and quality-diversity methods as leads with potentially different aims. Do not assume equivalence. Check the strongest relevant computational account, including models of open-ended evolution, before proposing a new one.
- Use [house style](style.md) and the [handoff procedure](operator.md). Work from the active prompt and keep the book in Hugo. Maintain one pending plan and the existing evidence records. Avoid writing a second manuscript under workflow.

## Working identity

The local directory and proposed repository name are `AdaptiveRadiations`. The proposed remote is `https://github.com/Jason2Brownlee/AdaptiveRadiations`. Hugo uses the proposed base `https://jasonbrownlee.me/AdaptiveRadiations/`. Both locations are unverified. Keep release URLs and other unconfirmed edition fields blank in [book.json](publication/book.json) until confirmed. Nothing in this project authorizes publication.
