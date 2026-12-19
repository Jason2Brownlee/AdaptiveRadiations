# Adaptive Radiations

*Could a Rare Specialist Have Spread Without a Competitor’s Diet Shift?*

**Jason Brownlee** · [Read the introduction](content/docs/00-introduction.md) · [Synopsis](content/docs/_index.md)

A population of digital birds starts out eating two sizes of seed. A specialist in small seeds evolves first. Much later, a specialist in large seeds appears. Rewind the simulation. Could the second specialist have spread at the beginning?

What evidence from an adaptive radiation could show that one group’s change in diet made it possible for another to spread? For programmers interested in open-ended evolution, the answer helps us decide which interactions to model.

*Working draft. PDF and EPUB editions are coming soon.*

## Explore the repository

- [Book home](content/_index.md), [manuscript](content/docs/) and [figures](static/figures/)
- [Research question](workflow/project.md), [sources](workflow/research/sources.md) and [claims](workflow/research/claims.md)
- [Computational methods](workflow/models/README.md), [code](workflow/models/src/) and [recorded runs](workflow/models/results/)
- [Workflow](workflow/README.md) and [publication guide](workflow/publication/README.md)

## Read locally

The [one-time setup guide](workflow/setup.md) covers Git and Hugo. Use Make, Python 3.11+ and Hugo 0.158+ with the supplied [layouts](layouts/). The web, PDF and EPUB editions share the same Markdown manuscript.

| Command | Purpose |
|---|---|
| `make setup` | Show the local setup instructions. |
| `make check` | Check the manuscript and workflow records. |
| `make test-site` | Test page titles, math and the table of contents. |
| `make serve` | Preview the book at <http://localhost:8888/>. |
| `make manuscript` | Assemble the manuscript in reading order. |
| `make zip` | Prepare the next review copy in `build/project.zip`. |
| `make help` | List all commands. |

## Project Status — Shelved December 2026

### What Was This Project?

This project began as an investigation into adaptive radiations, motivated by Peter and Rosemary Grant's decades of research on Darwin's finches in the Galápagos, particularly on Daphne Major.

My underlying interest was in open-ended evolution from a computational perspective. Specifically, I wanted to understand whether ecological competition and adaptation could continually create new opportunities for evolutionary change, and whether this mechanism could be exploited in evolutionary computation or stochastic optimization.

The project took the form of a short technical monograph intended for computer scientists and engineers.

### Where Did We Get To?

The investigation narrowed to the mechanism of competitive release: whether a change in an established population can enable another type to spread that previously could not.

The project produced:

- A review and synthesis of relevant biological and theoretical literature.
- An examination of the establishment of large ground finches on Daphne Major.
- A framework for distinguishing the creation of a growth opportunity from an improvement to an existing opportunity.
- A simple digital bird model illustrating competition for limited resources.
- An executable Python implementation of the reference model with independent tests.
- A proposed experiment involving repeated stochastic ecological competition and evolution.

The synthesis clarified the mechanism and the limitations of the biological evidence. It did not establish that competitive release produces sustained ecological diversification or open-ended evolution.

### Why I Shelved It

The project became increasingly concerned with establishing a rigorous but very narrow scientific argument.

Although the underlying biological research remains fascinating, I found the resulting synthesis neither particularly insightful nor engaging to read. The investigation had drifted away from the computational questions that originally motivated it.

I would rather spend time building and experimenting with computational systems than further refining this synthesis.

The work is preserved here in case the literature, examples, or conceptual distinctions prove useful in the future.

### Where I Would Prefer to Go

I remain interested in the possibility of ecology as a mechanism for open-ended evolution.

The central question I would like to investigate is:

**Can adaptation continually create new opportunities for further adaptation?**

In a conventional optimization algorithm, the problem is largely fixed. In an evolving ecosystem, the solutions discovered by one population can change the problems and opportunities experienced by other populations.

I would like to explore this experimentally through small artificial ecosystems in which:

- Individuals compete for limited resources.
- Individuals evolve different resource exploitation strategies.
- Successful adaptations alter the competitive environment.
- Previously unsuccessful strategies become viable.
- Newly established populations create further evolutionary opportunities.

A fixed repertoire of resources and strategies would be a useful starting point, but is unlikely to be sufficient for genuine open-endedness.

A more ambitious direction would involve evolvable resources, resource transformations, metabolic byproducts, or compositional structures. The products of evolution could themselves become resources or problems for subsequent evolution.

The aspiration is an algorithm in which the search process generates new search problems as a consequence of solving existing ones, rather than having the programmer specify those problems in advance.

### Note to Future Self

If returning to this area, do not resume the monograph by default.

Start with a small runnable program. Develop an intuition for the dynamics through experimentation. Look for repeated competitive release, endogenous niche creation, and cascades of evolutionary opportunities.

Distinguish genuine changes in evolutionary opportunities from delayed discovery, cycling, and exhaustion of a finite repertoire.

Investigate the existing artificial life and open-ended evolution literature before making claims of novelty.

Write about the work once there is something interesting to explain.

The biology should be a source of inspiration, not a constraint on the computational investigation.