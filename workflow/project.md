# Adaptive Radiations

*Could a Rare Specialist Have Spread Without a Competitor’s Diet Shift?* · Jason Brownlee

[Research brief](research/brief.json) · [Introduction](../content/docs/00-introduction.md) · [Next task](next.md) · [Working agreement](instructions.md)

## The question

In an adaptive radiation, what evidence would show that a change in resource use on one branch enabled a specialist on another to spread when rare?

Write a short **synthesis** for a programmer, computer scientist or engineer who can follow a population update. Introduce the biology from first principles. Before feeding, can resident count and total demand predict whether a rare type will grow? If they fail, ask what simplest measure available then would suffice. Keep the historical cause a separate question.

## Why this question

Jason’s master’s work on niching genetic algorithms led him to read about population ecology. The thesis synthesized crowding approaches. The question of how to put an ecological idea into an algorithm stayed with him, especially the prospect of understanding rapid diversification through adaptive radiations. He would like to see a process he could follow in code.

The author supplied the recollections in `preface_notes` in the [brief](research/brief.json). Use those for the eventual preface. Keep the submitted notes outside the repository. Treat the appeal of the idea as motivation only.

## Keep the biology central

Choose one proposed transition within a documented adaptive radiation. Establish why it belongs there. Identify two branches, their common ancestry, their ecological differences and their opportunity to interact. Ask when they used the same resource, what changed on the first branch and what the second could obtain as a result. Look for evidence about the same specialist’s prospects without the shift. Check changes in external supply and the timing of contact. A family tree, a sequence of appearances and different diets can all be genuine while that last comparison remains unknown.

Treat ordinary competition as a possible explanation for the transition. The radiation supplies the history to explain. Remove the ancestry labels from the proposed program and ask which prediction changes. If none does, keep the ecological explanation and say what the historical evidence adds or leaves unresolved. Require separate evidence for species formation. Drop the [birds](../content/docs/01-enabled-spread.md#sec-1-3) if they distort the case.

## Compare one change

The [brief](research/brief.json) defines the example, alternatives and limits. Compare the same introduced type in copies of one starting population. Change resident resource use at equal head count. For the allocation-only experiment fix resident count, total requests and supplied stock before feeding by design; match setting, rules, external inputs, introduction and early observation interval. Show what the programmer supplied and what competitors leave available. For the earlier historical change, match the baseline before the intervention and external supply/replenishment thereafter, not resulting stocks at arrival, resident abundance, demand, intake, condition or other possible mediators. Specify the changed resident behavior, not just a diet share. The founder-count clock starts at entry; specify the standardized introduction without forcing subsequent fates equal. A fall in total demand is distinct from reallocation at equal demand, but may itself follow a diet change. Do not estimate a historical total effect from the controlled example.

Use mean early change in focal numbers per introduced individual while rare, including losses. Growth only after the change is the candidate effect. Faster growth where growth was already possible leaves room for late arrival under the specified comparison. Also ask what follows if the newcomer grows only among the original residents or in neither population. Report uncertainty about the direction honestly. A comparison in a program can illustrate a possibility without settling the history of a lineage.

## Where to stop

Stop once the strongest case and rival for that transition yield a choice of what to represent, or a precise gap and an observation that would change the choice. A simpler sufficient account and an unresolved historical comparison are different outcomes. Keep them distinct. Add a case, source or computation only if it can change the decision. Prefer an existing explanation or a worked comparison where sufficient.

Continued innovation motivates the book. Leave the origin of the trait, persistence, the mechanics of speciation, the next transition and the rate of diversification outside the claim. Omit general surveys, diversity maintenance as a separate goal, new optimizers and benchmarks.

## Research and handoff

- During the evidence phase, consider books and primary studies as well as reviews, regardless of access model. A paywall alone is no reason to omit decisive work. Request the exact edition or relevant pages when needed. Keep source texts without redistribution rights out of the working ZIP.
- Check the strongest relevant ecological and computational explanations. Bring in a diversity method only if it addresses the same prediction with comparable information.
- Use [house style](style.md) and the [handoff procedure](operator.md). Work from the active prompt and keep the book in Hugo. Maintain one pending plan and the existing evidence records. Avoid writing a second manuscript under workflow.

## Working identity

The title names the biological setting. The subtitle asks about one change in access to food already present. A specialist that grew in both populations could spread without the shift under that comparison, even if it grew faster afterward. If the history cannot settle that comparison, identify the missing evidence. Revisit the diet wording if the strongest case involves another resource.

Keep `AdaptiveRadiations` as the local directory and repository name across subtitle changes. The proposed remote is `https://github.com/Jason2Brownlee/AdaptiveRadiations`. Hugo uses the proposed base `https://jasonbrownlee.me/AdaptiveRadiations/`. Both locations are unverified. Keep release URLs and other unconfirmed edition fields blank in [book.json](publication/book.json) until confirmed. Nothing in this project authorizes publication.
