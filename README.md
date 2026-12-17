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
