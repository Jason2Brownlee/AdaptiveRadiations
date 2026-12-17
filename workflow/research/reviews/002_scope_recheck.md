# 002 — Did the specialist need the diet shift?

**Verdict — sound at scope.** Both findings in [review 001](001_scope.md) are closed. No repairs remain. Keep a synthesis of one proposed transition. The strongest challenge is that the programmer can choose a feeding rule that makes the answer come out either way. The book still has a question to answer about the history of the two branches.

## What survives the challenge

The [home page](../../../content/_index.md) asks what food remains. The [synopsis](../../../content/docs/_index.md) asks how little information predicts growth before feeding. The [introduction](../../../content/docs/00-introduction.md#radiation) asks what could establish that a change in diet enabled spread. These questions have different answers. In particular, even a perfect forecast in the observed population can leave the cause undecided.

Take the rule on lines 51–57 of the introduction. Keep resident numbers, supplies, total requests of eight and the rare founder fixed. Write requests as (small, large). Suppose we know both the day-one state (4, 4) and the later state after a shift (7, 1). The focal count would fall by one on day one and rise by one later. Give both histories the same dates of lineage splits. What would residents have requested at the later date without the proposed shift?

| Possible later requests without the shift | Large seeds left | Change without shift | Change with shift | Was the shift necessary here? |
|---|---:|---:|---:|---|
| (5, 3) | 2 | −1 | +1 | Yes |
| (6, 2) | 3 | +1 | +1 | No |

The alternatives allow different changes in the rest of the population since day one. Both fit the same two observed endpoints. The smallest decisive distinction under this rule is whether the later residents would have requested more than two large seeds without the shift. Another date for a split cannot settle that. The [opening](../../../content/docs/00-introduction.md#rewind) now insists on the comparison at the relevant time (lines 35–37 and 59). This independent example tests the inference only.

## 1. Information needed for prediction — closed

**Location and risk.** Introduction lines 39 and 51–59, synopsis lines 3 and 16, [brief](../brief.json) decision and example, [C04](../claims.md). A failure of total demand could be mistaken for a requirement to represent every diet.

**Acceptance test.** One founder takes up to three of the five large seeds after residents eat. Three give two living focal birds and fewer give zero. Recalculation gives the following outcomes.

| Requests | Total | Large seeds left | Change per founder | What the comparison with the first row tests |
|---|---:|---:|---:|---|
| (4, 4) | 8 | 1 | −1 | Baseline |
| (2, 2) | 4 | 3 | +1 | Halving appetite alone suffices at equal head count. |
| (6, 2) | 8 | 3 | +1 | Equal count and total admit opposite answers. |
| (5, 3) | 8 | 2 | −1 | More access can still fall short. |

Rows one and three defeat any exact yes-or-no prediction using only the two matched inputs. For fixed supply and feeding order, asking whether residents request at most two large seeds works across all 54 whole-seed allocations from zero through each available stock. This is one sufficient question. The comparison leaves other predictors possible.

Requests are available before feeding. We can compute the remainder then and measure it only later. Requests of six and nine both yield intake of five at the cap. Matching meals could therefore conceal different appetites. The threshold also depends on supply. With (5, 3), raising the large supply from five to six reverses the outcome without a diet shift. The revised text and brief pass all four checks and distinguish the inputs from the resulting access.

## 2. Meaning of spread — closed

**Location and risk.** Introduction lines 25–37, [subtitle](../../../content/docs/_index.md), brief assumptions and [C01 and C05](../claims.md). A reader could hear “could have spread” as a chance of any gain or a typical outcome.

**Acceptance test.** Count surviving founders and living descendants retaining the trait. Across all attempts compare the mean net change per founder over the same early interval, with even six birds rare. The first two rows use the five equally likely outcomes on lines 31–33 for one founder.

| Final counts | Mean change | Chance of increase |
|---|---:|---:|
| 6, 0, 0, 0, 0 | +1/5 | 1/5 |
| 2, 2, 0, 0, 0 | −1/5 | 2/5 |
| 3, 3, 0, 0, 0 (additional check) | +1/5 | 2/5 |

Read from the second row to the first. The mean crosses into growth as the chance of increase halves. The first and third rows even have the same mean at different chances. At the boundary, equally likely counts of two and zero give zero mean change and a one-half chance of increase. A certain count of one gives the same mean and no chance of increase.

The opening explicitly includes losses and bounds necessity to the mean. Positive means in both copies defeat necessity there, even with faster growth after replacement. A late arrival remains possible. Growth only before the shift or in neither copy defeats the proposed direction. Only a nonpositive mean without the shift and a positive one with it qualifies for further causal scrutiny. Uncertainty about the sign cannot count as evidence of zero. The scheduled [running example](../../prompts/03_framework/example.md) already guards against dropping fast growers or complete losses.

## What the synthesis must earn

Remove ancestry and species labels. Every number above survives. Ordinary competition for an existing supply explains the entire update. The programmer supplies the foods, rules, possible traits and introduced type. Residents change the food left. Placing a reproductive threshold between two leftovers makes a reversal easy to obtain by construction. One such step cannot explain the trait’s origin, persistence, species formation, the pace of diversification or continued innovation.

What disappears with the labels is the claim about two particular branches. Establish ancestry and ecological divergence independently. Then ask whether the branches used the same limiting supply at the relevant time and place, whether the shift altered what the specialist obtained and how it would have fared without that change. Evidence excluding shared access during the episode defeats this direct competition account. Missing evidence of contact leaves it open. Check external supply, density, overall demand and arrival before assigning a cause.

A documented case can teach us which change mattered and which details of descent a programmer can omit even if ordinary competition suffices. If the comparison is missing, identify the specific observation that could distinguish the two histories. If no case supports even that analysis, narrow the biological promise at [evidence review](../../prompts/02_evidence/evidence_review.md). [C03](../claims.md) stands. C02 remains open beyond the stipulated example. The [source ledger](../sources.md) is empty.

A catalog of diets cannot supply the missing comparison. Repeating the update verifies arithmetic while retaining its assumptions. Synthesis connects the evidence about one transition to a choice of inputs. That fits the [recorded preface motivation](../brief.json) to follow an ecological idea through a program even if the explanation is familiar. The [seed pointer](../../seed_notes.txt) places the original private notes outside this snapshot.

**Questions for search.** Has anyone constrained the same specialist’s growth without the shift at comparable demand? Does an existing competition model already predict the sign using information available before feeding? No extension is warranted. For example, a proposed effect of ancestry on trait retention would have to predict opposite signs at equal access where a model with common retention predicts the same sign. If common retention preserves both signs on that pair, the proposed extra dependence earns no place for that decision.
